# Create Expense Type

> **Module:** `ssi_hr_expense`\
> **Model:** `hr.expense_type`\
> **Menu:** Human Resource > Configuration > Expense > Types\
> **Actor:** user in group `Expense Type`\
> **Inline Actions:** `action_generate_code` (Generate Code), `action_reset_code` (Reset
> code)

## Pre-Condition

- **Config:** An active `sequence.template` for `hr.expense_type` is required for the
  **Generate Code** button to succeed; without it, generating raises an error and the
  **Code** field must be filled in manually instead.
- **Data:** The product category to allow already exists.
- **Data:** The product to allow already exists.
- **Access:** User is in group `Expense Type`.

## Flow

1. Open the **Human Resource > Configuration > Expense > Types** menu.
2. Click the **New** button. **(14.0: "Create")**
3. Fill in the fields:
   - **Expense Type** _(required)_: Enter the name of the expense type.
   - **Code** _(required)_: Enter a unique code identifying this expense type, or enter
     **/** to generate it later with the **Generate Code** button.
   - **Analytic Account** tab — **Selection Method**: Choose how the allowed analytic
     accounts are resolved — **Manual**, **Domain**, or **Python Code**; defaults to
     **Domain** with an empty domain (`[]`), which allows every analytic account.
     **Analytic Accounts**: Select the allowed analytic accounts, shown only when
     **Selection Method** is **Manual**. **Domain**: Enter the domain expression used to
     filter analytic accounts, shown only when **Selection Method** is **Domain**.
     **Python Code**: Enter the code used to compute the allowed analytic accounts,
     shown only when **Selection Method** is **Python Code**.
4. Open the **Product Category** tab to add the product categories employees are allowed
   to submit expenses against. Repeat the following steps as many times as needed, or
   add nothing to allow all categories:
   - Click **Add a line**.
   - Fill in the line with:
     - **Product Category** _(required)_: Select the allowed product category.
     - **Active**: Leave it switched on so the line is applied.
5. Open the **Product** tab to add the products employees are allowed to submit expenses
   against. Repeat the following steps as many times as needed, or add nothing to allow
   all products:
   - Click **Add a line**.
   - Fill in the line with:
     - **Product** _(required)_: Select the allowed product.
     - **Active**: Leave it switched on so the line is applied.
6. Fill in the remaining tabs:
   - **Product Usage** tab — **Allowed**: Optionally select the product usage types
     employees may use for this expense type. **Default**: Select the default product
     usage type, taken from **Allowed**.
   - **Pricelist** tab — **Selection Method**: Choose how the pricelist is determined —
     **Manual**, **Domain**, or **Python Code**. **Pricelists**: Select the allowed
     pricelists, shown only when **Selection Method** is **Manual**. **Domain**: Enter
     the domain used to filter pricelists, shown only when **Selection Method** is
     **Domain**. **Python Code**: Enter the code used to compute the allowed pricelists,
     shown only when **Selection Method** is **Python Code**.
7. Click **Save**.
8. On the header, click **Generate Code** to assign a code automatically from the
   configured `sequence.template`, if the **Code** field was left as **/**. You may also
   type the code directly at step 3 instead. Skipping this leaves the code as **/**
   until it is generated or entered manually. The **Types** list header also provides a
   **Reset code** button (confirmation required) that resets an already assigned code
   back to **/**, making the record eligible for automatic generation again.

## Post-Condition

- A new Expense Type record is created and active.
- The record becomes selectable wherever an Expense Type is required (e.g. cash advance,
  reimbursement).
