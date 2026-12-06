// Copyright 2025 OpenSynergy Indonesia
// Copyright 2025 PT. Simetri Sinergi Indonesia
// License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

odoo.define("ssi_hr_recruitment.recruitment_vacancy_edit_tour", function (require) {
    "use strict";

    var tour = require("web_tour.tour");

    // IK: docs/recruitment_vacancy/02-edit.md
    tour.register(
        "ssi_hr_recruitment_recruitment_vacancy_edit",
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
                content: "Open the vacancy",
                trigger: ".o_data_row:contains(TOUR RV EDIT) .o_data_cell:first",
                extra_trigger: ".o_list_view",
            },
            {
                content: "vacancy form is displayed",
                trigger: ".o_form_view",
                run: function () {
                    // Assertion only; do not trigger the default click action.
                },
            },
            {
                content: "Click the Edit button",
                trigger: ".o_form_button_edit",
            },
            {
                content: "Form is now editable",
                trigger: ".o_form_view.o_form_editable",
                run: function () {
                    // Assertion only; do not trigger the default click action.
                },
            },
            {
                content: "Change Expected New Employees",
                trigger: ".o_field_widget[name='applicant_number']",
                extra_trigger: ".o_form_view.o_form_editable",
                run: "text 7",
            },
            {
                content: "Save the record",
                trigger: ".o_form_button_save",
                extra_trigger: ".o_form_view.o_form_editable",
            },
            {
                content: "The value is updated",
                trigger:
                    ".o_form_view.o_form_readonly .o_field_widget[name='applicant_number']:contains(7)",
                run: function () {
                    // Assertion only; do not trigger the default click action.
                },
            },
        ]
    );
});
