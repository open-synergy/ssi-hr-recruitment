// Copyright 2025 OpenSynergy Indonesia
// Copyright 2025 PT. Simetri Sinergi Indonesia
// License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

odoo.define("ssi_hr_recruitment.recruitment_reason_duration_edit_tour", function (
    require
) {
    "use strict";

    var tour = require("web_tour.tour");

    // IK: docs/recruitment_reason_duration/02-edit.md
    tour.register(
        "ssi_hr_recruitment_recruitment_reason_duration_edit",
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
                content: "Open the Configuration menu",
                trigger:
                    '.o_menu_sections [data-menu-xmlid="ssi_hr.menu_human_resource_configuration"]',
            },
            {
                content: "Open the Recruitment Durations menu",
                trigger:
                    '.o_menu_sections [data-menu-xmlid="ssi_hr_recruitment.recruitment_reason_duration_menu"]',
            },
            {
                content: "Recruitment Durations list is displayed",
                trigger:
                    ".o_control_panel .breadcrumb-item.active:contains(Recruitment Durations)",
                extra_trigger: ".o_list_view",
                run: function () {
                    // Assertion only; do not trigger the default click action.
                },
            },
            {
                content: "Open the record",
                trigger: ".o_data_row:contains(TOUR RRD EDIT) .o_data_cell:first",
                extra_trigger: ".o_list_view",
            },
            {
                content: "record form is displayed",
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
                content: "Change the duration",
                trigger: ".o_field_widget[name='duration']",
                extra_trigger: ".o_form_view.o_form_editable",
                run: "text 45",
            },
            {
                content: "Save the record",
                trigger: ".o_form_button_save",
                extra_trigger: ".o_form_view.o_form_editable",
            },
            {
                content: "The duration shows the new value",
                trigger:
                    ".o_form_view.o_form_readonly .o_field_widget[name='duration']:contains(45)",
                run: function () {
                    // Assertion only; do not trigger the default click action.
                },
            },
        ]
    );
});
