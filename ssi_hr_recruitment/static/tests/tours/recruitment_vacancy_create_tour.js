// Copyright 2025 OpenSynergy Indonesia
// Copyright 2025 PT. Simetri Sinergi Indonesia
// License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

odoo.define("ssi_hr_recruitment.recruitment_vacancy_create_tour", function (require) {
    "use strict";

    var tour = require("web_tour.tour");

    // IK: docs/recruitment_vacancy/01-create.md
    tour.register(
        "ssi_hr_recruitment_recruitment_vacancy_create",
        {
            test: true,
            url: "/web",
        },
        [
            tour.stepUtils.showAppsMenuItem(),
            {
                content: "Open the Human Resource app",
                trigger: '.o_app[data-menu-xmlid="ssi_hr.menu_root_human_resource"]',
            },
            {
                content: "Open the Recruitment menu",
                trigger:
                    '.o_menu_sections [data-menu-xmlid="ssi_hr_recruitment.recruitment_menu"]',
            },
            {
                content: "Open the Vacancies menu",
                trigger:
                    '.o_menu_sections [data-menu-xmlid="ssi_hr_recruitment.recruitment_vacancy_menu"]',
            },
            {
                content: "Vacancies list is displayed",
                trigger: ".o_control_panel .breadcrumb-item.active:contains(Vacancies)",
                extra_trigger: ".o_list_view",
                run: function () {
                    // Assertion only; do not trigger the default click action.
                },
            },
            {
                content: "Click Create",
                trigger: ".o_list_button_add",
                extra_trigger: ".o_list_view",
            },
            {
                content: "Form is open in edit mode",
                trigger: ".o_form_view.o_form_editable",
                run: function () {
                    // Assertion only; do not trigger the default click action.
                },
            },
            {
                content: "Select the Job Position",
                trigger: ".o_field_many2one[name='job_id'] input",
                extra_trigger: ".o_form_view.o_form_editable",
                run: "text TOUR RV JOB CREATE",
            },
            {
                content: "Pick the Job Position from the dropdown",
                trigger:
                    ".ui-autocomplete .ui-menu-item a:contains(TOUR RV JOB CREATE)",
                in_modal: false,
            },
            {
                content: "Select the Job Grade",
                trigger: ".o_field_many2one[name='job_grade_id'] input",
                extra_trigger: ".o_form_view.o_form_editable",
                run: "text TOUR RV GRADE",
            },
            {
                content: "Pick the Job Grade from the dropdown",
                trigger: ".ui-autocomplete .ui-menu-item a:contains(TOUR RV GRADE)",
                in_modal: false,
            },
            {
                content: "Fill in Expected New Employees",
                trigger: ".o_field_widget[name='applicant_number']",
                extra_trigger: ".o_form_view.o_form_editable",
                run: "text 1",
            },
            {
                content: "Fill in Date Start",
                trigger: ".o_field_widget[name='date_start'] input",
                extra_trigger: ".o_form_view.o_form_editable",
                run: "text 01/01/2026",
            },
            {
                content: "Fill in Date End",
                trigger: ".o_field_widget[name='date_end'] input",
                extra_trigger: ".o_form_view.o_form_editable",
                run: "text 12/31/2026",
            },
            {
                content: "Select the Reason Category",
                trigger: ".o_field_many2one[name='reason_category_id'] input",
                extra_trigger: ".o_form_view.o_form_editable",
                run: "text TOUR RV REASON",
            },
            {
                content: "Pick the Reason Category from the dropdown",
                trigger: ".ui-autocomplete .ui-menu-item a:contains(TOUR RV REASON)",
                in_modal: false,
            },
            {
                content: "Save the record",
                trigger: ".o_form_button_save",
                extra_trigger: ".o_form_view.o_form_editable",
            },
            {
                content: "Vacancy is saved and in Draft status",
                trigger:
                    ".o_statusbar_status .o_arrow_button[data-value='draft'].btn-primary",
                extra_trigger: ".o_form_view.o_form_readonly",
                run: function () {
                    // Assertion only; do not trigger the default click action.
                },
            },
        ]
    );
});
