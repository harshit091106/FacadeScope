import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="FacadeScope Dashboard",
    page_icon="🏛️",
    layout="wide"
)

@st.cache_data
def load_data():
    data = pd.read_csv("facadescope_dashboard_data.csv")
    data.columns = (
        data.columns
        .str.strip()
        .str.strip('"')
        .str.strip("'")
    )

    return data

df = load_data()

st.title("🏛️ FacadeScope")
st.subheader(
    "A Data-Driven Exploratory Analysis of Architectural "
    "Facades and Building Characteristics"
)

st.write(
    "Explore building facade characteristics, dimensions, "
    "window patterns, and image properties."
)

st.divider()


# Keep the country selector visible while users switch between dashboard tabs.
st.subheader("Explore by Country")
country_options = sorted(
    df["country"].dropna().unique().tolist()
)

selected_countries = st.multiselect(
    "Select one or more countries",
    options=country_options,
    default=country_options,
    key="country_filter"
)

if selected_countries:
    filtered_df = df[df["country"].isin(selected_countries)].copy()
else:
    filtered_df = df.iloc[0:0].copy()

st.caption(
    f"{len(filtered_df):,} records from "
    f"{len(selected_countries)} selected countries."
)

# The dashboard is organized into focused tabs to reduce scrolling.
tab_overview, tab_country, tab_facade, tab_details = st.tabs([
    "📊 Overview",
    "🌍 Country Exploration",
    "🏛️ Facade Analysis",
    "📋 Building Details"
])

