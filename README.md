# Enterprise Performance and Sustainability Analytics System

A Python-based, object-oriented decision-support system for monitoring household enterprises in last-mile communities in Uganda.

link: https://github.com/akampa-776-agea/enterprise-performance-sustainability-analytics.git

## 1. Project Overview

The Enterprise Performance and Sustainability Analytics System is designed to support the monitoring and analysis of household enterprise performance across baseline and graduation assessments.

The system applies Object-Oriented Programming (OOP) principles to organise household and business information, calculate financial and operational indicators, assess business characteristics, and present analytical results through an interactive Streamlit dashboard.

The system uses reproducible synthetic household enterprise data to demonstrate its functionality.

## 2. Project Objectives

The main objectives are to:

- Develop an object-oriented system for managing household and enterprise assessment information.
- Generate reproducible synthetic household enterprise datasets.
- Calculate estimated monthly operating surplus, profit margin, operating consistency and asset utilisation.
- Classify businesses by economic sector and business longevity.
- Monitor household participation and enterprise performance across assessment periods.
- Analyse business transitions and owner-reported business challenges.
- Present analytical findings through interactive visualisations and tables.

## 3. Key System Features

### 3.1 Household and Enterprise Management
- Represents households and their associated businesses.
- Supports households with zero or more businesses.
- Maintains business assessment records across baseline and graduation periods.

### 3.2 Synthetic Data Generation
- Generates 1,000 households by default.
- Supports reproducible data generation using a configurable random seed.
- Generates enterprise characteristics, financial assessments and business challenge reports.

### 3.3 Excel/CSV Import and Excel Export
- Allows users to select a compatible Excel or CSV assessment dataset from the dashboard sidebar.
- Validates uploaded assessment records before passing them to the analytics components.
- Exports the reproducible synthetic dataset to an Excel workbook with separate `Households`, `Businesses`, `Business_Assessments` and `Business_Challenges` worksheets.
- Allows compatible uploaded records to be downloaded as a structured Excel workbook.

For uploaded assessment data, the flat assessment table must contain `household_id`, `business_id`, `business_type`, `start_year`, `assessment_period`, `assessment_year`, `operating_months`, `fixed_asset_value`, `inventory_purchases`, `operating_expenses` and `sales`. Assessment periods must be `Baseline` or `Graduation`. For multi-sheet workbooks, the application reads `Business_Assessments` and can also use the `Households` and `Business_Challenges` worksheets. A CSV upload contains the assessment table only; it cannot carry the separate household and challenge worksheets.

### 3.4 Financial and Operational Analytics
The system calculates:

- Estimated monthly operating surplus.
- Estimated monthly profit margin.
- Operating consistency.
- Asset utilisation.

Estimated monthly operating surplus is calculated as:

**Operating Surplus = Monthly Sales − Inventory Purchases − Operating Expenses**

This is an analytical estimate and should not be interpreted as verified accounting profit.

### 3.5 Business Classification and Longevity

Businesses are classified into three economic sectors:

- Primary
- Secondary
- Tertiary

Business longevity is categorised as:

| Category | Business age |
|---|---|
| Startup | Less than 2 years |
| Maturing | 2–4 years |
| Established | 5 years or more |

### 3.5 Monitoring and Transition Analysis

The system supports:

- Household participation analysis.
- Enterprise-level financial summaries.
- Household-level financial summaries.
- Baseline-to-graduation participation transitions.
- Business presence comparisons.
- Business longevity comparisons.
- Changes in estimated operating surplus.

### 3.6 Business Challenge Analysis

The system records and analyses owner-reported business challenges, including poor bookkeeping, mismanagement of funds, theft, debt burden, market information constraints, competition, poor health and unfavourable government policies.

Challenge analysis examines reported frequencies and associations with business performance. These associations do not establish causality.

### 3.7 Interactive Dashboard

The Streamlit dashboard provides six main sections:

1. Overview
2. Financial Performance
3. Business Longevity
4. Sector Analysis
5. Business Transitions
6. Business Challenges

The visualisations use Plotly

## 4. Technology Stack

| Technology | Application |
|---|---|
| Python | Core programming language |
| Object-Oriented Programming | System architecture |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| Streamlit | Interactive dashboard |
| Plotly | Interactive visualisations |
| Pytest | Automated testing |
| OpenPyXL | Excel file support |

