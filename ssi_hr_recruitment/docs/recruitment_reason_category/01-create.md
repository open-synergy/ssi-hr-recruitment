# Create Recruitment Reason Category

> **Module:** `ssi_hr_recruitment`\
> **Model:** `recruitment_reason_category`\
> **Menu:** Human Resource > Configuration > Recruitment > Reason Categories\
> **Actor:** user in group _Recruitment Reason Category_\
> **Inline Actions:** `action_generate_code` (Generate Code)

## Pre-Condition

- **Access:** User is in group _Recruitment Reason Category_.

## Flow

1. Open the **Human Resource > Configuration > Recruitment > Reason Categories** menu.
2. Click the **New** button. **(14.0: "Create")**
3. Fill in the fields:
   - **Name** _(required)_: Enter the name of the reason, for example "Replacement" or
     "Expansion".
   - **Code** _(required)_: Enter a unique code, or **/** to assign it later using
     **Generate Code**.
   - **Notes**: Optional description of when the category is used.
4. Click **Generate Code** in the header to assign the code automatically from the
   `sequence.template` configured for this model. This requires an active
   `sequence.template` for the model. You may also leave **Code** as **/** or type a
   code manually instead.
5. Click **Save**.

## Post-Condition

- A new Recruitment Reason Category record is created and active.
- It becomes selectable in the **Reason Category** field of a Vacancy and in a
  Recruitment Duration.
