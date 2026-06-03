import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.figure_factory as ff


st.set_page_config(
    page_title="CSV Visualizer Pro",
    page_icon="📊",
    layout="wide"
)



st.markdown("""
<style>
.metric-card {
    background: #1e293b;
    padding: 20px;
    border-radius: 15px;
    text-align: center;
    color: white;
    box-shadow: 0 0 20px rgba(0,0,0,0.2);
}
.big-font {
    font-size: 28px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)


st.title("📊 CSV Visualizer Pro")
st.caption("Professional Data Analytics Dashboard")


# FILE Upload Section


uploaded_file = st.sidebar.file_uploader(
    "Upload CSV",
    type=["csv"]
)

if uploaded_file:

    df = pd.read_csv(uploaded_file)
    rows = len(df)
    cols = len(df.columns)
    missing = int(df.isnull().sum().sum())
    duplicates = int(df.duplicated().sum())

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Rows", f"{rows:,}")
    c2.metric("Columns", cols)
    c3.metric("Missing Values", missing)
    c4.metric("Duplicates", duplicates)

    st.divider()


    # SIDEBAR
  

    page = st.sidebar.radio(
        "Navigation",
        [
            "Dashboard",
            "Dataset",
            "Visualizations",
            "Statistics",
            "Data Quality"
        ]
    )


    # Dashboard
  

    if page == "Dashboard":

        st.subheader("Dataset Overview")

        numeric_cols = df.select_dtypes(
            include="number"
        ).columns

        if len(numeric_cols) > 1:

            corr = df[numeric_cols].corr()

            fig = ff.create_annotated_heatmap(
                z=corr.values,
                x=list(corr.columns),
                y=list(corr.index),
                annotation_text=corr.round(2).values,
                showscale=True
            )

            fig.update_layout(
                height=700
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )


    # Dataset


    elif page == "Dataset":

        st.subheader("Dataset Preview")

        st.dataframe(
            df,
            use_container_width=True
        )


    # Visualizations
   

    elif page == "Visualizations":

        chart = st.selectbox(
            "Select Chart",
            [
                "Pie Chart",
                "Bar Chart",
                "Histogram",
                "Scatter Plot"
            ]
        )

        if chart == "Pie Chart":

            column = st.selectbox(
                "Category Column",
                df.columns
            )

            pie_data = (
                df[column]
                .value_counts()
                .reset_index()
            )

            pie_data.columns = [
                "Category",
                "Count"
            ]

            fig = px.pie(
                pie_data,
                names="Category",
                values="Count",
                hole=0.4
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        elif chart == "Bar Chart":

            x = st.selectbox(
                "X Axis",
                df.columns
            )

            y = st.selectbox(
                "Y Axis",
                df.select_dtypes(
                    include="number"
                ).columns
            )

            fig = px.bar(
                df,
                x=x,
                y=y
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        elif chart == "Histogram":

            column = st.selectbox(
                "Numeric Column",
                df.select_dtypes(
                    include="number"
                ).columns
            )

            fig = px.histogram(
                df,
                x=column,
                nbins=30
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        elif chart == "Scatter Plot":

            numeric = df.select_dtypes(
                include="number"
            ).columns

            if len(numeric) >= 2:

                x = st.selectbox(
                    "X Axis",
                    numeric
                )

                y = st.selectbox(
                    "Y Axis",
                    numeric,
                    index=1
                )

                fig = px.scatter(
                    df,
                    x=x,
                    y=y,
                    color=y
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )


    # Statistics
   

    elif page == "Statistics":

        st.subheader(
            "Descriptive Statistics"
        )

        st.dataframe(
            df.describe(),
            use_container_width=True
        )


    elif page == "Data Quality":

        st.subheader(
            "Missing Values"
        )

        st.dataframe(
            pd.DataFrame({
                "Column": df.columns,
                "Missing":
                df.isnull().sum().values
            }),
            use_container_width=True
        )

        st.subheader(
            "Column Data Types"
        )

        st.dataframe(
            pd.DataFrame({
                "Column": df.columns,
                "Type":
                df.dtypes.astype(str)
            }),
            use_container_width=True
        )

        clean_df = df.dropna()

        csv = clean_df.to_csv(
            index=False
        )

        st.download_button(
            "📥 Download Cleaned CSV",
            csv,
            "cleaned_dataset.csv",
            "text/csv"
        )

else:

    st.info(
        "Upload a CSV file from the sidebar to begin."
    )