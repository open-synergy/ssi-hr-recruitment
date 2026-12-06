# Copyright 2025 OpenSynergy Indonesia
# Copyright 2025 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import models


class RecruitmentReasonCategory(models.Model):
    """Master data of the reasons why a vacancy is opened.

    Used by vacancies to look up the recruitment duration configured in
    recruitment_reason_duration.
    """

    _name = "recruitment_reason_category"
    _inherit = ["mixin.master_data"]
    _description = "Recruitment Reason Category"
