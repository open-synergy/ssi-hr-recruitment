# Copyright 2025 OpenSynergy Indonesia
# Copyright 2025 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from datetime import timedelta

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


class RecruitmentVacancy(models.Model):
    _name = "recruitment_vacancy"
    _inherit = [
        "mixin.transaction_confirm",
        "mixin.transaction_cancel",
        "mixin.transaction_open",
        "mixin.transaction_done",
        "mixin.transaction_terminate",
        "mixin.date_duration",
    ]
    _description = "Vacancy"

    # Multiple Approval Attribute
    _approval_from_state = "draft"
    _approval_to_state = "open"
    _approval_state = "confirm"
    _after_approved_method = "action_open"

    # Attributes related to add element on view automatically
    _automatically_insert_view_element = True
    _automatically_insert_open_button = False
    _automatically_insert_open_policy_fields = False

    # Attributes related to add element on form view automatically
    _automatically_insert_multiple_approval_page = True
    _statusbar_visible_label = "draft,confirm,open,done"
    _policy_field_order = [
        "confirm_ok",
        "approve_ok",
        "reject_ok",
        "restart_approval_ok",
        "done_ok",
        "cancel_ok",
        "terminate_ok",
        "restart_ok",
        "manual_number_ok",
    ]
    _header_button_order = [
        "action_confirm",
        "action_approve_approval",
        "action_reject_approval",
        "action_done",
        "action_terminate",
        "%(ssi_transaction_cancel_mixin.base_select_cancel_reason_action)d",
        "action_restart",
    ]

    # Attributes related to add element on search view automatically
    _state_filter_order = [
        "dom_draft",
        "dom_confirm",
        "dom_reject",
        "dom_open",
        "dom_done",
        "dom_terminate",
        "dom_cancel",
    ]

    # Sequence attribute
    _create_sequence_state = "open"

    @api.model
    def _get_policy_field(self):
        res = super(RecruitmentVacancy, self)._get_policy_field()
        policy_field = [
            "confirm_ok",
            "approve_ok",
            "done_ok",
            "terminate_ok",
            "cancel_ok",
            "reject_ok",
            "restart_ok",
            "restart_approval_ok",
            "manual_number_ok",
        ]
        res += policy_field
        return res

    state = fields.Selection(
        selection=[
            ("draft", "Draft"),
            ("confirm", "Waiting for Approval"),
            ("open", "In Progress"),
            ("done", "Done"),
            ("reject", "Reject"),
            ("terminate", "Terminate"),
            ("cancel", "Cancelled"),
        ],
    )

    job_id = fields.Many2one(
        string="Job Position",
        comodel_name="hr.job",
        required=True,
        readonly=True,
        states={"draft": [("readonly", False)]},
    )

    applicant_number = fields.Integer(
        string="Expected New Employees",
        help="Number of new employees you expected to recruit.",
    )

    job_grade_id = fields.Many2one(
        string="Job Grade",
        comodel_name="hr.job_grade",
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Job grade of the vacancy. Used to pick the recruitment duration.",
    )

    allowed_job_grade_ids = fields.Many2many(
        string="Allowed Job Grades",
        comodel_name="hr.job_grade",
        related="job_id.job_grade_ids",
        compute_sudo=True,
        help="Job grades of the selected job position.",
    )

    reason_category_id = fields.Many2one(
        string="Reason Category",
        comodel_name="recruitment_reason_category",
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Category of the reason why this vacancy is needed.",
    )

    def _get_reason_duration_criteria(self):
        """Return the domain used to pick the recruitment duration.

        Derived modules extend the domain with ``super() + [...]``.

        :return: search domain on ``recruitment_reason_duration``
        :rtype: list
        """
        self.ensure_one()
        job_grade_ids = [False]
        if self.job_grade_id:
            job_grade_ids.append(self.job_grade_id.id)
        return [
            ("reason_category_id", "=", self.reason_category_id.id),
            ("job_grade_id", "in", job_grade_ids),
        ]

    @api.depends(
        "reason_category_id",
        "job_grade_id",
        "state",
    )
    def _compute_reason_duration_id(self):
        """Pick the duration row matching the reason and job grade.

        A row with a job grade wins over the generic one. The value is
        frozen once the vacancy leaves the draft state.
        """
        obj = self.env["recruitment_reason_duration"]
        for record in self:
            result = record.reason_duration_id
            if record.state == "draft":
                result = obj
                if record.reason_category_id:
                    criteria = record._get_reason_duration_criteria()
                    durations = obj.search(criteria)
                    specific = durations.filtered(lambda x: x.job_grade_id)
                    result = (specific or durations)[:1]
            record.reason_duration_id = result

    reason_duration_id = fields.Many2one(
        string="Reason Duration",
        comodel_name="recruitment_reason_duration",
        compute="_compute_reason_duration_id",
        store=True,
        readonly=True,
        compute_sudo=True,
        help="Duration row matching the reason category and job grade.",
    )

    @api.depends(
        "reason_duration_id.duration",
        "state",
    )
    def _compute_recruitment_duration(self):
        """Take the recruitment duration from the matching duration row.

        The value is frozen once the vacancy leaves the draft state.
        """
        for record in self:
            result = record.recruitment_duration
            if record.state == "draft":
                result = record.reason_duration_id.duration or 0
            record.recruitment_duration = result

    recruitment_duration = fields.Integer(
        string="Recruitment Duration (Days)",
        compute="_compute_recruitment_duration",
        store=True,
        readonly=True,
        compute_sudo=True,
        help="Number of days needed to recruit, taken from the master.",
    )

    @api.depends(
        "reason_duration_id",
        "recruitment_duration",
        "date_start",
        "state",
    )
    def _compute_expected_join_date(self):
        """Fill the expected join date from the start date and duration.

        The existing value is kept when no duration row matches, and
        frozen once the vacancy leaves the draft state.
        """
        for record in self:
            result = record.expected_join_date
            if (
                record.state == "draft"
                and record.reason_duration_id
                and record.date_start
            ):
                result = record.date_start + timedelta(days=record.recruitment_duration)
            record.expected_join_date = result

    expected_join_date = fields.Date(
        string="Expected Join Date",
        help="Date on which the new employees are expected to join.",
        compute="_compute_expected_join_date",
        store=True,
        readonly=False,
        compute_sudo=True,
        states={"draft": [("readonly", False)]},
    )

    reason = fields.Text(
        string="Reason",
        help="Reason why this vacancy is needed.",
        readonly=True,
        states={"draft": [("readonly", False)]},
    )

    @api.constrains("expected_join_date", "date_start")
    def _constrains_expected_join_date(self):
        """Ensure the expected join date is not before the start date.

        :raises ValidationError: if the expected join date is earlier
            than the vacancy start date.
        """
        for record in self:
            if (
                record.expected_join_date
                and record.date_start
                and record.expected_join_date < record.date_start
            ):
                error_message = _(
                    """
Context: Validate vacancy expected join date
Database ID: %s
Problem: Expected join date is earlier than start date
Solution: Set expected join date on or after start date
"""
                    % (record.id,)
                )
                raise ValidationError(error_message)

    applicant_ids = fields.One2many(
        string="Applicants",
        comodel_name="recruitment_applicant",
        inverse_name="vacancy_id",
        readonly=True,
        states={
            "draft": [
                ("readonly", False),
            ],
        },
        copy=True,
    )

    @api.depends("applicant_ids")
    def _compute_total_applicant(self):
        for record in self:
            record.total_applicant = len(record.applicant_ids.ids)

    total_applicant = fields.Integer(
        string="Total Applicants",
        compute="_compute_total_applicant",
    )

    @api.depends(
        "applicant_number",
        "applicant_ids",
        "applicant_ids.state",
    )
    def _compute_all_recruited(self):
        """Fill the recruited counter and the all-recruited flag together.

        Both fields share this method on purpose. ``all_recruited`` is read
        by the ``filter_pre_domain`` of the ``open_2_done`` automation, so
        it must be derived from a local value and never from the stored
        ``applicant_recruited`` of the same record, which could still hold
        its previous value at that moment.

        A vacancy without a positive target is never flagged, so that a
        target of zero cannot trigger the automatic close.

        :return: nothing; assigns ``applicant_recruited`` and
            ``all_recruited``
        """
        for record in self:
            recruited = record.applicant_ids.filtered(lambda x: x.state == "recruited")
            total_recruited = len(recruited)
            result = (
                record.applicant_number > 0
                and total_recruited >= record.applicant_number
            )
            record.applicant_recruited = total_recruited
            record.all_recruited = result

    applicant_recruited = fields.Integer(
        string="Recruited",
        compute="_compute_all_recruited",
        store=True,
    )

    all_recruited = fields.Boolean(
        string="All Recruited",
        compute="_compute_all_recruited",
        store=True,
    )
