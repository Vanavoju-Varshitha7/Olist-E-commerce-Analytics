
import streamlit as st
import pandas as pd
import plotly.express as px

# ==========================================
# PAGE SETTINGS
# ==========================================

st.set_page_config(
    page_title="Olist E-Commerce Analytics",
    page_icon="🌿",
    layout="wide"
)

# ==========================================
# GREEN THEME
# ==========================================

st.markdown("""
<style>
.stApp {
    background-color: #F1F8EC;
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 2rem;
}

h1, h2, h3 {
    color: #064E32 !important;
    font-weight: 700 !important;
}

p, label, .stMarkdown {
    color: #145A36;
}

[data-testid="stMetric"] {
    background-color: #FFFFFF;
    border: 1px solid #A8D5A2;
    border-left: 5px solid #238443;
    border-radius: 12px;
    padding: 18px;
}

[data-testid="stMetricLabel"] {
    color: #145A36 !important;
}

[data-testid="stMetricValue"] {
    color: #064E32 !important;
    font-weight: bold;
}

div[data-baseweb="select"] {
    background-color: white;
}

hr {
    border-color: #A8D5A2;
}
</style>
""", unsafe_allow_html=True)

GREEN = "#238443"
DARK_GREEN = "#064E32"
MEDIUM_GREEN = "#52A866"
LIGHT_GREEN = "#A8D5A2"
PALE_GREEN = "#E4F2DF"

# ==========================================
# LOAD DATA
# ==========================================

DATA_PATH = "data/cleaned"

@st.cache_data
def load_data():

    orders = pd.read_csv(f"{DATA_PATH}/orders.csv")
    customers = pd.read_csv(f"{DATA_PATH}/customers.csv")
    items = pd.read_csv(f"{DATA_PATH}/order_items.csv")
    payments = pd.read_csv(f"{DATA_PATH}/order_payments.csv")
    products = pd.read_csv(f"{DATA_PATH}/products.csv")
    sellers = pd.read_csv(f"{DATA_PATH}/sellers.csv")
    categories = pd.read_csv(
        f"{DATA_PATH}/product_category_name_translation.csv"
    )

    orders["order_purchase_timestamp"] = pd.to_datetime(
        orders["order_purchase_timestamp"],
        errors="coerce"
    )

    items["price"] = pd.to_numeric(
        items["price"], errors="coerce"
    )

    payments["payment_value"] = pd.to_numeric(
        payments["payment_value"], errors="coerce"
    )

    category_data = products.merge(
        categories,
        on="product_category_name",
        how="left"
    )

    category_data["category_display"] = (
        category_data["product_category_name_english"]
        .fillna(category_data["product_category_name"])
        .fillna("Unknown")
    )

    return (
        orders, customers, items, payments,
        products, sellers, category_data
    )


try:
    (
        orders, customers, items, payments,
        products, sellers, category_data
    ) = load_data()

except Exception as error:
    st.error(f"Data loading error: {error}")
    st.stop()

# ==========================================
# TITLE
# ==========================================

st.title("🌿 Olist E-Commerce Dashboard")

st.markdown(
    "**Brazilian E-Commerce Analytics**  |  "
    "Insights today. Growth tomorrow."
)

st.divider()

# ==========================================
# PREPARE FILTER DATA
# ==========================================

state_list = sorted(
    customers["customer_state"].dropna().unique().tolist()
)

status_list = sorted(
    orders["order_status"].dropna().unique().tolist()
)

category_list = sorted(
    category_data["category_display"].dropna().unique().tolist()
)

month_values = (
    orders["order_purchase_timestamp"]
    .dropna()
    .dt.strftime("%Y-%m")
    .sort_values()
    .unique()
    .tolist()
)

# ==========================================
# FOUR INTERACTIVE SLICERS
# ==========================================

st.subheader("Dashboard Filters")

f1, f2, f3, f4 = st.columns(4)

with f1:
    selected_state = st.selectbox(
        "Customer State",
        ["All States"] + state_list
    )

with f2:
    selected_category = st.selectbox(
        "Product Category",
        ["All Categories"] + category_list
    )

with f3:
    selected_status = st.selectbox(
        "Order Status",
        ["All Statuses"] + status_list
    )

with f4:
    selected_month = st.selectbox(
        "Purchase Month",
        ["All Months"] + month_values
    )

# ==========================================
# APPLY FILTERS
# ==========================================

filtered_orders = orders.copy()

if selected_status != "All Statuses":
    filtered_orders = filtered_orders[
        filtered_orders["order_status"] == selected_status
    ]

