# Copyright 2025 OpenSynergy Indonesia
# Copyright 2025 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


class RecruitmentReasonDuration(models.Model):
    """Recruitment duration (in days) of a reason category.

    A row without job grade applies to every job grade; a row with a
    job grade is more specific and takes precedence.
    """

    _name = "recruitment_reason_duration"
    _description = "Recruitment Reason Duration"
    _rec_name = "reason_category_id"
    _order = "reason_category_id, job_grade_id"

    reason_category_id = fields.Many2one(
        string="Reason Category",
        comodel_name="recruitment_reason_category",
        required=True,
        ondelete="restrict",
        help="Reason category this duration applies to.",
    )
    job_grade_id = fields.Many2one(
        string="Job Grade",
        comodel_name="hr.job_grade",
        help="Job grade this duration applies to. "
        "Leave empty to apply to all job grades.",
    )
    duration = fields.Integer(
        string="Duration (Days)",
        required=True,
        help="Number of days needed to recruit, counted from the start date.",
    )
    active = fields.Boolean(
        string="Active",
        default=True,
        help="Uncheck to archive this duration without deleting it.",
    )

    @api.constrains("duration")
    def _check_duration(self):
        """Ensure the duration is greater than zero.

        :raises ValidationError: if a duration is zero or negative.
        """
        for record in self:
            if record.duration <= 0:
                error_message = _(
                    """
Context: Validate recruitment reason duration
Database ID: %s
Problem: Duration is not greater than zero
Solution: Set duration to at least 1 day
"""
                    % (record.id,)
                )
                raise ValidationError(error_message)

    def _get_duplicate_reason_duration_criteria(self):
        """Return the search domain of the rows sharing this record's key.

        Derived modules extend the key by appending more terms. The
        record itself is not excluded here.

        :return: search domain
        :rtype: list
        """
        self.ensure_one()
        return [
            ("reason_category_id", "=", self.reason_category_id.id),
            ("job_grade_id", "=", self.job_grade_id.id or False),
        ]

    @api.constrains("reason_category_id", "job_grade_id")
    def _check_duplicate_reason_duration(self):
        """Ensure one row exists per reason category and job grade key.

        An empty job grade counts as one value. Archived rows are
        included in the check.

        :raises ValidationError: if another row has the same key.
        """
        obj = self.with_context(active_test=False)
        for record in self:
            criteria = record._get_duplicate_reason_duration_criteria()
            criteria.append(("id", "!=", record.id))
            if obj.search_count(criteria) > 0:
                error_message = _(
                    """
Context: Validate recruitment reason duration
Database ID: %s
Problem: Duration already exists for this reason category and job grade
Solution: Edit the existing duration instead of creating a new one
"""
                    % (record.id,)
                )
                raise ValidationError(error_message)
