# Reset Document Number of Vacancy

> **Module:** `ssi_hr_recruitment`\
> **Model:** `recruitment_vacancy`\
> **Menu:** Human Resource > Recruitment > Vacancies\
> **Actor:** user with the `manual_number_ok` policy\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** The record already has a document number.
- **Config:** An active `policy.template` for this model grants `manual_number_ok` for
  the state of the record to the actor's group.
- **Config:** An active `sequence.template` exists for this model.

## Flow

1. Open the **Human Resource > Recruitment > Vacancies** menu.
2. Open the record whose document number will be reset.
3. Click the **Reset Document Number** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- Document number returns to **/**.
- The record receives an automatic number again when it reaches the state configured for
  numbering.
