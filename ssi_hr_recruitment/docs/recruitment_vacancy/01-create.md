# Create Vacancy

> **Module:** `ssi_hr_recruitment`\
> **Model:** `recruitment_vacancy`\
> **Menu:** Human Resource > Recruitment > Vacancies\
> **Actor:** user in group _Vacancy / User_\
> **State:** `—` → `draft`

## Pre-Condition

- **Data:** A job position exists. To pick a job grade, the job position has at least
  one job grade.
- **Data:** A reason category exists (see
  `docs/recruitment_reason_category/01-create.md`).
- **Config:** A recruitment duration exists for the reason category (see
  `docs/recruitment_reason_duration/01-create.md`), otherwise the duration stays 0 and
  **Expected Join Date** is not filled.
- **Config:** An active `sequence.template` exists for this model.
- **Access:** User is in group _Vacancy / User_.

## Flow

1. Open the **Human Resource > Recruitment > Vacancies** menu.
2. Click the **New** button. **(14.0: "Create")**
3. Fill in the fields in the header:
   - **Job Position** _(required)_: Select the job position to recruit.
   - **Job Grade**: Select the job grade of the vacancy. Only the job grades of the
     selected job position are offered.
   - **Expected New Employees**: Enter the number of employees to recruit.
   - **Date Start** _(required)_: Enter the first day of the vacancy period.
   - **Date End** _(required)_: Enter the last day of the vacancy period.
   - **Reason Category**: Select the reason why the vacancy is needed.
   - **Recruitment Duration (Days)**: Automatically filled from the duration master that
     matches **Reason Category** and **Job Grade**. Read-only.
   - **Expected Join Date**: Automatically filled with **Date Start** plus the
     recruitment duration. You can still change it manually while the vacancy is in
     **Draft**.
4. Open the **Reason** tab and describe the reason in free text (optional).
5. Click **Save**.

## Post-Condition

- A new Vacancy record is created in **Draft** status.
- The matching duration row is chosen: the row with the same **Job Grade** wins over the
  row with an empty **Job Grade**. Without a matching row **Expected Join Date** keeps
  the value you entered.
- Document number is still **/** (not yet generated). It is generated when the vacancy
  is approved and becomes **In Progress**.
