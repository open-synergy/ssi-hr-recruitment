# Deactivate Recruitment Duration

> **Module:** `ssi_hr_recruitment`\
> **Model:** `recruitment_reason_duration`\
> **Menu:** Human Resource > Configuration > Recruitment > Recruitment Durations\
> **Actor:** user in group _Recruitment Reason Duration_\
> **Active:** `true` → `false`\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** The record is currently active.
- **Access:** User is in group _Recruitment Reason Duration_.

## Flow

1. Open the **Human Resource > Configuration > Recruitment > Recruitment Durations**
   menu.
2. Select one or more records to deactivate (check the checkbox).
3. Click **Action** > **Archive**.
4. Click **OK** to confirm.

## Post-Condition

- The records are archived and no longer appear in the default list view.
- Archived records cannot be selected in new records that reference a Recruitment
  Duration.
