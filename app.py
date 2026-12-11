
import pandas as pd
import streamlit as st

from src.data_management.synthetic_data_generator import SyntheticDataGenerator
from src.analytics.dashboard_data_service import DashboardDataService
from src.visualization.visualization_manager import VisualizationManager
from src.data_management.excel_data_service import ExcelDataService


# 1. PAGE CONFIGURATION

st.set_page_config(
    page_title="Enterprise Performance and Sustainability Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)



# 2. CUSTOM DASHBOARD STYLING

st.markdown(
    """
    <style>

    /* GLOBAL TYPOGRAPHY */
    html, body, [class*="st-"], [data-testid="stAppViewContainer"],
    [data-testid="stMain"], [data-testid="stSidebar"] {
        font-family: "Trebuchet MS", Arial, sans-serif !important;
    }

    /* MAIN BACKGROUND */
    [data-testid="stAppViewContainer"] {
        background-color: #F5F8F7 !important;
    }

    /* FORCE MAIN CONTENT TEXT TO DARK COLOURS */
    [data-testid="stMain"] {
        color: #253B3A !important;
    }

    [data-testid="stMain"] h1,
    [data-testid="stMain"] h2,
    [data-testid="stMain"] h3,
    [data-testid="stMain"] h4 {
        color: #075B58 !important;
        opacity: 1 !important;
    }

    [data-testid="stMain"] p,
    [data-testid="stMain"] li,
    [data-testid="stMain"] label,
    [data-testid="stMain"] [data-testid="stMarkdownContainer"],
    [data-testid="stMain"] [data-testid="stMarkdownContainer"] p,
    [data-testid="stMain"] [data-testid="stMarkdownContainer"] strong {
        color: #253B3A !important;
        opacity: 1 !important;
    }

    /* MAIN PAGE TITLE */
    [data-testid="stMain"] h1 {
        color: #075B58 !important;
        font-weight: 750 !important;
    }

    /* SECONDARY TEXT */
    [data-testid="stMain"] [data-testid="stCaptionContainer"],
    [data-testid="stMain"] [data-testid="stCaptionContainer"] p {
        color: #526663 !important;
        opacity: 1 !important;
    }

    /* SIDEBAR */
    [data-testid="stSidebar"] {
        background-color: #075B58 !important;
    }

    [data-testid="stSidebar"] * {
        color: #FFFFFF !important;
    }

    /* KPI CARDS */
    [data-testid="stMetric"] {
        background-color: #FFFFFF !important;
        border: 1px solid #DCE7E4 !important;
        padding: 18px !important;
        border-radius: 10px !important;
    }

    [data-testid="stMetricLabel"],
    [data-testid="stMetricLabel"] p,
    [data-testid="stMetricLabel"] div {
        color: #075B58 !important;
        opacity: 1 !important;
    }

    [data-testid="stMetricValue"],
    [data-testid="stMetricValue"] div {
        color: #164E63 !important;
        opacity: 1 !important;
    }

    /* DATA TABLES */
    [data-testid="stDataFrame"] {
        background-color: #FFFFFF !important;
        border: 1px solid #DCE7E4 !important;
        border-radius: 8px !important;
    }

    /* DIVIDERS */
    hr {
        border-color: #DCE7E4 !important;
    }

    /* RADIO BUTTON LABELS */
    [data-testid="stMain"] [role="radiogroup"] label {
        color: #253B3A !important;
    }

    </style>
    """,
    unsafe_allow_html=True
)



# PROFESSIONAL REPORT TABLES

def display_table(data, numeric_precision=2):
    """Display a conventional report table with readable white headers."""

    if data is None or data.empty:
        st.info("No records available.")
        return

    # Prepare presentation-only column labels.
    table_data = data.copy()
    table_data.columns = [
        str(column).replace("_", " ").strip().title()
        for column in table_data.columns
    ]

    styled_table = (
        table_data.style
        .hide(axis="index")
        .format(
            precision=numeric_precision,
            thousands=",",
            na_rep="—"
        )
        .set_table_styles([
            {
                "selector": "table",
                "props": [
                    ("width", "100%"),
                    ("border-collapse", "collapse"),
                    ("font-family", "Trebuchet MS, Arial, sans-serif"),
                    ("font-size", "13px"),
                    ("border", "1px solid #DCE7E4")
                ]
            },
            {
                "selector": "thead th",
                "props": [
                    ("background-color", "#075B58 !important"),
                    ("color", "#FFFFFF !important"),
                    ("-webkit-text-fill-color", "#FFFFFF !important"),
                    ("font-weight", "bold"),
                    ("text-align", "left"),
                    ("padding", "11px 14px"),
                    ("border-bottom", "2px solid #064A47")
                ]
            },
            {
                "selector": "thead th.col_heading",
                "props": [
                    ("background-color", "#075B58 !important"),
                    ("color", "#FFFFFF !important"),
                    ("-webkit-text-fill-color", "#FFFFFF !important")
                ]
            },
            {
                "selector": "tbody td",
                "props": [
                    ("color", "#253B3A !important"),
                    ("-webkit-text-fill-color", "#253B3A !important"),
                    ("padding", "10px 14px"),
                    ("border-bottom", "1px solid #E5ECE9")
                ]
            },
            {
                "selector": "tbody tr:nth-child(even)",
                "props": [("background-color", "#F1F6F4")]
            },
            {
                "selector": "tbody tr:nth-child(odd)",
                "props": [("background-color", "#FFFFFF")]
            },
            {
                "selector": "tbody tr:hover",
                "props": [("background-color", "#E2F1ED")]
            }
        ])
    )

    # Render the Styler HTML directly so its header CSS is retained.
    st.markdown(
        styled_table.to_html(),
        unsafe_allow_html=True
    )



# 3. APPLICATION TITLE

st.title(
    "Enterprise Performance and Sustainability Analytics System"
)

st.markdown(
    """
    <p class="dashboard-subtitle">
        A decision-support system for monitoring household enterprises
        in last-mile communities in Uganda.
    </p>
    """,
    unsafe_allow_html=True
)

st.divider()


# 4. GENERATE SYNTHETIC DATA

@st.cache_resource
def load_synthetic_data():

    generator = SyntheticDataGenerator(seed=42)

    generated_data = generator.generate_dataset(
        number_of_households=1000,
        baseline_year=2024,
        graduation_year=2026
    )

    return (
        generated_data["households"],
        generated_data["challenge_reports"]
    )


# 5. PREPARE DASHBOARD DATA

def prepare_dashboard_data(households, challenge_reports):

    service = DashboardDataService()

    return service.prepare_dashboard_data(
        households,
        challenge_reports
    )


# 6. SELECT DATA SOURCE, IMPORT AND EXPORT

st.sidebar.subheader("Data Source")
data_source = st.sidebar.radio(
    "Choose data source",
    ["Synthetic dataset", "Upload Excel/CSV"]
)

try:
    if data_source == "Synthetic dataset":
        with st.spinner("Generating household enterprise data..."):
            households, challenge_reports = load_synthetic_data()
        st.sidebar.success("Using reproducible synthetic data")
        workbook = ExcelDataService.to_excel_bytes(households, challenge_reports)
        st.sidebar.download_button(
            "Download synthetic Excel workbook",
            data=workbook,
            file_name="synthetic_enterprise_monitoring_data.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True,
        )
    else:
        uploaded_file = st.sidebar.file_uploader(
            "Upload an enterprise assessment file",
            type=["xlsx", "xls", "csv"],
            help=("Use a flat assessment table with household_id, business_id, "
                  "business_type, start_year, assessment_period, assessment_year, "
                  "operating_months, fixed_asset_value, inventory_purchases, "
                  "operating_expenses and sales columns.")
        )
        if uploaded_file is None:
            st.info("Upload a compatible Excel or CSV assessment file using the sidebar to continue.")
            st.stop()
        with st.spinner("Reading and validating uploaded data..."):
            if uploaded_file.name.lower().endswith(".csv"):
                uploaded_frame = pd.read_csv(uploaded_file)
            else:
                workbook_file = pd.ExcelFile(uploaded_file)
                assessment_sheet = ("Business_Assessments"
                                    if "Business_Assessments" in workbook_file.sheet_names
                                    else workbook_file.sheet_names[0])
                uploaded_frame = pd.read_excel(workbook_file, sheet_name=assessment_sheet)
                household_frame = (pd.read_excel(workbook_file, sheet_name="Households")
                                   if "Households" in workbook_file.sheet_names else None)
                if "Business_Challenges" in workbook_file.sheet_names:
                    challenge_frame = pd.read_excel(workbook_file, sheet_name="Business_Challenges")
                    if not challenge_frame.empty:
                        challenge_frame.columns = (challenge_frame.columns.astype(str).str.strip().str.lower()
                                                   .str.replace(" ", "_", regex=False))
                        uploaded_frame = uploaded_frame.merge(
                            challenge_frame[["business_id", "assessment_period", "challenge_codes", "other_description"]],
                            on=["business_id", "assessment_period"], how="left"
                        )
            households, challenge_reports, upload_validation = ExcelDataService.from_dataframe(
                uploaded_frame,
                household_data=household_frame if uploaded_file.name.lower().endswith((".xlsx", ".xls")) else None
            )
        st.sidebar.success(f"Loaded {len(households):,} households")
        if upload_validation["warnings"]:
            st.warning(f"Uploaded data contains {len(upload_validation['warnings'])} data-quality warning(s). Review the records before interpretation.")
        st.sidebar.download_button(
            "Download uploaded data as Excel",
            data=ExcelDataService.to_excel_bytes(households, challenge_reports),
            file_name="enterprise_assessment_data.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True,
        )

    with st.spinner("Preparing dashboard analytics..."):
        dashboard_data = prepare_dashboard_data(households, challenge_reports)

except Exception as error:
    st.error(f"Unable to load or process the selected data: {error}")
    st.stop()


# 7. SIDEBAR NAVIGATION

st.sidebar.title("Business Analytics")

st.sidebar.caption(
    "Enterprise Monitoring and Decision Support"
)

st.sidebar.divider()

selected_section = st.sidebar.radio(
    "Dashboard Navigation",
    [
        "Overview",
        "Financial Performance",
        "Business Longevity",
        "Sector Analysis",
        "Business Transitions",
        "Business Challenges"
    ]
)

st.sidebar.divider()

st.sidebar.markdown(
    """
    **Current Data Source**

    Reproducible synthetic household enterprise data.

    - Households: 1,000
    - Baseline: 2024
    - Graduation: 2026
    - Currency: UGX
    """
)

st.sidebar.divider()

st.sidebar.caption(
    "Enterprise Performance and Sustainability Analytics System"
)


# 8. OVERVIEW

if selected_section == "Overview":

    st.header("System Overview")

    baseline = dashboard_data["baseline_monitoring"]
    graduation = dashboard_data["graduation_monitoring"]

    # KPI CARDS

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Households",
        f"{graduation['total_households']:,}"
    )

    col2.metric(
        "Participating Households",
        f"{graduation['participating_households']:,}"
    )

    col3.metric(
        "Household Participation",
        f"{graduation['household_participation_rate']:.2f}%"
    )

    col4.metric(
        "Total Enterprises",
        f"{graduation['total_enterprises']:,}"
    )

    st.divider()

    # HOUSEHOLD PARTICIPATION

    st.subheader("Household Participation")

    participation_data = pd.DataFrame({

        "assessment_period": [
            "Baseline",
            "Graduation"
        ],

        "participating_households": [
            baseline["participating_households"],
            graduation["participating_households"]
        ],

        "participation_rate": [
            baseline["household_participation_rate"],
            graduation["household_participation_rate"]
        ]

    })

    st.plotly_chart(
        VisualizationManager.overview_participation_chart(
            participation_data
        ),
        use_container_width=True
    )

    st.caption(
        "Household participation rate = households with at least "
        "one assessed business divided by the total household population."
    )

    st.divider()

    # PARTICIPATION SUMMARY

    st.subheader("Participation Summary")

    participation_summary = participation_data.rename(
        columns={
            "assessment_period": "Assessment Period",
            "participating_households": "Participating Households",
            "participation_rate": "Participation Rate (%)"
        }
    )

    display_table(participation_summary)