## 5. Project Structure

```text
enterprise_analytics_sytsem/
│
├── app.py
├── README.md
├── requirements.txt
├── pytest.ini
│
├── data/
│
├── docs/
│
├── src/
│   ├── analytics/
│   │   ├── business_challenge_analytics.py
│   │   ├── business_classification.py
│   │   ├── business_longevity.py
│   │   ├── business_transition.py
│   │   ├── dashboard_data_service.py
│   │   ├── financial_engine.py
│   │   ├── monitoring_analytics.py
│   │   ├── monitoring_engine.py
│   │   └── performance_analytics.py
│   │
│   ├── assessments/
│   │   ├── assessment_strategy.py
│   │   ├── asset_utilization_assessment.py
│   │   ├── base_assessment.py
│   │   ├── operating_consistency_assessment.py
│   │   ├── performance_engine.py
│   │   └── profitability_assessment.py
│   │
│   ├── config/
│   ├── data_management/
│   ├── models/
│   ├── validation/
│   └── visualization/
│
└── tests/
```

## 6. Object-Oriented Programming Implementation

The project demonstrates the four fundamental OOP principles.

### Encapsulation
Household, business and assessment classes encapsulate their attributes and expose controlled access through properties and methods.

### Abstraction
The `AssessmentStrategy` abstract base class defines a common interface for assessment strategies.

### Inheritance
Specific assessment classes inherit from `AssessmentStrategy`, including:

- `ProfitabilityAssessment`
- `OperatingConsistencyAssessment`
- `AssetUtilizationAssessment`

### Polymorphism
Different assessment strategies implement the common `assess()` method. The performance analytics engine executes registered strategies through this shared interface.

## 7. Installation and Setup

### Prerequisites

- Python 3.14.3
- Git
- A Python-compatible development environment such as Visual Studio Code.

### Step 1: Clone the repository

```bash
git clone https://github.com/akampa-776-agea/enterprise-performance-sustainability-analytics.git
```

Replace the placeholder with the actual repository URL.

### Step 2: Navigate to the project directory

```bash
cd enterprise-performance-sustainability-analytics
```

### Step 3: Create a virtual environment

```bash
python -m venv .venv
```

### Step 4: Activate the virtual environment

On Windows Command Prompt:

```cmd
.venv\Scripts\activate.bat
```

### Step 5: Install dependencies

```bash
python -m pip install -r requirements.txt
```

## 8. Running the Application

After activating the virtual environment and installing the dependencies, run:

```bash
python -m streamlit run app.py
```

Streamlit will provide a local URL through which the dashboard can be accessed in a web browser.

## 9. Running Automated Tests

The project uses Pytest for automated testing.

Run the complete test suite using:

```bash
python -m pytest -v
```

To run tests for a particular component:

```bash
python -m pytest tests/test_business_transition.py -v
```

The tests cover the principal models, assessment strategies, analytics components, data management, validation and visualisation functionality.

## 10. Data and Analytical Considerations

- The default demonstration dataset is synthetic and does not represent actual household observations.
- Baseline and graduation comparisons are descriptive and do not establish causal programme effects.
- Missing financial values are not automatically treated as zero.
- Negative operating surplus is a valid analytical outcome.
- Financial summaries are based on available valid enterprise assessment records.
- Households without businesses are not automatically assigned zero business income.
- A business appearing in only one assessment period is not automatically assumed to be new or closed.
- Owner-reported business challenges are analysed as reported conditions, not proven causes of performance changes.

## 11. Limitations and Future Enhancements

Potential future enhancements include:

- Adding richer downloadable analytical summaries and report exports.
- Adding user authentication and access management.
- Supporting additional assessment periods.
- Deploying the dashboard to a hosted environment.

## 12. Conclusion

The Enterprise Performance and Sustainability Analytics System demonstrates how object-oriented Python programming can be applied to household enterprise monitoring and analytical decision support.

By integrating enterprise data models, financial assessment strategies, monitoring analytics, automated validation, and interactive visualisations, the system provides a structured foundation for examining enterprise characteristics and performance across assessment periods.

---

**Project:** Enterprise Performance and Sustainability Analytics System  
**Programming Language:** Python  
**Dashboard Framework:** Streamlit  
**Testing Framework:** Pytest