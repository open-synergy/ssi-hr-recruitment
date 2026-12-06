# Copyright 2025 OpenSynergy Indonesia
# Copyright 2025 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo.tests import HttpSavepointCase, tagged


@tagged("post_install", "-at_install")
class TestUiRecruitmentVacancy(HttpSavepointCase):
    """UI tour test suite for ``recruitment_vacancy``."""

    @classmethod
    def setUpClass(cls):
        """Prepare one vacancy per tour starting state.

        The validator group is granted to ``base.user_admin`` by the module
        data, so admin can open the menu, act as the approver, cancel and
        restart.
        """
        super().setUpClass()
        cls.admin = cls.env.ref("base.user_admin")
        # Pre-Condition master data, picked through the UI by the create tour.
        cls.grade = cls.env["hr.job_grade"].create(
            {"name": "TOUR RV GRADE", "code": "TOURRVG"}
        )
        cls.env["recruitment_reason_category"].create(
            {"name": "TOUR RV REASON", "code": "TOURRVR"}
        )
        cls.job_create = cls.env["hr.job"].create(
            {"name": "TOUR RV JOB CREATE", "job_grade_ids": [(6, 0, cls.grade.ids)]}
        )
        cls.cancel_reason = cls.env["base.cancel_reason"].create(
            {"name": "TOUR RV CANCEL REASON", "code": "TOURRVCXL", "global_use": True}
        )

        # Records prepared in the starting state each tour begins from.
        cls._prepare_vacancy("TOUR RV EDIT")
        cls._prepare_vacancy("TOUR RV DELETE")
        cls._prepare_vacancy("TOUR RV CONFIRM")
        cls._prepare_vacancy("TOUR RV CANCEL")
        for name in ("TOUR RV APPROVE", "TOUR RV REJECT"):
            cls._prepare_vacancy(name).with_context(
                bypass_policy_check=True
            ).action_confirm()
        finish = cls._prepare_vacancy("TOUR RV FINISH")
        finish.with_context(bypass_policy_check=True).action_confirm()
        finish.invalidate_cache()
        finish.with_user(cls.admin).with_context(
            bypass_policy_check=True
        ).action_approve_approval()
        cls._prepare_vacancy("TOUR RV RESTART").with_context(
            bypass_policy_check=True
        ).action_cancel()

    @classmethod
    def _prepare_vacancy(cls, name):
        """Create a draft vacancy for a uniquely named job position.

        :param name: job position name used by the tour to find the record
        :return: the new ``recruitment_vacancy`` record
        """
        job = cls.env["hr.job"].create({"name": name})
        return cls.env["recruitment_vacancy"].create(
            {
                "user_id": cls.admin.id,
                "job_id": job.id,
                "applicant_number": 1,
                "date_start": "2026-01-01",
                "date_end": "2026-12-31",
            }
        )

    def test_create(self):
        """Run the create tour.

        IK: docs/recruitment_vacancy/01-create.md
        """
        self.start_tour(
            "/web",
            "ssi_hr_recruitment_recruitment_vacancy_create",
            login="admin",
        )

    def test_edit(self):
        """Run the edit tour.

        IK: docs/recruitment_vacancy/02-edit.md
        """
        self.start_tour(
            "/web",
            "ssi_hr_recruitment_recruitment_vacancy_edit",
            login="admin",
        )

    def test_delete(self):
        """Run the delete tour.

        IK: docs/recruitment_vacancy/03-delete.md
        """
        self.start_tour(
            "/web",
            "ssi_hr_recruitment_recruitment_vacancy_delete",
            login="admin",
        )

    def test_confirm(self):
        """Run the confirm tour.

        IK: docs/recruitment_vacancy/04-confirm.md
        """
        self.start_tour(
            "/web",
            "ssi_hr_recruitment_recruitment_vacancy_confirm",
            login="admin",
        )

    def test_approve(self):
        """Run the approve tour.

        IK: docs/recruitment_vacancy/05-approve.md
        """
        self.start_tour(
            "/web",
            "ssi_hr_recruitment_recruitment_vacancy_approve",
            login="admin",
        )

    def test_reject(self):
        """Run the reject tour.

        IK: docs/recruitment_vacancy/06-reject.md
        """
        self.start_tour(
            "/web",
            "ssi_hr_recruitment_recruitment_vacancy_reject",
            login="admin",
        )

    def test_finish(self):
        """Run the finish tour.

        IK: docs/recruitment_vacancy/09-finish.md
        """
        self.start_tour(
            "/web",
            "ssi_hr_recruitment_recruitment_vacancy_finish",
            login="admin",
        )

    def test_cancel(self):
        """Run the cancel tour.

        IK: docs/recruitment_vacancy/10-cancel.md
        """
        self.start_tour(
            "/web",
            "ssi_hr_recruitment_recruitment_vacancy_cancel",
            login="admin",
        )

    def test_restart(self):
        """Run the restart tour.

        IK: docs/recruitment_vacancy/12-restart.md
        """
        self.start_tour(
            "/web",
            "ssi_hr_recruitment_recruitment_vacancy_restart",
            login="admin",
        )