# 9. FINANCIAL PERFORMANCE

elif selected_section == "Financial Performance":

    st.header("Financial and Operational Performance")

    enterprise_data = dashboard_data["enterprise_data"]

    financial_data = dashboard_data["financial_data"]

    if enterprise_data.empty:

        st.warning("No financial performance data is available.")

    else:

        # FINANCIAL PERFORMANCE CHART

        st.subheader("Financial Performance by Assessment Period")

        st.plotly_chart(
            VisualizationManager.financial_performance_chart(
                enterprise_data
            ),
            use_container_width=True
        )

        st.caption(
            "Bars show mean monthly sales and mean estimated operating "
            "surplus. Dashed reference lines indicate the average "
            "of the displayed period-level means."
        )

        st.divider()

        # FINANCIAL SUMMARY

        st.subheader("Financial Summary")

        display_table(financial_data.round(2))

        st.divider()

        # ADDITIONAL FINANCIAL INDICATORS

        st.subheader("Financial Indicators")

        valid_records = enterprise_data.dropna(
            subset=[
                "monthly_sales",
                "estimated_monthly_operating_surplus"
            ]
        )

        if not valid_records.empty:

            mean_sales = valid_records["monthly_sales"].mean()

            mean_surplus = valid_records[
                "estimated_monthly_operating_surplus"
            ].mean()

            mean_margin = (
                valid_records.loc[
                    valid_records["monthly_sales"] > 0,
                    "estimated_monthly_operating_surplus"
                ]
                / valid_records.loc[
                    valid_records["monthly_sales"] > 0,
                    "monthly_sales"
                ]
                * 100
            ).mean()

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Overall Mean Monthly Sales",
                f"UGX {mean_sales:,.0f}"
            )

            col2.metric(
                "Overall Mean Operating Surplus",
                f"UGX {mean_surplus:,.0f}"
            )

            col3.metric(
                "Overall Mean Profit Margin",
                f"{mean_margin:.2f}%"
                if pd.notna(mean_margin) else "N/A"
            )

        st.caption(
            "Estimated monthly operating surplus = monthly sales "
            "minus inventory purchases and other operating expenses. "
            "It is an estimate, not verified accounting profit. "
            "Financial averages use available valid enterprise records."
        )


