# Project Methodology

## 1. Overview

The project followed an iterative software-development approach to design, implement and evaluate an object-oriented Python application for household enterprise performance and sustainability monitoring. The work was organised into requirements definition, system design, implementation, testing and evaluation. Development and testing were carried out incrementally, with individual modules examined before their integration into the dashboard.

## 2. Requirements Definition

The system requirements were derived from the need to organise household and enterprise assessment records across baseline and graduation periods. The principal requirements were to generate reproducible demonstration data, accept compatible assessment files, validate records, calculate financial and operational indicators, compare enterprise information across assessment periods and present results through an interactive dashboard.

The application was designed as a monitoring and decision-support tool. It does not use personally identifiable household information, estimate causal programme effects or predict actual business survival.

## 3. Data Generation and Preparation

### 3.1 Synthetic Data Generation

The `SyntheticDataGenerator` class creates synthetic household, business, assessment and business-challenge records. The generator uses Python's seeded random-number generator to make repeated runs reproducible. The default demonstration generates 1,000 households, with baseline and graduation assessment periods set to 2024 and 2026 respectively.

Each household may have zero, one or two businesses. Generated enterprise records include business type, start year and capital source. Each business receives baseline and graduation assessment records containing operating months, fixed-asset value, inventory purchases, operating expenses and sales. Business challenge reports are also generated for the assessment periods.

The generated values are simulated for software development and demonstration. They are not observations from actual programme participants.

### 3.2 External Data Import

The application also supports assessment data supplied as Excel or CSV files. The `DataLoader` handles supported file formats and standardises column names. The `ExcelDataService` supports conversion between application objects and tabular data, including structured Excel workbooks with separate worksheets for households, businesses, business assessments and business challenges.

Uploaded records are prepared for validation before being passed to the analytical components. CSV files contain the flat assessment table, while Excel workbooks can additionally preserve separate household and challenge-report information.

## 4. Data Validation

The `DataValidator` checks whether an assessment dataset is empty and whether required columns are present. It checks key identifiers and business information for missing values, verifies that assessment periods are either `Baseline` or `Graduation`, and checks the validity of business start years and operating months.

Financial fields checked include fixed-asset value, inventory purchases, operating expenses and sales. Missing financial values and zero sales are reported as warnings, while invalid negative financial values and duplicate business-period records are treated as errors. Validation results are returned as a structured output containing a validity status, errors and warnings.

## 5. Analytical Procedures

### 5.1 Financial Performance

The profitability assessment calculates estimated monthly operating surplus as:

**Estimated Operating Surplus = Sales − Inventory Purchases − Operating Expenses**

The estimated monthly profit margin is calculated as the operating surplus divided by sales, multiplied by 100. The margin is not calculated where sales are zero. Where required financial values are missing, the assessment reports incomplete financial data rather than treating missing values as zero.

The operating-surplus measure is an estimate, not verified accounting profit, because inventory purchases may differ from the cost of goods sold.

### 5.2 Operational and Enterprise Monitoring

The system applies separate assessment strategies to examine profitability, operating consistency and asset utilisation. Additional analytics components support business classification, business longevity, household participation, enterprise transitions and reported business challenges.

Baseline and graduation records are compared to describe differences in enterprise indicators and business presence across the two assessment periods. Business challenge analysis summarises reported challenges and examines their relationship with enterprise performance descriptively. These comparisons and associations are not interpreted as causal effects.

## 6. Dashboard Development

Streamlit was used to develop the interactive application interface, while Plotly supports the visual presentation of analytical results. The `DashboardDataService` prepares the outputs required by the dashboard, and the `VisualizationManager` provides chart-generation functionality.

The dashboard is organised into six sections: Overview, Financial Performance, Business Longevity, Sector Analysis, Business Transitions and Business Challenges. Users can select synthetic data or upload compatible assessment records, review validation messages, explore analytical summaries and export data to Excel.

## 7. Testing and Evaluation

Automated tests were implemented using `pytest`. The test suite covers data generation, data loading, data validation, model behaviour, assessment strategies, financial and monitoring analytics, business classification, business longevity, business transitions, challenge analysis, dashboard data preparation, visualisation and Excel data integration.

Testing includes expected outputs and selected invalid-input conditions. The final recorded test run completed with 92 passing tests. The application was also launched through Streamlit and examined using the generated dataset and an exported/re-imported Excel workbook. These checks provided additional evidence that the main data-processing, dashboard and file-exchange workflows operated as intended.

## 8. Methodological Limitations

The demonstration relies on synthetic data and therefore cannot establish the actual performance or sustainability of household enterprises in a programme. Financial indicators depend on the fields available in the assessment records, and the operating-surplus calculation is an estimate. Comparisons across assessment periods are descriptive and do not establish that a programme intervention caused an observed change. The application is intended to demonstrate an analytical workflow and provide a foundation that can be evaluated further using appropriately governed real assessment data.
