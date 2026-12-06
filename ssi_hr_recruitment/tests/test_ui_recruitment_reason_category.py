# Copyright 2025 OpenSynergy Indonesia
# Copyright 2025 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo.tests import HttpSavepointCase, tagged


@tagged("post_install", "-at_install")
class TestUiRecruitmentReasonCategory(HttpSavepointCase):
    """UI tour test suite for ``recruitment_reason_category``."""

    @classmethod
    def setUpClass(cls):
        """Prepare one record per tour starting state.

        The configurator group is granted to ``base.user_admin`` by the
        module data, so admin can open the configuration menu.
        """
        super().setUpClass()
        obj = cls.env["recruitment_reason_category"]
        obj.create({"name": "TOUR RRC EDIT", "code": "TOURRRCE"})
        obj.create({"name": "TOUR RRC DELETE", "code": "TOURRRCD"})

    def test_create(self):
        """Run the create tour.

        IK: docs/recruitment_reason_category/01-create.md
        """
        self.start_tour(
            "/web",
            "ssi_hr_recruitment_recruitment_reason_category_create",
            login="admin",
        )

    def test_edit(self):
        """Run the edit tour.

        IK: docs/recruitment_reason_category/02-edit.md
        """
        self.start_tour(
            "/web",
            "ssi_hr_recruitment_recruitment_reason_category_edit",
            login="admin",
        )

    def test_delete(self):
        """Run the delete tour.

        IK: docs/recruitment_reason_category/03-delete.md
        """
        self.start_tour(
            "/web",
            "ssi_hr_recruitment_recruitment_reason_category_delete",
            login="admin",
        )