# 10. BUSINESS LONGEVITY

elif selected_section == "Business Longevity":

    st.header("Business Longevity Analysis")

    longevity_data = dashboard_data["longevity_data"]

    if longevity_data.empty:

        st.warning("No business longevity data is available.")

    else:

        st.subheader(
            "Household Participation and Profit Margin by Longevity"
        )

        st.plotly_chart(
            VisualizationManager.business_longevity_chart(
                longevity_data
            ),
            use_container_width=True
        )

        st.caption(
            "Bars represent household participation by longevity category. "
            "The line represents mean estimated profit margin. "
            "A household may participate in more than one category."
        )

        st.divider()

        st.subheader("Business Longevity Summary")

        display_table(longevity_data.round(2))

    st.divider()

    st.subheader("Longevity Classification")

    longevity_explanation = pd.DataFrame({
        "Category": [
            "Startup",
            "Maturing",
            "Established"
        ],
        "Business Age": [
            "Less than 2 years",
            "2–4 years",
            "5 years or more"
        ]
    })

    display_table(longevity_explanation)

    st.caption(
        "Business age is calculated separately for each assessment "
        "using assessment year minus business start year."
    )


# 11. SECTOR ANALYSIS

elif selected_section == "Sector Analysis":

    st.header("Business Sector Analysis")

    enterprise_data = dashboard_data["enterprise_data"]

    sector_data = dashboard_data["sector_data"]

    if enterprise_data.empty:

        st.warning("No sector performance data is available.")

    else:

        st.subheader("Financial Performance by Sector")

        st.plotly_chart(
            VisualizationManager.sector_performance_chart(
                enterprise_data
            ),
            use_container_width=True
        )

        st.caption(
            "Bars compare mean monthly sales and mean estimated "
            "operating surplus across Primary, Secondary and "
            "Tertiary sectors. Dashed lines show the average "
            "of the displayed sector means."
        )

        st.divider()

        st.subheader("Sector Financial Summary")

        display_table(sector_data.round(2))

        st.divider()

        st.subheader("Sector Classification")

        sector_explanation = pd.DataFrame({
            "Sector": [
                "Primary",
                "Secondary",
                "Tertiary"
            ],
            "Description": [
                "Agriculture and extraction-related activities",
                "Processing, manufacturing and construction",
                "Trade and service-related activities"
            ]
        })

        display_table(sector_explanation)

    st.caption(
        "Households may operate businesses in more than one sector. "
        "Consequently, household sector participation percentages "
        "may sum to more than 100%."
    )


