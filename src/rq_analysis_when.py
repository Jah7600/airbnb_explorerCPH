import pandas as pd
import plotly.express as px
from pathlib import Path
from src.rq_analysis_where import listings_clean
from src.visual_style import apply_chart_style, COLOUR_PALETTE

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "cleaned_data"

# load datasets
calendar_clean = pd.read_csv(DATA_PATH / "calendar_clean.csv")
weekly_data = pd.read_csv(DATA_PATH / "weekly_data.csv")
score_data = pd.read_csv(DATA_PATH / "weekly_scores.csv")

# convert dates
calendar_clean["date"] = pd.to_datetime(calendar_clean["date"])
weekly_data["week_start"] = pd.to_datetime(weekly_data["week_start"])
score_data["week_start"] = pd.to_datetime(score_data["week_start"])


calendar_clean["available"] = calendar_clean["available"].replace({
    "t": True,
    "f": False
})

calendar_clean["week_start"] = (
    calendar_clean["date"].dt.to_period("W").dt.start_time
)


def create_weekly_availability_chart(data=weekly_data):

    if data.empty:
        return px.line().update_layout(
            title="No results match the selected filters",
            template="plotly_white"
        )

    fig = px.line(
        data.sort_values("week_start"),
        x="week_start",
        y="availability_pct",
        facet_col="neighbourhood_cleansed",
        facet_col_wrap=3,
        labels={
            "week_start": "Week starting",
            "availability_pct": "Availability",
            "neighbourhood_cleansed": "Neighbourhood"
        },
        markers=True
    )

    fig.for_each_annotation(
        lambda a: a.update(text=a.text.split("=")[-1])
    )

    fig.update_layout(
        template="plotly_white",
        height=800,
        showlegend=False
    )

    fig.update_yaxes(ticksuffix="%", rangemode="tozero")
    fig.update_traces(line_color="#4083c4")

    if data["week_start"].nunique() == 1:
        week = pd.Timestamp(data["week_start"].iloc[0])

        fig.update_xaxes(
            range=[
                week - pd.Timedelta(days=3),
                week + pd.Timedelta(days=3)
            ],
            tickvals=[week],
            tickformat="%d %b %Y"
        )
    fig = apply_chart_style(fig)
    return fig



def create_weekly_price_chart(data=weekly_data):

    fig = px.line(
        data,
        x="week_start",
        y="median_price",
        color="neighbourhood_cleansed",
        color_discrete_sequence=COLOUR_PALETTE,
          line_dash_sequence=[
            "solid", "dot", "dash", "longdash",
            "dashdot", "longdashdot"
        ],
        symbol="neighbourhood_cleansed",
        symbol_sequence=[
            "circle", "square", "diamond", "cross",
            "x", "triangle-up", "triangle-down",
            "triangle-left", "triangle-right",
            "star", "hexagon"
        ],
        labels={
            "week_start": "Week starting",
            "median_price": "Median price (DKK)",
            "neighbourhood_cleansed": "Neighbourhood"
        },
        markers=True
    )

    fig.update_traces(
        line=dict(width=2.5),
        marker=dict(size=6)
    )

    fig.update_layout(
        template="plotly_white",
        yaxis_ticksuffix=" DKK"
    )

    if data["week_start"].nunique() == 1:
        week = pd.Timestamp(data["week_start"].iloc[0])

        fig.update_xaxes(
            range=[
                week - pd.Timedelta(days=3),
                week + pd.Timedelta(days=3)
            ],
            tickvals=[week],
            tickformat="%d %b %Y"
        )
    fig = apply_chart_style(fig)
    return fig


def create_score_heatmap(data=score_data):

    fig = px.imshow(
        score_data.pivot(
            index="neighbourhood_cleansed",
            columns="week_start",
            values="score"
        ),
        aspect="auto",
        color_continuous_scale="Cividis",       # color blind safe 
        zmin=0,
        zmax=10,
        labels={
            "x": "Week",
            "y": "Neighbourhood",
            "color": "Score (1 - 10)"
        }
    )

    fig.update_layout(template="plotly_white")
    fig = apply_chart_style(fig)
    return fig

# category-based recommendations
categories = [
    "Best value",
    "Budget traveller",
    "Crowd favourite",
    "Hidden gem",
    "Easy to book"
]

