# Print Recruitment Reason Category

> **Module:** `ssi_hr_recruitment`\
> **Model:** `recruitment_reason_category`\
> **Menu:** Human Resource > Configuration > Recruitment > Reason Categories\
> **Actor:** user in group _Recruitment Reason Category_\
> **Requires:** `01-create`

## Pre-Condition

- **Config:** At least one `print_document_type` (with a linked report for
  `recruitment_reason_category`) is configured, so a report is available to select in
  step 4.
- **Access:** User is in group _Recruitment Reason Category_.

## Flow

1. Open the **Human Resource > Configuration > Recruitment > Reason Categories** menu.
2. Open the record to print.
3. Click **Print** in the header.
4. In the **Select Report To Print** wizard, select a **Type** (optional filter) and the
   **Report Template** to generate.
5. Click **Print**.

## Post-Condition

- The selected report is generated and opened/downloaded.