# 12. BUSINESS TRANSITIONS

elif selected_section == "Business Transitions":

    st.header("Baseline-to-Graduation Business Transitions")

    household_transitions = dashboard_data[
        "household_transitions"
    ]

    business_transitions = dashboard_data[
        "business_transitions"
    ]

    # HOUSEHOLD PARTICIPATION TRANSITIONS

    st.subheader("Household Participation Transitions")

    if not household_transitions.empty:

        household_summary = (
            household_transitions["transition"]
            .value_counts()
            .rename_axis("Transition")
            .reset_index(name="Households")
        )

        st.plotly_chart(
            VisualizationManager.household_transition_chart(
                household_summary
            ),
            use_container_width=True
        )

        display_table(household_summary)

    else:

        st.info(
            "No household participation transition records are available."
        )

    st.divider()

    # BUSINESS PERFORMANCE TRANSITIONS

    st.subheader("Business Performance Transitions")

    performance_data = dashboard_data[
        "performance_transition_data"
    ]

    if not performance_data.empty:

        st.plotly_chart(
            VisualizationManager.performance_transition_chart(
                performance_data
            ),
            use_container_width=True
        )

    else:

        st.info(
            "No comparable business performance transitions are available."
        )

    st.divider()

    # BUSINESS TRANSITION RECORDS

    st.subheader("Business Transition Records")

    if not business_transitions.empty:

        display_table(business_transitions)

    else:

        st.info(
            "No business transition records are available."
        )

    st.caption(
        "Improved, declined and unchanged categories are based on "
        "absolute changes in estimated monthly operating surplus. "
        "These comparisons do not establish causal programme effects. "
        "Businesses present in only one assessment period are not "
        "automatically classified as new or closed."
    )


