# System Architecture

## 1. Overview

The Enterprise Performance and Sustainability Analytics System is a modular Python application designed to organise, validate and analyse household enterprise assessment data. It supports reproducible synthetic data generation, Excel and CSV data import, enterprise performance analysis, and interactive dashboard reporting.

The application separates data management, business models, validation, assessment logic, analytics and visualisation into dedicated modules. This structure promotes separation of responsibilities, maintainability, reusability and independent testing.

## 2. Project Structure

The main application components are organised as follows:

```text
enterprise_analytics_sytsem/
│
├── app.py
├── README.md
├── requirements.txt
├── pytest.ini
│
├── data/
│   ├── synthetic/
│   ├── uploads/
│   └── processed/
│
├── docs/
│   ├── architecture.md
│   ├── data_dictionary.md
│   └── methodology.md
│
├── src/
│   ├── analytics/
│   │   ├── business_challenge_analytics.py
│   │   ├── business_classification.py
│   │   ├── business_longevity.py
│   │   ├── business_transition.py
│   │   ├── dashboard_data_service.py
│   │   ├── monitoring_analytics.py
│   │   └── performance_analytics.py
│   │
│   ├── assessments/
│   │   ├── assessment_strategy.py
│   │   ├── profitability_assessment.py
│   │   ├── operating_consistency_assessment.py
│   │   └── asset_utilization_assessment.py
│   │
│   ├── config/
│   ├── data_management/
│   │   ├── data_loader.py
│   │   ├── synthetic_data_generator.py
│   │   └── excel_data_service.py
│   │
│   ├── models/
│   │   ├── household.py
│   │   ├── business.py
│   │   ├── business_assessment.py
│   │   └── business_challenge.py
│   │
│   ├── validation/
│   │   └── data_validator.py
│   │
│   └── visualization/
│       └── visualization_manager.py
│
└── tests/
```

## 3. Main Architectural Components

### 3.1 Application Interface

The `app.py` module provides the Streamlit application interface. It manages data-source selection, synthetic data generation, file uploads, dashboard navigation and export functionality.

### 3.2 Data Management

The data management package handles the preparation and exchange of enterprise records.

- `SyntheticDataGenerator` creates reproducible household, enterprise and business challenge records.
- `DataLoader` loads supported CSV and Excel files and standardises column names.
- `ExcelDataService` converts application records into dataframes, exports Excel workbooks and reconstructs application objects from uploaded data.

### 3.3 Data Models

The models package represents the main entities in the application.

- `Household` manages household identity and associated businesses.
- `Business` represents an enterprise and manages its assessment records.
- `BusinessAssessment` stores enterprise information for a particular assessment period.
- `BusinessChallengeReport` stores reported business challenges.

These classes provide the data structures used by the analytics and assessment components.

### 3.4 Validation

The `DataValidator` class checks assessment datasets against required fields and validation rules. It identifies data-quality issues such as missing information, invalid financial values, duplicate business-period records and selected inconsistencies.

### 3.5 Assessment and Analytics

The assessments package implements specialised enterprise assessment strategies. `AssessmentStrategy` defines the common assessment interface, while `ProfitabilityAssessment`, `OperatingConsistencyAssessment` and `AssetUtilizationAssessment` implement specific assessment operations.

The analytics package provides additional processing through:

- `PerformanceAnalyticsEngine` for managing and executing assessment strategies.
- `MonitoringAnalyticsEngine` for generating enterprise monitoring summaries.
- `BusinessTransitionAnalyzer` for examining changes between assessment periods.
- `BusinessLongevityAnalyzer` for analysing enterprise age and longevity categories.
- `BusinessChallengeAnalytics` for examining reported business challenges.
- `BusinessClassification` for classifying enterprise types.
- `DashboardDataService` for preparing analytical outputs for dashboard presentation.

### 3.6 Visualisation

The `VisualizationManager` provides Plotly chart-generation methods for household participation, financial performance, business longevity, sector performance, reported challenges and enterprise transitions.

The Streamlit interface presents these outputs through the dashboard's analytical sections.

## 4. Data Flow

The application follows this general processing sequence:

1. **Data input:** Users select synthetic data generation or upload Excel/CSV assessment records.
2. **Data preparation:** Data management components load, standardise or generate the records.
3. **Object construction:** Household, business, assessment and challenge-report objects are created or reconstructed.
4. **Validation:** Assessment records are checked for data-quality issues.
5. **Analysis:** Assessment strategies and analytics components calculate performance and monitoring indicators.
6. **Dashboard preparation:** `DashboardDataService` organises analytical outputs for presentation.
7. **Visualisation:** Streamlit displays summaries, tables and Plotly charts.
8. **Export:** Users can export supported records into Excel workbooks.

## 5. Object-Oriented Design

The architecture applies the main object-oriented programming principles:

- **Encapsulation:** Household, business, assessment and challenge information is managed within dedicated classes and their methods.
- **Abstraction:** `AssessmentStrategy` defines a common abstract assessment interface.
- **Inheritance:** The three specialised assessment classes inherit from `AssessmentStrategy`.
- **Polymorphism:** The `PerformanceAnalyticsEngine` manages assessment strategies through a common interface, allowing different assessment implementations to be executed within the same processing workflow.

## 6. Design Considerations

The system uses modular organisation to separate data handling from analytical operations and dashboard presentation. This supports independent testing and makes it possible to extend the application with additional assessment strategies, validation rules or visualisation functions.

The application is intended as a monitoring and decision-support tool. Its synthetic demonstration results are not actual programme outcomes, causal impact estimates or predictions of real-world enterprise survival.