with tab_overview:
    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Records",
        f"{len(df):,}"
    )

    col2.metric(
        "Unique Buildings",
        f"{df['building'].nunique():,}"
    )

    col3.metric(
        "Unique Panorama IDs",
        f"{df['panoID'].nunique():,}"
    )

    col4.metric(
        "Average Floors",
        f"{df['floors'].mean():.2f}"
    )

    st.subheader("Dataset Preview")
    st.dataframe(df.head(10), use_container_width=True)

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Building Distribution by Country")

        country_counts = (
            df.groupby("country")["building"]
            .nunique()
            .sort_values(ascending=False)
            .head(10)
        )

        st.bar_chart(country_counts)

    with col2:
        st.subheader("Distribution of Building Floors")

        floor_counts = (
            df["floors"]
            .value_counts()
            .sort_index()
        )

        st.bar_chart(floor_counts)

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Average Facade Feature Values")

        feature_columns = ["window", "balcony", "shop", "sign"]

        feature_means = (
            df[feature_columns]
            .mean()
            .sort_values(ascending=False)
            .rename_axis("Feature")
            .reset_index(name="Average Value")
        )

        fig = px.bar(
            feature_means,
            x="Feature",
            y="Average Value",
            color="Feature",
            title="Average Facade Feature Values",
            hover_data={"Average Value": ":.3f"}
        )

        fig.update_layout(
            yaxis_title="Average Value",
            xaxis_title="Facade Feature",
            showlegend=False
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.subheader("Building Height vs Facade Width")

        fig = px.scatter(
            df,
            x="width",
            y="height",
            color="image_orientation",
            hover_data=["country", "city", "building"],
            title="Relationship Between Facade Width and Height",
            opacity=0.9
        )

        fig.update_layout(
            xaxis_title="Facade Width",
            yaxis_title="Building Height"
        )

        st.plotly_chart(fig, use_container_width=True)

with tab_country:
    st.subheader("Country-Level Exploration")
    st.caption("These charts reflect the countries selected in the filter above.")
    if not filtered_df.empty:
        country_summary = (
            filtered_df.groupby("country")
            .size()
            .reset_index(name="Records")
            .sort_values("Records", ascending=False)
        )

        fig_country = px.bar(
            country_summary,
            x="country",
            y="Records",
            color="country",
            title="Facade Records by Country",
            hover_data={"Records": ":,"}
        )

        fig_country.update_layout(
            xaxis_title="Country",
            yaxis_title="Number of Records",
            showlegend=False
        )

        st.plotly_chart(
            fig_country,
            use_container_width=True
        )
    else:
        st.info("Select at least one country to display the chart.")

    col1, col2 = st.columns(2)


    with col1:
        st.subheader("Building Characteristics Correlation Heatmap")

        numeric_columns = [
            "height",
            "width",
            "floors",
            "num_windows",
            "windows_per_floor"
        ]

        if not filtered_df.empty:
            correlation_matrix = filtered_df[numeric_columns].corr()

            fig_heatmap = px.imshow(
                correlation_matrix,
                text_auto=".2f",
                color_continuous_scale="RdBu_r",
                zmin=-1,
                zmax=1,
                aspect="auto",
                title="Correlation Between Building Characteristics"
            )

            fig_heatmap.update_layout(
                height=450
            )

            st.plotly_chart(
                fig_heatmap,
                use_container_width=True
            )

    with col2:
        st.subheader("Average Height by Number of Floors")

        if not filtered_df.empty:
            height_by_floors = (
                filtered_df.groupby("floors")["height"]
                .mean()
                .reset_index()
                .sort_values("floors")
            )

            fig_line = px.line(
                height_by_floors,
                x="floors",
                y="height",
                markers=True,
                title="Average Building Height Across Floor Counts"
            )

            fig_line.update_traces(
                mode="lines+markers",
                marker=dict(
                    size=12,
                    symbol="circle"
                ),
                line=dict(width=3)
            )

            fig_line.update_layout(
                height=450,
                xaxis_title="Number of Floors",
                yaxis_title="Average Height"
            )

            st.plotly_chart(
                fig_line,
                use_container_width=True
            )

with tab_facade:
    st.subheader("Advanced Facade & Building Analysis")
    st.caption("Explore facade composition and building characteristics for the selected countries.")

    # 1. Building height vs. number of floors
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### 1. Building Height vs. Number of Floors")
        scatter_data = filtered_df[["floors", "height", "country", "city", "building"]].copy()
        scatter_data["floors"] = pd.to_numeric(scatter_data["floors"], errors="coerce")
        scatter_data["height"] = pd.to_numeric(scatter_data["height"], errors="coerce")
        scatter_data = scatter_data.dropna(subset=["floors", "height"])

        if not scatter_data.empty:
            fig_height_floors = px.scatter(
                scatter_data,
                x="floors",
                y="height",
                color="country",
                hover_data=["city", "building"],
                opacity=0.7,
                title="Building Height Against Floor Count"
            )
            fig_height_floors.update_layout(
                xaxis_title="Number of Floors",
                yaxis_title="Building Height",
                legend_title="Country"
            )
            st.plotly_chart(fig_height_floors, use_container_width=True)
        else:
            st.info("No valid height and floor values are available for the selected countries.")

    # 2. Building height distribution by country
    with col2:
        st.markdown("#### 2. Building Height Distribution by Country")
        box_data = filtered_df[["country", "height"]].copy()
        box_data["height"] = pd.to_numeric(box_data["height"], errors="coerce")
        box_data = box_data.dropna(subset=["country", "height"])

        if not box_data.empty:
            top_countries = box_data["country"].value_counts().head(15).index
            box_data = box_data[box_data["country"].isin(top_countries)]
            fig_height_country = px.box(
                box_data,
                x="country",
                y="height",
                color="country",
                points="outliers",
                title="Height Variation Across Countries"
            )
            fig_height_country.update_layout(
                xaxis_title="Country",
                yaxis_title="Building Height",
                showlegend=False
            )
            fig_height_country.update_xaxes(tickangle=-35)
            st.plotly_chart(fig_height_country, use_container_width=True)
            if filtered_df["country"].nunique() > 15:
                st.caption("Showing the 15 selected countries with the most records.")
        else:
            st.info("No valid building height values are available for the selected countries.")

    # 3. Facade feature composition
    feature_columns = [
        column for column in ["window", "balcony", "shop", "sign"]
        if column in filtered_df.columns
    ]

    if feature_columns and not filtered_df.empty:
        feature_totals = filtered_df[feature_columns].apply(
            pd.to_numeric, errors="coerce"
        ).sum().reset_index()
        feature_totals.columns = ["Facade Feature", "Aggregate Value"]
        feature_totals = feature_totals[feature_totals["Aggregate Value"] > 0]

        if not feature_totals.empty:
            treemap_col, bar_col = st.columns(2)

            with treemap_col:
                st.markdown("#### 3. Facade Feature Composition")

                fig_features = px.treemap(
                    feature_totals,
                    path=["Facade Feature"],
                    values="Aggregate Value",
                    color="Aggregate Value",
                    color_continuous_scale="Blues",
                    title="Relative Composition of Facade Features"
                )
                fig_features.update_traces(
                    hovertemplate=(
                        "<b>%{label}</b><br>"
                        "Aggregate Value: %{value:.2f}"
                        "<extra></extra>"
                    )
                )
                st.plotly_chart(fig_features, use_container_width=True)

            with bar_col:
                st.markdown("#### 4. Facade Feature Value Comparison")

                feature_comparison = feature_totals.sort_values(
                    "Aggregate Value", ascending=True
                )
                fig_feature_bar = px.bar(
                    feature_comparison,
                    x="Aggregate Value",
                    y="Facade Feature",
                    orientation="h",
                    title="Facade Feature Value Comparison",
                    labels={
                        "Aggregate Value": "Aggregate Value",
                        "Facade Feature": "Facade Feature"
                    },
                    color="Aggregate Value",
                    color_continuous_scale="Blues"
                )
                fig_feature_bar.update_layout(
                    yaxis_title="",
                    xaxis_title="Aggregate Value",
                    coloraxis_showscale=False
                )
                fig_feature_bar.update_traces(
                    hovertemplate=(
                        "<b>%{y}</b><br>"
                        "Aggregate Value: %{x:.2f}"
                        "<extra></extra>"
                    )
                )
                st.plotly_chart(fig_feature_bar, use_container_width=True)

            st.caption(
                "Both charts use the sum of each feature column across the selected records. "
                "These are aggregate feature values, not necessarily counts of buildings."
            )
        else:
            st.info("The selected facade feature columns contain no positive numeric values.")
    else:
        st.info("Facade feature columns are unavailable for the selected data.")

    st.divider()

with tab_details:
    st.subheader("Building Details Explorer")

    if not filtered_df.empty:

        st.caption(
            f"Showing all {len(filtered_df):,} records "
            f"from the selected countries."
        )

        building_details = filtered_df[
            [
                "country",
                "city",
                "building",
                "height",
                "width",
                "floors",
                "num_windows",
                "image_orientation"
            ]
        ]

        st.dataframe(
            building_details,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("Select at least one country to display building details.")
