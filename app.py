import glob
import streamlit as st
import matplotlib.pyplot as plt
import charts as c
from filters import load_data, apply_filters

st.set_page_config(page_title="Hotel Booking Dashboard", layout="wide")
st.title("Hotel Booking Dashboard")
st.write("Explore hotel bookings, prices and guest behaviour using the sidebar filters.")

data = st.cache_data(load_data)(glob.glob("data/*.csv")[0])
nums = data.select_dtypes("number").columns.tolist()
cats = data.select_dtypes(exclude=["number", "datetime"]).columns.tolist()
dates_cols = data.select_dtypes("datetime").columns.tolist()
date_col = "arrival_date" if "arrival_date" in dates_cols else (dates_cols[0] if dates_cols else None)

def pos(options, name):
    return options.index(name) if name in options else 0

# ---------- Sidebar filters ----------
if "v" not in st.session_state:
    st.session_state.v = 0

def reset():
    st.session_state.v += 1

v = st.session_state.v
side = st.sidebar
side.header("Filters")
side.button("Reset / Clear Filters", on_click=reset)

dates = ()
if date_col:
    first, last = data[date_col].min().date(), data[date_col].max().date()
    dates = side.date_input("Date range", (first, last), first, last, key=f"d{v}")

cat = cats[0]
cat_values = side.multiselect(f"Category: {cat}", sorted(data[cat].dropna().unique()), key=f"c{v}")

m_col = side.selectbox("Multi-select column", cats, index=pos(cats, "market_segment"), key=f"mc{v}")
m_values = side.multiselect("Values", sorted(data[m_col].dropna().unique()), key=f"m{v}{m_col}")

n_col = side.selectbox("Range column", nums, index=pos(nums, "adr"), key=f"nc{v}")
low, high = float(data[n_col].min()), float(data[n_col].max())
number = None
if low < high:
    chosen = side.slider("Range", low, high, (low, high), key=f"s{v}{n_col}")
    if chosen != (low, high):
        number = (n_col, *chosen)

text = side.text_input("Search keyword", key=f"t{v}")

df = apply_filters(data, date_col, dates, (cat, cat_values), (m_col, m_values), number, text)
if df.empty:
    st.warning("No records match these filters.")
    st.stop()

side.header("Chart settings")
num = side.selectbox("Main number", nums, index=pos(nums, "adr"))
num2 = side.selectbox("Second number", nums, index=pos(nums, "lead_time"))
group = side.selectbox("Group by", cats, index=pos(cats, "market_segment"))

# ---------- KPI cards ----------
k = st.columns(5)
k[0].metric("Total records", f"{len(df):,}")
k[1].metric(f"Average {num}", f"{df[num].mean():,.1f}")
k[2].metric(f"Average {num2}", f"{df[num2].mean():,.1f}")
k[3].metric(f"Highest {num}", f"{df[num].max():,.1f}")
k[4].metric(f"Lowest {num}", f"{df[num].min():,.1f}")

# ---------- Charts ----------
def show(place, fig):
    place.pyplot(fig)
    plt.close(fig)

top = df[df[group].isin(df[group].value_counts().head(8).index)]

st.header("Categories")
a, b = st.columns(2)
show(a, c.pie_chart(df, group))
show(b, c.bar_chart(df, group, num))
show(a, c.count_plot(df, group))

st.header("Distributions")
a, b = st.columns(2)
show(a, c.histogram(df, num2))
show(b, c.box_plot(top, group, num))
show(a, c.violin_plot(top, group, num2))

if date_col:
    st.header("Trends over time")
    a, b = st.columns(2)
    show(a, c.line_chart(df, num, date_col))
    show(b, c.area_chart(df, date_col))

st.header("Relationships")
show(st, c.scatter_plot(df, num2, num))
show(st, c.heatmap(df))

st.header("Filtered data (first 100 rows)")
st.dataframe(df.head(100))