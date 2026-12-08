# Data Dictionary

## 1. Purpose

This document describes the principal data entities and fields used by the Enterprise Performance and Sustainability Analytics System. It covers the household, business, assessment and business-challenge records, together with the tabular structure used for Excel and CSV exchange.

The system uses synthetic records for demonstration and testing. Financial amounts are recorded in Uganda Shillings (UGX), and financial and operational assessment values relate to a specific assessment period.

## 2. Core Data Entities

### 2.1 Household

A household is the parent entity in the data model. A household can have zero, one or more businesses.

| Field | Data type | Description |
|---|---|---|
| `household_id` | String | Unique identifier assigned to a household. |
| `businesses` | Collection of `Business` objects | Businesses associated with the household. This is an object relationship rather than a separate scalar field in the exported household sheet. |
| `business_count` | Integer | Number of businesses associated with the household; included in the exported `Households` worksheet. |

### 2.2 Business

A business represents an enterprise owned by a household. Its identity and basic characteristics remain consistent across assessment periods.

| Field | Data type | Description |
|---|---|---|
| `business_id` | String | Unique identifier assigned to the enterprise. |
| `business_type` | String | Enterprise activity or category, such as retail, crop farming, tailoring or mobile money. |
| `start_year` | Integer | Calendar year in which the enterprise started operating. |
| `capital_source` | String | Reported source of business capital, such as personal savings, VSLA loan, family support or bank loan. |
| `assessments` | Collection of `BusinessAssessment` objects | Assessment records associated with the enterprise. |

### 2.3 Business Assessment

A business assessment stores the financial and operational information recorded for an enterprise during a particular assessment period.

| Field | Data type | Description |
|---|---|---|
| `assessment_period` | String | Assessment round. The accepted values in the model are `Baseline` and `Graduation`. |
| `assessment_year` | Integer | Calendar year associated with the assessment. |
| `operating_months` | Integer | Number of months the enterprise operated during the assessment reference period. The data validator requires an integer from 0 to 12. |
| `fixed_asset_value` | Float or missing | Replacement value of the enterprise's fixed assets at assessment, measured in UGX. |
| `inventory_purchases` | Float or missing | Value of inventory purchases during the monthly financial reference period, measured in UGX. |
| `operating_expenses` | Float or missing | Operating expenses during the monthly financial reference period, measured in UGX. |
| `sales` | Float or missing | Sales during the monthly financial reference period, measured in UGX. |

The system calculates an estimated monthly operating surplus as:

`Operating surplus estimate = sales - inventory_purchases - operating_expenses`

This is an estimate, not verified accounting profit, because inventory purchases may differ from the cost of goods sold.

### 2.4 Business Challenge Report

A business challenge report stores challenges reported for an enterprise during an assessment period.

| Field | Data type | Description |
|---|---|---|
| `report_id` | String | Identifier assigned to the challenge report. |
| `business_id` | String | Identifier of the enterprise associated with the report. |
| `assessment_period` | String | Assessment round to which the report relates: `Baseline` or `Graduation`. |
| `challenge_codes` | List of integers | Codes identifying the reported business challenges. |
| `other_description` | String or missing | Text description supplied when the `Others, specify` challenge code is selected. |

The challenge codes implemented in the model are:

| Code | Challenge |
|---:|---|
| 1 | Poor bookkeeping |
| 2 | Mismanagement of funds |
| 3 | Theft |
| 4 | Debt burden |
| 5 | Lack of information about prevailing market prices |
| 6 | Competition/Price wars |
| 7 | Poor health (Sickness) |
| 8 | Unfavourable government policies |
| 97 | Others, specify |

## 3. Excel Workbook Structure

The `ExcelDataService` exports the system's records into a workbook with four worksheets.

| Worksheet | Main fields | Purpose |
|---|---|---|
| `Households` | `household_id`, `business_count` | Household identifiers and the number of associated businesses. This sheet also preserves households with no businesses during workbook re-import. |
| `Businesses` | `household_id`, `business_id`, `business_type`, `start_year`, `capital_source` | Business identity, household relationship and enterprise characteristics. |
| `Business_Assessments` | Household and business identifiers, business characteristics, assessment fields and financial/operational values | Main flat assessment table used for enterprise analysis and re-import. |
| `Business_Challenges` | `report_id`, `business_id`, `assessment_period`, `challenge_codes`, `other_description` | Reported enterprise challenges. Challenge codes are stored as semicolon-separated values in the workbook. |

The `Business_Assessments` worksheet includes the following columns:

- `household_id`
- `business_id`
- `business_type`
- `start_year`
- `capital_source`
- `assessment_period`
- `assessment_year`
- `operating_months`
- `fixed_asset_value`
- `inventory_purchases`
- `operating_expenses`
- `sales`

## 4. CSV Input Structure

CSV input is treated as a flat assessment table. The validator requires the following columns:

- `household_id`
- `business_id`
- `business_type`
- `start_year`
- `assessment_period`
- `operating_months`
- `fixed_asset_value`
- `inventory_purchases`
- `operating_expenses`
- `sales`

For reconstruction through `ExcelDataService`, `assessment_year` is also required. `capital_source` is used when present; if it is absent during reconstruction, the service assigns `Not specified`.

Column names are standardised by trimming surrounding spaces, converting names to lowercase and replacing spaces with underscores.

## 5. Validation and Data Handling Rules

The `DataValidator` applies the following checks to assessment tables:

1. The dataset must not be empty, and all required columns must be present.
2. Household and business identifiers, business type and assessment period must not be blank.
3. Assessment period must be either `Baseline` or `Graduation`.
4. Business start year must be numeric and at least 1900.
5. Operating months must be an integer between 0 and 12, inclusive.
6. Financial values must not be negative. Missing financial values generate warnings rather than validation errors.
7. Zero sales generate a warning and are not automatically treated as an error.
8. Duplicate records for the same `business_id` and `assessment_period` generate validation errors.

The model also prevents a business from receiving more than one assessment for the same assessment period and prevents duplicate business identifiers within a household.

## 6. Missing Values and Units

Financial fields may be missing in uploaded data. The validator reports these as warnings. During Excel/CSV reconstruction, missing financial values are represented as `None` in the `BusinessAssessment` object. Financial amounts are expressed in UGX. `fixed_asset_value` is a replacement value at the time of assessment, while sales, inventory purchases and operating expenses are monthly values.

## 7. Scope Notes

This dictionary describes the fields and structures implemented in the current application. It does not define additional programme variables that are not represented in the source code or exported workbook. Synthetic data values are for software testing and demonstration and should not be interpreted as actual household or programme results.
