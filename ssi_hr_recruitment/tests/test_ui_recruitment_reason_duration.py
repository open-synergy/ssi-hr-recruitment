# Copyright 2025 OpenSynergy Indonesia
# Copyright 2025 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo.tests import HttpSavepointCase, tagged


@tagged("post_install", "-at_install")
class TestUiRecruitmentReasonDuration(HttpSavepointCase):
    """UI tour test suite for ``recruitment_reason_duration``."""

    @classmethod
    def setUpClass(cls):
        """Prepare the reason categories and the duration rows.

        The configurator group is granted to ``base.user_admin`` by the
        module data, so admin can open the configuration menu.
        """
        super().setUpClass()
        category = cls.env["recruitment_reason_category"]
        duration = cls.env["recruitment_reason_duration"]
        # Picked through the UI by the create tour.
        category.create({"name": "TOUR RRD CREATE", "code": "TOURRRDC"})
        for marker, code, days in (
            ("TOUR RRD EDIT", "TOURRRDE", 14),
            ("TOUR RRD DELETE", "TOURRRDD", 10),
        ):
            duration.create(
                {
                    "reason_category_id": category.create(
                        {"name": marker, "code": code}
                    ).id,
                    "duration": days,
                }
            )

    def test_create(self):
        """Run the create tour.

        IK: docs/recruitment_reason_duration/01-create.md
        """
        self.start_tour(
            "/web",
            "ssi_hr_recruitment_recruitment_reason_duration_create",
            login="admin",
        )

    def test_edit(self):
        """Run the edit tour.

        IK: docs/recruitment_reason_duration/02-edit.md
        """
        self.start_tour(
            "/web",
            "ssi_hr_recruitment_recruitment_reason_duration_edit",
            login="admin",
        )

    def test_delete(self):
        """Run the delete tour.

        IK: docs/recruitment_reason_duration/03-delete.md
        """
        self.start_tour(
            "/web",
            "ssi_hr_recruitment_recruitment_reason_duration_delete",
            login="admin",
        )
