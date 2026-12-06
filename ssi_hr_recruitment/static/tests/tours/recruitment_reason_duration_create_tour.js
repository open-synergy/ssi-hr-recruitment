// Copyright 2025 OpenSynergy Indonesia
// Copyright 2025 PT. Simetri Sinergi Indonesia
// License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

odoo.define("ssi_hr_recruitment.recruitment_reason_duration_create_tour", function (
    require
) {
    "use strict";

    var tour = require("web_tour.tour");

    // IK: docs/recruitment_reason_duration/01-create.md
    tour.register(
        "ssi_hr_recruitment_recruitment_reason_duration_create",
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
                content: "Select the Reason Category",
                trigger: ".o_field_many2one[name='reason_category_id'] input",
                extra_trigger: ".o_form_view.o_form_editable",
                run: "text TOUR RRD CREATE",
            },
            {
                content: "Pick the Reason Category from the dropdown",
                trigger: ".ui-autocomplete .ui-menu-item a:contains(TOUR RRD CREATE)",
                in_modal: false,
            },
            {
                content: "Fill in the Duration",
                trigger: ".o_field_widget[name='duration']",
                extra_trigger: ".o_form_view.o_form_editable",
                run: "text 21",
            },
            {
                content: "Save the record",
                trigger: ".o_form_button_save",
                extra_trigger: ".o_form_view.o_form_editable",
            },
            {
                content: "Record is saved",
                trigger:
                    ".o_form_view.o_form_readonly .o_field_widget[name='duration']:contains(21)",
                run: function () {
                    // Assertion only; do not trigger the default click action.
                },
            },
        ]
    );
});