# 13. BUSINESS CHALLENGES

elif selected_section == "Business Challenges":

    st.header("Owner-Reported Business Challenges")

    challenge_frequency = dashboard_data[
        "challenge_frequency"
    ]

    # CHALLENGE FREQUENCY

    st.subheader("Reported Challenges by Assessment Period")

    if not challenge_frequency.empty:

        st.plotly_chart(
            VisualizationManager.business_challenges_chart(
                challenge_frequency
            ),
            use_container_width=True
        )

        display_table(challenge_frequency)

    else:

        st.info("No business challenges have been reported.")

    st.divider()

    # CHALLENGES BY SECTOR

    st.subheader("Challenges by Business Sector")

    challenge_sector = dashboard_data["challenge_sector"]

    if not challenge_sector.empty:

        display_table(challenge_sector)

    else:

        st.info(
            "No sector-level challenge records are available."
        )

    st.divider()

    # CHALLENGES AND PERFORMANCE

    st.subheader("Challenges and Business Performance")

    challenge_performance = dashboard_data[
        "challenge_performance"
    ]

    if not challenge_performance.empty:

        display_table(challenge_performance)

    else:

        st.info(
            "No comparable challenge and performance records are available."
        )

    st.caption(
        "These results describe associations between owner-reported "
        "business challenges and performance changes. They do not "
        "establish that a reported challenge caused a performance change."
    )


# 14. FOOTER

st.divider()

st.markdown(
    """
    <div style="text-align:center; color:#657B78; padding:10px;">

    **Enterprise Performance and Sustainability Analytics System**

    <br>

    Developed using Python, Object-Oriented Programming,
    Streamlit, Pandas and Plotly.

    <br>

    Object_Oriented_Programming(OOP)_-inspired visual presentation.

    </div>
    """,
    unsafe_allow_html=True
)
# python -m streamlit run app.py and if denied access python -m streamlit run app.py