if selected_month != "All Months":
    filtered_orders = filtered_orders[
        filtered_orders["order_purchase_timestamp"]
        .dt.strftime("%Y-%m") == selected_month
    ]

if selected_state != "All States":
    state_customer_ids = customers.loc[
        customers["customer_state"] == selected_state,
        "customer_id"
    ]

    filtered_orders = filtered_orders[
        filtered_orders["customer_id"].isin(state_customer_ids)
    ]

filtered_items = items[
    items["order_id"].isin(filtered_orders["order_id"])
].copy()

# Add category information to order items
filtered_items = filtered_items.merge(
    category_data[["product_id", "category_display"]],
    on="product_id",
    how="left"
)

if selected_category != "All Categories":
    filtered_items = filtered_items[
        filtered_items["category_display"] == selected_category
    ]

    filtered_orders = filtered_orders[
        filtered_orders["order_id"].isin(filtered_items["order_id"])
    ]

filtered_order_ids = filtered_orders["order_id"]

filtered_items = filtered_items[
    filtered_items["order_id"].isin(filtered_order_ids)
]

filtered_payments = payments[
    payments["order_id"].isin(filtered_order_ids)
].copy()

# ==========================================
# KPI CARDS
# ==========================================

st.subheader("Business Overview")

total_revenue = filtered_items["price"].sum()

total_orders = filtered_orders["order_id"].nunique()

average_order_value = (
    total_revenue / total_orders if total_orders > 0 else 0
)

total_customers = customers[
    customers["customer_id"].isin(filtered_orders["customer_id"])
]["customer_unique_id"].nunique()

delivered_orders = filtered_orders[
    filtered_orders["order_status"] == "delivered"
]["order_id"].nunique()

delivered_percentage = (
    delivered_orders / total_orders * 100
    if total_orders > 0 else 0
)

k1, k2, k3, k4 = st.columns(4)

k1.metric("Total Revenue", f"R$ {total_revenue:,.2f}")
k2.metric("Total Orders", f"{total_orders:,}")
k3.metric("Average Order Value", f"R$ {average_order_value:,.2f}")
k4.metric("Delivered Orders", f"{delivered_percentage:.2f}%")

st.divider()

# ==========================================
# CHART STYLE
# ==========================================

def style_chart(fig, height=380):

    fig.update_layout(
        template="plotly_white",
        height=height,
        paper_bgcolor="#F1F8EC",
        plot_bgcolor="#FFFFFF",
        font=dict(
            family="Arial",
            size=13,
            color="#145A36"
        ),
        title_font=dict(
            size=18,
            color="#064E32"
        ),
        margin=dict(l=35, r=25, t=65, b=55),
        legend=dict(
            font=dict(color="#145A36", size=12)
        )
    )

    fig.update_xaxes(
        title_font=dict(size=13, color="#064E32"),
        tickfont=dict(size=11, color="#145A36"),
        showgrid=False
    )

    fig.update_yaxes(
        title_font=dict(size=13, color="#064E32"),
        tickfont=dict(size=11, color="#145A36"),
        gridcolor="#E4F2DF"
    )

    return fig

# ==========================================
# MONTHLY REVENUE
# ==========================================

st.subheader("📈 Monthly Revenue Trend")

monthly_data = filtered_orders[
    ["order_id", "order_purchase_timestamp"]
].merge(
    filtered_items[["order_id", "price"]],
    on="order_id",
    how="inner"
)

monthly_data = monthly_data.dropna(
    subset=["order_purchase_timestamp"]
)

monthly_data["Month"] = (
    monthly_data["order_purchase_timestamp"]
    .dt.strftime("%b %Y")
)

monthly_revenue = (
    monthly_data.groupby("Month", as_index=False)["price"]
    .sum()
)

if not monthly_revenue.empty:

    monthly_revenue["MonthDate"] = pd.to_datetime(
        monthly_revenue["Month"],
        format="%b %Y"
    )

    monthly_revenue = monthly_revenue.sort_values("MonthDate")

    fig1 = px.line(
        monthly_revenue,
        x="Month",
        y="price",
        markers=True,
        title="Monthly Sales Revenue",
        labels={
            "Month": "Purchase Month",
            "price": "Revenue (R$)"
        },
        color_discrete_sequence=[GREEN]
    )

    fig1.update_traces(
        line=dict(width=3),
        marker=dict(size=8),
        hovertemplate=(
            "Month: %{x}<br>"
            "Revenue: R$ %{y:,.2f}"
            "<extra></extra>"
        )
    )

    fig1.update_yaxes(
        tickprefix="R$ ",
        tickformat=",.0f"
    )

    st.plotly_chart(
        style_chart(fig1),
        use_container_width=True
    )

