# Activate Recruitment Reason Category

> **Module:** `ssi_hr_recruitment`\
> **Model:** `recruitment_reason_category`\
> **Menu:** Human Resource > Configuration > Recruitment > Reason Categories\
> **Actor:** user in group _Recruitment Reason Category_\
> **Active:** `false` → `true`\
> **Requires:** `04-deactivate`

## Pre-Condition

- **Record:** The record is currently archived.
- **Access:** User is in group _Recruitment Reason Category_.

## Flow

1. Open the **Human Resource > Configuration > Recruitment > Reason Categories** menu.
2. Remove the default filter, or apply the **Archived** filter.
3. Select one or more archived records (check the checkbox).
4. Click **Action** > **Unarchive**.

## Post-Condition

- The records are active again and appear in the default list view.
