# Create Recruitment Duration

> **Module:** `ssi_hr_recruitment`\
> **Model:** `recruitment_reason_duration`\
> **Menu:** Human Resource > Configuration > Recruitment > Recruitment Durations\
> **Actor:** user in group _Recruitment Reason Duration_

## Pre-Condition

- **Data:** A reason category exists (see
  `docs/recruitment_reason_category/01-create.md`).
- **Access:** User is in group _Recruitment Reason Duration_.

## Flow

1. Open the **Human Resource > Configuration > Recruitment > Recruitment Durations**
   menu.
2. Click the **New** button. **(14.0: "Create")**
3. Fill in the fields:
   - **Reason Category** _(required)_: Select the reason category.
   - **Job Grade**: Select the job grade this duration applies to. Leave it empty to
     apply to all job grades; a row with a job grade takes precedence over the empty
     one.
   - **Duration (Days)** _(required)_: Enter the number of days needed to recruit. It
     must be greater than zero.
   - **Active**: Defaults to active.
4. Click **Save**.

## Post-Condition

- A new Recruitment Duration record is created and active.
- It becomes selectable to compute the **Recruitment Duration** and **Expected Join
  Date** of a Vacancy.
