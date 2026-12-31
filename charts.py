import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")
COLOR = "#2a6f97"

def new_chart(title, x="", y="", size=(8, 5)):
    fig, ax = plt.subplots(figsize=size)
    ax.set_title(title)
    ax.set_xlabel(x)
    ax.set_ylabel(y)
    ax.tick_params(axis="x", labelrotation=45)
    return fig, ax

def pie_chart(df, col="market_segment"):
    data = df[col].value_counts()
    if len(data) > 5:
        top = data.head(5).copy()
        top["Others"] = data.iloc[5:].sum()
        data = top
    fig, ax = new_chart(f"Share of {col}")
    ax.pie(data.values, autopct="%1.1f%%", colors=sns.color_palette("Blues_r", len(data)))
    ax.legend(data.index, loc="center left", bbox_to_anchor=(1, 0.5))
    return fig

def histogram(df, col="lead_time"):
    fig, ax = new_chart(f"Distribution of {col}", col, "Bookings")
    sns.histplot(df[col], bins=30, color=COLOR, ax=ax)
    return fig

def line_chart(df, col="adr", date="arrival_date"):
    data = df.groupby(df[date].dt.to_period("M"))[col].mean()
    fig, ax = new_chart(f"Monthly average {col}", "Month", col)
    ax.plot(data.index.astype(str), data.values, marker="o", color=COLOR)
    ax.tick_params(axis="x", rotation=90)
    return fig

def bar_chart(df, cat="market_segment", col="adr"):
    data = df.groupby(cat)[col].mean().sort_values(ascending=False).head(10)
    fig, ax = new_chart(f"Average {col} by {cat}", cat, col)
    ax.bar(data.index.astype(str), data.values, color=COLOR)
    ax.tick_params(axis="x", rotation=45)
    return fig

def scatter_plot(df, x="lead_time", y="adr"):
    data = df.sample(min(len(df), 3000), random_state=1)
    fig, ax = new_chart(f"{x} vs {y}", x, y)
    hue = "hotel" if "hotel" in data.columns else None
    sns.scatterplot(data=data, x=x, y=y, hue=hue, alpha=0.5, ax=ax)
    return fig

def box_plot(df, cat="hotel", col="adr"):
    fig, ax = new_chart(f"Spread of {col} by {cat}", cat, col)
    sns.boxplot(data=df, x=cat, y=col, color=COLOR, ax=ax)
    return fig

def heatmap(df):
    corr = df.select_dtypes("number").corr()
    fig, ax = new_chart("Correlation heatmap", size=(12, 9))
    sns.heatmap(corr, annot=True, fmt=".1f", cmap="RdBu_r", center=0,
                annot_kws={"size": 7}, ax=ax)
    return fig

def area_chart(df, date="arrival_date"):
    data = df.groupby(df[date].dt.to_period("M")).size().cumsum()
    fig, ax = new_chart("Cumulative bookings over time", "Month", "Total bookings")
    ax.fill_between(data.index.astype(str), data.values, color=COLOR, alpha=0.6)
    ax.tick_params(axis="x", rotation=90)
    return fig

def count_plot(df, col="meal"):
    order = df[col].value_counts().head(10).index
    fig, ax = new_chart(f"Count of {col}", col, "Bookings")
    sns.countplot(data=df, x=col, order=order, color=COLOR, ax=ax)
    return fig

def violin_plot(df, cat="hotel", col="total_nights"):
    data = df[df[col] <= df[col].quantile(0.99)]
    fig, ax = new_chart(f"{col} by {cat} (top 1% hidden)", cat, col)
    sns.violinplot(data=data, x=cat, y=col, color=COLOR, cut=0, ax=ax)
    return fig