else:
    st.info("No monthly revenue data for these filters.")

# ==========================================
# ORDER STATUS AND PAYMENT METHODS
# ==========================================

left, right = st.columns(2)

with left:

    st.subheader("📦 Order Status Distribution")

    status_data = (
        filtered_orders["order_status"]
        .value_counts()
        .reset_index()
    )

    status_data.columns = ["Order Status", "Orders"]

    if not status_data.empty:

        fig2 = px.pie(
            status_data,
            names="Order Status",
            values="Orders",
            hole=0.55,
            color_discrete_sequence=[
                "#064E32", "#238443", "#52A866",
                "#A8D5A2", "#DCEED5", "#8DBF85"
            ]
        )

        fig2.update_traces(
            textposition="inside",
            textinfo="percent",
            hovertemplate=(
                "%{label}<br>"
                "Orders: %{value:,}<br>"
                "Share: %{percent}"
                "<extra></extra>"
            )
        )

        st.plotly_chart(
            style_chart(fig2, 350),
            use_container_width=True
        )

    else:
        st.info("No order status data available.")

with right:

    st.subheader("💳 Payment Method Distribution")

    payment_summary = (
        filtered_payments.groupby("payment_type", as_index=False)
        ["payment_value"].sum()
    )

    if not payment_summary.empty:

        fig3 = px.pie(
            payment_summary,
            names="payment_type",
            values="payment_value",
            hole=0.55,
            color_discrete_sequence=[
                "#064E32", "#238443", "#52A866",
                "#A8D5A2", "#DCEED5"
            ]
        )

        fig3.update_traces(
            textposition="inside",
            textinfo="percent",
            hovertemplate=(
                "%{label}<br>"
                "Payment: R$ %{value:,.2f}<br>"
                "Share: %{percent}"
                "<extra></extra>"
            )
        )

        st.plotly_chart(
            style_chart(fig3, 350),
            use_container_width=True
        )

    else:
        st.info("No payment data available.")

# ==========================================
# CATEGORY AND SELLER ANALYSIS
# ==========================================

left, right = st.columns(2)

with left:

    st.subheader("🏆 Top Product Categories")

    category_summary = (
        filtered_items.groupby("category_display", as_index=False)
        ["price"].sum()
        .sort_values("price", ascending=False)
        .head(10)
    )

    if not category_summary.empty:

        fig4 = px.bar(
            category_summary.sort_values("price"),
            x="price",
            y="category_display",
            orientation="h",
            labels={
                "price": "Revenue (R$)",
                "category_display": "Product Category"
            },
            color_discrete_sequence=[GREEN]
        )

        fig4.update_traces(
            hovertemplate=(
                "%{y}<br>"
                "Revenue: R$ %{x:,.2f}"
                "<extra></extra>"
            )
        )

        fig4.update_xaxes(tickprefix="R$ ", tickformat=",.0f")

        st.plotly_chart(
            style_chart(fig4, 400),
            use_container_width=True
        )

    else:
        st.info("No category data available.")

with right:

    st.subheader("⭐ Top 5 Sellers")

    seller_summary = (
        filtered_items.groupby("seller_id", as_index=False)
        ["price"].sum()
        .sort_values("price", ascending=False)
        .head(5)
    )

    if not seller_summary.empty:

        fig5 = px.bar(
            seller_summary.sort_values("price"),
            x="price",
            y="seller_id",
            orientation="h",
            labels={
                "price": "Revenue (R$)",
                "seller_id": "Seller ID"
            },
            color_discrete_sequence=[MEDIUM_GREEN]
        )

        fig5.update_traces(
            hovertemplate=(
                "Seller: %{y}<br>"
                "Revenue: R$ %{x:,.2f}"
                "<extra></extra>"
            )
        )

        fig5.update_xaxes(tickprefix="R$ ", tickformat=",.0f")

        st.plotly_chart(
            style_chart(fig5, 400),
            use_container_width=True
        )

    else:
        st.info("No seller data available.")

# ==========================================
# CUSTOMER TABLE
# ==========================================

st.subheader("👥 Customer Details")

customer_data = customers[
    customers["customer_id"].isin(filtered_orders["customer_id"])
].copy()

customer_data = customer_data[
    [
        "customer_unique_id",
        "customer_city",
        "customer_state"
    ]
].drop_duplicates()

st.dataframe(
    customer_data,
    use_container_width=True,
    hide_index=True,
    height=300
)

# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown(
    "<center style='color:#145A36;'>"
    "<b>Olist E-Commerce Analytics</b><br>"
    "Built with Python | Pandas | Plotly | Streamlit"
    "</center>",
    unsafe_allow_html=True
)
