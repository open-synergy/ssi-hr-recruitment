# Copyright 2025 OpenSynergy Indonesia
# Copyright 2025 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestRecruitmentVacancyAutoDone(YamlTransactionCase):
    """Cover the automatic open to done transition of a vacancy."""

    def test_recruitment_vacancy_auto_done(self):
        """Run the auto done scenarios of the vacancy.

        The scenarios check that the vacancy is closed by the automation
        once all expected applicants are recruited, and stays open before.
        They also check that a vacancy with a zero target is never closed
        automatically, whether created or edited that way.
        """
        self.run_yaml_scenario("test_data_recruitment_vacancy_auto_done.yaml")
