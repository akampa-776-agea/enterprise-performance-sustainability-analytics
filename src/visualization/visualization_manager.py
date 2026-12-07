import pandas as pd
import plotly.graph_objects as go
import plotly.express as px


class VisualizationManager:
    """
    Creates interactive, branded visualisations for the
    Enterprise Performance and Sustainability Analytics System.
    """

    COLORS = {
        "deep_teal": "#075B58",
        "teal": "#159A91",
        "light_teal": "#69C8BE",
        "dark_blue": "#164E63",
        "light_blue": "#80C7E8",
        "gold": "#E5B94F",
        "orange": "#E58A4E",
        "coral": "#D96C68",
        "green": "#70A88B",
        "grey": "#8A9696",
        "background": "#F5F8F7",
        "text": "#253B3A",
        "black": "#111111",
        "grid": "#D0D7D5"
    }

    PERIOD_COLORS = {
        "Baseline": "#075B58",
        "Graduation": "#80C7E8"
    }

    LONGEVITY_COLORS = {
        "Startup": "#80C7E8",
        "Maturing": "#159A91",
        "Established": "#075B58"
    }

    SECTOR_COLORS = {
        "Primary": "#075B58",
        "Secondary": "#159A91",
        "Tertiary": "#80C7E8"
    }

    TRANSITION_COLORS = {
        "Improved": "#159A91",
        "Declined": "#D96C68",
        "Unchanged": "#E5B94F",
        "Not comparable": "#8A9696"
    }

    @classmethod
    def _base_layout(cls, figure):
        """Apply consistent typography, readable gridlines and chart styling."""

        figure.update_layout(
            template="plotly_white",
            paper_bgcolor="#FFFFFF",
            plot_bgcolor="#FFFFFF",
            font=dict(
                family="Trebuchet MS, Arial, sans-serif",
                color=cls.COLORS["black"],
                size=13
            ),
            title_font=dict(
                family="Trebuchet MS, Arial, sans-serif",
                size=19,
                color=cls.COLORS["black"]
            ),
            legend_title_text="",
            margin=dict(l=65, r=65, t=85, b=70),
            hovermode="x unified"
        )

        figure.update_xaxes(
            showgrid=True,
            gridcolor=cls.COLORS["grid"],
            gridwidth=1,
            zeroline=True,
            zerolinecolor="#AEB9B6",
            tickfont=dict(
                family="Trebuchet MS, Arial, sans-serif",
                color=cls.COLORS["black"],
                size=12
            ),
            title_font=dict(
                family="Trebuchet MS, Arial, sans-serif",
                color=cls.COLORS["black"],
                size=13
            ),
            automargin=True
        )

        figure.update_yaxes(
            showgrid=True,
            gridcolor=cls.COLORS["grid"],
            gridwidth=1,
            zeroline=True,
            zerolinecolor="#AEB9B6",
            tickfont=dict(
                family="Trebuchet MS, Arial, sans-serif",
                color=cls.COLORS["black"],
                size=12
            ),
            title_font=dict(
                family="Trebuchet MS, Arial, sans-serif",
                color=cls.COLORS["black"],
                size=13
            ),
            automargin=True
        )

        return figure

    @classmethod
    def overview_participation_chart(cls, data):
        required = {
            "assessment_period",
            "participating_households",
            "participation_rate"
        }

        if not required.issubset(data.columns):
            raise ValueError("Participation data is missing required columns.")

        figure = go.Figure()

        for period in ["Baseline", "Graduation"]:
            period_data = data[data["assessment_period"] == period]

            if period_data.empty:
                continue

            figure.add_trace(go.Bar(
                x=period_data["assessment_period"],
                y=period_data["participation_rate"],
                name=period,
                marker_color=cls.PERIOD_COLORS[period],
                text=[
                    f"{int(count):,}<br>{rate:.1f}%"
                    for count, rate in zip(
                        period_data["participating_households"],
                        period_data["participation_rate"]
                    )
                ],
                textposition="outside",
                cliponaxis=False,
                hovertemplate=(
                    "%{x}<br>Participation: %{y:.2f}%<extra></extra>"
                )
            ))

        figure.update_layout(
            title=dict(
                text="Household Participation by Assessment Period",
                font=dict(color="#111111")
            ),
            xaxis_title="Assessment Period",
            yaxis_title="Household Participation (%)",
            yaxis=dict(range=[0, 110]),
            showlegend=False
        )

        return cls._base_layout(figure)

    @classmethod
    def financial_performance_chart(cls, data):
        required = {
            "assessment_period",
            "monthly_sales",
            "estimated_monthly_operating_surplus"
        }

        if not required.issubset(data.columns):
            raise ValueError("Financial performance data is missing required columns.")

        summary = (
            data.groupby("assessment_period", as_index=False)
            .agg(
                monthly_sales=("monthly_sales", "mean"),
                estimated_monthly_operating_surplus=(
                    "estimated_monthly_operating_surplus", "mean"
                )
            )
        )

        figure = go.Figure()

        metrics = [
            ("monthly_sales", "Mean monthly sales", cls.COLORS["deep_teal"]),
            (
                "estimated_monthly_operating_surplus",
                "Mean operating surplus",
                cls.COLORS["light_blue"]
            )
        ]

        for column, label, color in metrics:
            figure.add_trace(go.Bar(
                x=summary["assessment_period"],
                y=summary[column],
                name=label,
                marker_color=color,
                text=[
                    f"UGX {value:,.0f}" if pd.notna(value) else "N/A"
                    for value in summary[column]
                ],
                textposition="outside",
                cliponaxis=False,
                hovertemplate=(
                    "%{x}<br>" + label +
                    ": UGX %{y:,.0f}<extra></extra>"
                )
            ))

            average = summary[column].mean()

            if pd.notna(average):
                figure.add_hline(
                    y=average,
                    line_dash="dash",
                    line_color=color,
                    line_width=1.5,
                    annotation_text=f"Average: UGX {average:,.0f}",
                    annotation_font=dict(
                        family="Trebuchet MS, Arial, sans-serif",
                        color="#111111",
                        size=11
                    ),
                    annotation_position="top left"
                )

        figure.update_layout(
            title="Mean Financial Performance by Assessment Period",
            xaxis_title="Assessment Period",
            yaxis_title="UGX per month",
            barmode="group",
            showlegend=True
        )

        return cls._base_layout(figure)

    @classmethod
    def business_longevity_chart(cls, data):
        required = {
            "longevity_category",
            "household_participation_rate",
            "mean_profit_margin"
        }

        if not required.issubset(data.columns):
            raise ValueError("Longevity data is missing required columns.")

        figure = go.Figure()

        colors = [
            cls.LONGEVITY_COLORS.get(category, cls.COLORS["grey"])
            for category in data["longevity_category"]
        ]

        figure.add_trace(go.Bar(
            x=data["longevity_category"],
            y=data["household_participation_rate"],
            name="Household participation",
            marker_color=colors,
            text=[
                f"{value:.1f}%" if pd.notna(value) else "N/A"
                for value in data["household_participation_rate"]
            ],
            textposition="outside",
            cliponaxis=False
        ))

        figure.add_trace(go.Scatter(
            x=data["longevity_category"],
            y=data["mean_profit_margin"],
            name="Mean profit margin",
            mode="lines+markers+text",
            line=dict(color=cls.COLORS["gold"], width=3),
            marker=dict(size=10),
            text=[
                f"{value:.1f}%" if pd.notna(value) else ""
                for value in data["mean_profit_margin"]
            ],
            textposition="top center",
            yaxis="y2"
        ))

        figure.update_layout(
            title="Household Participation and Profit Margin by Longevity",
            xaxis_title="Business Longevity",
            yaxis=dict(
                title="Household participation (%)",
                rangemode="tozero",
                tickfont=dict(color="#111111"),
                title_font=dict(color="#111111")
            ),
            yaxis2=dict(
                title="Mean profit margin (%)",
                overlaying="y",
                side="right",
                tickfont=dict(color="#111111"),
                title_font=dict(color="#111111"),
                showgrid=False
            )
        )

        return cls._base_layout(figure)

    @classmethod
    def sector_performance_chart(cls, data):
        required = {
            "sector",
            "monthly_sales",
            "estimated_monthly_operating_surplus"
        }

        if not required.issubset(data.columns):
            raise ValueError("Sector performance data is missing required columns.")

        summary = (
            data.groupby("sector", as_index=False)
            .agg(
                monthly_sales=("monthly_sales", "mean"),
                estimated_monthly_operating_surplus=(
                    "estimated_monthly_operating_surplus", "mean"
                )
            )
        )

        figure = go.Figure()

        metrics = [
            ("monthly_sales", "Mean monthly sales", cls.COLORS["deep_teal"]),
            (
                "estimated_monthly_operating_surplus",
                "Mean operating surplus",
                cls.COLORS["light_blue"]
            )
        ]

        for column, label, color in metrics:
            figure.add_trace(go.Bar(
                x=summary["sector"],
                y=summary[column],
                name=label,
                marker_color=color,
                text=[
                    f"{value:,.0f}" if pd.notna(value) else "N/A"
                    for value in summary[column]
                ],
                textposition="outside",
                cliponaxis=False
            ))

            average = summary[column].mean()

            if pd.notna(average):
                figure.add_hline(
                    y=average,
                    line_dash="dash",
                    line_color=color,
                    annotation_text=f"Average: {average:,.0f}",
                    annotation_font=dict(
                        family="Trebuchet MS, Arial, sans-serif",
                        color="#111111",
                        size=11
                    ),
                    annotation_position="top left"
                )

        figure.update_layout(
            title="Mean Financial Performance by Business Sector",
            xaxis_title="Business Sector",
            yaxis_title="UGX per month",
            barmode="group"
        )

        return cls._base_layout(figure)

    @classmethod
    def business_challenges_chart(cls, data):
        required = {"assessment_period", "challenge", "frequency"}

        if not required.issubset(data.columns):
            raise ValueError("Challenge data is missing required columns.")

        figure = px.bar(
            data,
            x="challenge",
            y="frequency",
            color="assessment_period",
            barmode="group",
            text="frequency",
            color_discrete_map=cls.PERIOD_COLORS,
            title="Reported Business Challenges by Assessment Period",
            labels={
                "challenge": "Reported Challenge",
                "frequency": "Number of Reports",
                "assessment_period": "Assessment Period"
            }
        )

        figure.update_traces(
            textposition="outside",
            cliponaxis=False
        )

        figure.update_layout(xaxis_tickangle=-30)

        return cls._base_layout(figure)


    @classmethod
    def household_transition_chart(cls, data):
        """Display household participation transitions using the dashboard theme."""

        required = {"Transition", "Households"}
        if not required.issubset(data.columns):
            raise ValueError(
                "Household transition data is missing required columns."
            )

        transition_colors = {
            "Maintained participation": cls.COLORS["deep_teal"],
            "Entered participation": cls.COLORS["teal"],
            "Exited participation": cls.COLORS["orange"],
            "Remained non-participating": cls.COLORS["light_blue"]
        }

        colors = [
            transition_colors.get(category, cls.COLORS["grey"])
            for category in data["Transition"]
        ]

        figure = go.Figure(
            go.Bar(
                x=data["Transition"],
                y=data["Households"],
                marker_color=colors,
                text=data["Households"].map(
                    lambda value: f"{int(value):,}"
                ),
                textposition="outside",
                cliponaxis=False,
                hovertemplate=(
                    "%{x}<br>Households: %{y:,}<extra></extra>"
                )
            )
        )

        figure.update_layout(
            title="Household Participation Transitions",
            xaxis_title="Transition Category",
            yaxis_title="Number of Households",
            showlegend=False
        )

        return cls._base_layout(figure)

    @classmethod
    def performance_transition_chart(cls, data):
        required = {"performance_direction", "frequency"}

        if not required.issubset(data.columns):
            raise ValueError("Performance transition data is missing required columns.")

        colors = [
            cls.TRANSITION_COLORS.get(category, cls.COLORS["grey"])
            for category in data["performance_direction"]
        ]

        figure = go.Figure(go.Bar(
            x=data["performance_direction"],
            y=data["frequency"],
            marker_color=colors,
            text=data["frequency"],
            textposition="outside",
            cliponaxis=False,
            hovertemplate="%{x}<br>Businesses: %{y}<extra></extra>"
        ))

        figure.update_layout(
            title="Business Performance Transitions",
            xaxis_title="Performance Direction",
            yaxis_title="Number of Businesses",
            showlegend=False
        )

        return cls._base_layout(figure)
