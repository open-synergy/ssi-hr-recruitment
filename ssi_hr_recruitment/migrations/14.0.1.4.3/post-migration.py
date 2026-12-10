# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
#
# Migration: 14.0.1.4.2 -> 14.0.1.4.3
#
# Changes: all_recruited is now True only when the vacancy target is
#          greater than zero and the recruited applicants reach it.
#          Vacancies with a target of zero were stored as True before.
#
#          Both fields of the shared compute group are recomputed for
#          every vacancy, archived ones included. The base automation
#          does not fire during migration, so no vacancy is closed
#          here; the script only logs how many open vacancies still
#          carry all_recruited = True for manual review.

import logging

from openupgradelib import openupgrade

_logger = logging.getLogger(__name__)


@openupgrade.migrate()
def migrate(env, version):
    """Recompute the recruited counter and flag of every vacancy.

    :param env: the migration environment
    :param version: the version being migrated to (unused)
    :return: nothing; updates ``recruitment_vacancy`` rows
    """
    vacancies = env["recruitment_vacancy"].with_context(active_test=False).search([])
    if not vacancies:
        _logger.info("No recruitment_vacancy row to recompute.")
        return
    for field_name in ("applicant_recruited", "all_recruited"):
        env.add_to_compute(vacancies._fields[field_name], vacancies)
    vacancies.flush(["applicant_recruited", "all_recruited"])
    _logger.info(
        "Recomputed applicant_recruited and all_recruited on %s "
        "recruitment_vacancy row(s).",
        len(vacancies),
    )
    openupgrade.logged_query(
        env.cr,
        """
        SELECT COUNT(*) FROM recruitment_vacancy
        WHERE state = 'open' AND all_recruited
        """,
    )
    _logger.info(
        "Open recruitment_vacancy row(s) with all_recruited = True after "
        "recompute: %s (not closed by this script).",
        env.cr.fetchone()[0],
    )
