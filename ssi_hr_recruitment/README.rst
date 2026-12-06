.. image:: https://img.shields.io/badge/licence-AGPL--3-blue.svg
   :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
   :alt: License: AGPL-3

================
HR - Recruitment
================


Installation
============

To install this module, you need to:

1.  Clone the branch 14.0 of the repository https://github.com/open-synergy/opnsynid-hr
2.  Add the path to this repository in your configuration (addons-path)
3.  Update the module list
4.  Go to menu *Apps -> Apps -> Main Apps*
5.  Search For *HR - Recruitment*
6.  Install the module

Configuration
=============

Recruitment duration
--------------------

To fill the expected join date of a vacancy automatically:

1.  Go to menu *Human Resource -> Configuration -> Recruitment -> Reason Categories*
    and create the reasons why vacancies are opened.
2.  Go to menu *Human Resource -> Configuration -> Recruitment -> Recruitment Durations*
    and create one row per reason category, with the number of days needed to recruit.
    Optionally set a **Job Grade** to make the row specific to that grade; a row without
    job grade applies to all grades.

Duration selection rules
------------------------

* On a draft vacancy, the row matching the **Reason Category** is used. A row with the
  same **Job Grade** wins over the row without job grade.
* **Recruitment Duration** is taken from that row and **Expected Join Date** becomes
  **Date Start** plus the duration. Without a matching row, the entered **Expected Join
  Date** is kept.
* **Expected Join Date** can still be changed manually in draft.
* Once the vacancy leaves draft, the three values are frozen; editing the master data
  does not change vacancies that were already submitted.
* There is one row per reason category and job grade; an empty job grade counts as one
  value.

Extension hooks
---------------

Derived modules can extend the selection by overriding
``_get_reason_duration_criteria`` on ``recruitment_vacancy`` (and
``_compute_reason_duration_id`` to add ``@api.depends``), and the uniqueness key through
``_get_duplicate_reason_duration_criteria`` and ``_check_duplicate_reason_duration`` on
``recruitment_reason_duration``.

Work Instruction
================

* `Create Recruitment Reason Category <docs/recruitment_reason_category/01-create.html>`_
* `Edit Recruitment Reason Category <docs/recruitment_reason_category/02-edit.html>`_
* `Delete Recruitment Reason Category <docs/recruitment_reason_category/03-delete.html>`_
* `Deactivate Recruitment Reason Category <docs/recruitment_reason_category/04-deactivate.html>`_
* `Activate Recruitment Reason Category <docs/recruitment_reason_category/05-activate.html>`_
* `Print Recruitment Reason Category <docs/recruitment_reason_category/06-print.html>`_
* `Create Recruitment Duration <docs/recruitment_reason_duration/01-create.html>`_
* `Edit Recruitment Duration <docs/recruitment_reason_duration/02-edit.html>`_
* `Delete Recruitment Duration <docs/recruitment_reason_duration/03-delete.html>`_
* `Deactivate Recruitment Duration <docs/recruitment_reason_duration/04-deactivate.html>`_
* `Activate Recruitment Duration <docs/recruitment_reason_duration/05-activate.html>`_
* `Create Vacancy <docs/recruitment_vacancy/01-create.html>`_
* `Edit Vacancy <docs/recruitment_vacancy/02-edit.html>`_
* `Delete Vacancy <docs/recruitment_vacancy/03-delete.html>`_
* `Confirm Vacancy <docs/recruitment_vacancy/04-confirm.html>`_
* `Approve Vacancy <docs/recruitment_vacancy/05-approve.html>`_
* `Reject Vacancy <docs/recruitment_vacancy/06-reject.html>`_
* `Finish Vacancy <docs/recruitment_vacancy/09-finish.html>`_
* `Cancel Vacancy <docs/recruitment_vacancy/10-cancel.html>`_
* `Terminate Vacancy <docs/recruitment_vacancy/11-terminate.html>`_
* `Restart Vacancy <docs/recruitment_vacancy/12-restart.html>`_
* `Reset Document Number of Vacancy <docs/recruitment_vacancy/13-reset-number.html>`_
* `Restart Approval Process of Vacancy <docs/recruitment_vacancy/14-restart-approval.html>`_

Bug Tracker
===========

Bugs are tracked on `GitHub Issues
<https://github.com/open-synergy/opnsynid-hr/issues>`_.
In case of trouble, please check there if your issue has already been reported.
If you spotted it first, help us smashing it by providing a detailed
and welcomed feedback.


Credits
=======

Contributors
------------

* Michael Viriyananda <viriyananda.michael@gmail.com>

Maintainer
----------

.. image:: https://simetri-sinergi.id/logo.png
   :alt: PT. Simetri Sinergi Indonesia
   :target: https://simetri-sinergi.id

This module is maintained by the PT. Simetri Sinergi Indonesia.