def get_best_stay(category="Best value", data=score_data):

    data = score_data.copy()

    if category == "Budget traveller":
        data = data.sort_values("median_price")

    elif category == "Crowd favourite":
        data = data.sort_values(
            ["total_reviews", "score"], ascending=False
        )

    elif category == "Hidden gem":
        limit = data.drop_duplicates("neighbourhood_cleansed")["n_listings"].median()
        data = data[data["n_listings"] <= limit]
        data = data.sort_values("score", ascending=False)

    elif category == "Easy to book":
        data = data.sort_values(
            ["availability_pct", "score"], ascending=False
        )

    else:
        data = data.sort_values("score", ascending=False)

        if data.empty:
            return "No results match the selected filters."

    best = data.iloc[0]

    neighbourhood = best["neighbourhood_cleansed"]
    week = best["week_start"].strftime("%d %B %Y")
    price = best["median_price"]
    availability = best["availability_pct"]

    availability_ratio = round(100 / availability) if availability > 0 else None

    availability_text = (
    f"about 1 in {availability_ratio} places are still free to book."
    if availability_ratio else "no places are currently available"
)    
    
    return (
    f"Stay in {neighbourhood} during the "
    f"week starting {week}. "
    f"A typical place costs about {price:,.0f} DKK a night, "
    f"and {availability_text}"
)


def filter_listings(neighbourhoods, room_types, max_price):

    data = listings_clean.copy()

    if neighbourhoods:
        data = data[data["neighbourhood_cleansed"].isin(neighbourhoods)]

    if room_types:
        data = data[data["room_type"].isin(room_types)]

    if max_price is not None:
        data = data[data["price_numeric"] <= max_price]

    return data


def filter_dashboard(neighbourhoods, room_types, max_price, start_date, end_date):

    data = filter_listings(neighbourhoods, room_types, max_price)

    # use existing results when no filters are selected
    if not neighbourhoods and not room_types and max_price is None \
            and not start_date and not end_date:
        return data, weekly_data, score_data

    calendar = calendar_clean.copy()

    if start_date:
        calendar = calendar[calendar["date"] >= pd.Timestamp(start_date)]

    if end_date:
        calendar = calendar[calendar["date"] <= pd.Timestamp(end_date)]

    # join calendar with filtered listings
    calendar_listings = calendar.merge(
        data[["id", "neighbourhood_cleansed"]],
        left_on="listing_id",
        right_on="id",
        how="inner"
    ).drop(columns="id")

    # weekly availability
    weekly_availability = calendar_listings.groupby(
        ["neighbourhood_cleansed", "week_start"]
    )["available"].mean().reset_index()

    weekly_availability["available"] = (
        weekly_availability["available"] * 100
    ).round(1)

    # keep priced listings and exclude price outliers
    listings_priced = data[data["price_numeric"].notna()].copy()

    listings_priced["price_per_guest"] = (
        listings_priced["price_numeric"] / listings_priced["accommodates"]
    )

    listings_priced = listings_priced[
        ~(listings_priced["price_per_guest"] > 6000)
    ]

    # weekly median price
    available_listings = calendar_listings[
        calendar_listings["available"] == True
    ]

    available_listings = available_listings.merge(
        listings_priced[["id", "price_numeric"]],
        left_on="listing_id",
        right_on="id",
        how="inner"
    ).drop(columns="id")

    weekly_price = available_listings.groupby(
        ["neighbourhood_cleansed", "week_start"]
    )["price_numeric"].median().reset_index()

    weekly_price["price_numeric"] = weekly_price["price_numeric"].round(2)

    # join weekly availability and price
    weekly = weekly_availability.merge(
        weekly_price,
        on=["neighbourhood_cleansed", "week_start"],
        how="left"
    )

    weekly = weekly.rename(columns={
        "available": "availability_pct",
        "price_numeric": "median_price"
    })

    # calculate scores
    scores = weekly.dropna(
        subset=["median_price", "availability_pct"]
    ).copy()

    a = scores["availability_pct"]
    p = scores["median_price"]

    scores["availability_score"] = (
        (a - a.min()) / (a.max() - a.min())
        if a.max() != a.min() else 0.5
    )

    scores["price_score"] = (
        (p.max() - p) / (p.max() - p.min())
        if p.max() != p.min() else 0.5
    )

    scores["score"] = (
        1 + (scores["availability_score"] + scores["price_score"]) / 2 * 9
    ).round(2)

    # listing count and historical reviews
    neighbourhood_stats = data.groupby("neighbourhood_cleansed").agg(
        n_listings=("id", "nunique"),
        total_reviews=("number_of_reviews", "sum")
    ).reset_index()

    scores = scores.merge(
        neighbourhood_stats,
        on="neighbourhood_cleansed",
        how="left"
    )

    # filter Where charts by available listings during selected dates
    if start_date or end_date:
        data = data[data["id"].isin(
            calendar_listings.loc[
                calendar_listings["available"] == True, "listing_id"
            ]
        )]

    return data, weekly, scores
