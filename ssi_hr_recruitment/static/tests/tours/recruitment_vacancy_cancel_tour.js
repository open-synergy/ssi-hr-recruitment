// Copyright 2025 OpenSynergy Indonesia
// Copyright 2025 PT. Simetri Sinergi Indonesia
// License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

odoo.define("ssi_hr_recruitment.recruitment_vacancy_cancel_tour", function (require) {
    "use strict";

    var tour = require("web_tour.tour");

    // IK: docs/recruitment_vacancy/10-cancel.md
    tour.register(
        "ssi_hr_recruitment_recruitment_vacancy_cancel",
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
                trigger: ".o_data_row:contains(TOUR RV CANCEL) .o_data_cell:first",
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
                content: "Click the Cancel button",
                trigger: ".o_statusbar_buttons button:enabled:contains(Cancel)",
                extra_trigger: ".o_form_view",
            },
            {
                content: "The cancellation reason wizard is displayed",
                trigger: ".o_form_view",
                run: function () {
                    // Assertion only; do not trigger the default click action.
                },
            },
            {
                content: "Select the cancellation reason",
                trigger:
                    ".o_field_widget[name='cancel_reason_id'] .o_radio_item label:contains(TOUR RV CANCEL REASON)",
            },
            {
                content: "Confirm the wizard",
                trigger: ".modal-footer button[name='action_confirm']",
            },
            {
                content: "Confirm the dialog",
                trigger: ".modal-footer button.btn-primary",
            },
            {
                content: "Status is Cancelled",
                trigger:
                    ".o_statusbar_status .o_arrow_button[data-value='cancel'].btn-primary",
                extra_trigger: "body:not(:has(.modal))",
                run: function () {
                    // Assertion only; do not trigger the default click action.
                },
            },
        ]
    );
});
