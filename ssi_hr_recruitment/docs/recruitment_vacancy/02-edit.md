# Edit Vacancy

> **Module:** `ssi_hr_recruitment`\
> **Model:** `recruitment_vacancy`\
> **Menu:** Human Resource > Recruitment > Vacancies\
> **Actor:** user in group _Vacancy / User_\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** Status is **Draft**.
- **Access:** User is in group _Vacancy / User_.

## Flow

1. Open the **Human Resource > Recruitment > Vacancies** menu.
2. Find and open the record to edit.
3. Click the **Edit** button. **(14.0 only — the form opens directly editable on
   16.0+)**
4. Change the fields that need to change, for example **Expected New Employees**,
   **Reason Category** or **Job Grade**.
5. Click **Save**.

## Post-Condition

- The record is updated with the new values.
- Changing **Reason Category**, **Job Grade** or **Date Start** recomputes **Recruitment
  Duration** and **Expected Join Date** while the vacancy is in **Draft**; a manual
  **Expected Join Date** is overwritten when that happens.
