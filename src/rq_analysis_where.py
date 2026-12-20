import pandas as pd
import plotly.express as px
from src.visual_style import apply_chart_style, COLOUR_PALETTE, ROOM_COLORS, HOST_COLORS

listings_clean = pd.read_csv("data/cleaned_data/listings_clean.csv")
date_columns = ["last_scraped", "first_review", "last_review"]

for column in date_columns:
    listings_clean[column] = pd.to_datetime(
        listings_clean[column],
        errors="coerce"
    )

print("Dataset loaded successfully!")
print(listings_clean.shape)

def create_neighbourhood_chart(data=listings_clean):

    neighbourhood_counts = (
        data
        .groupby("neighbourhood_cleansed")
        .size()
        .reset_index(name="listing_count")
        .sort_values("listing_count", ascending=True)
    )

    fig = px.bar(
        neighbourhood_counts,
        x="listing_count",
        y="neighbourhood_cleansed",
        orientation="h",
        title="Airbnb Listings by Copenhagen Neighbourhood",
        labels={
            "listing_count": "Number of Listings",
            "neighbourhood_cleansed": "Neighbourhood"
        },
        text="listing_count"
    )

    fig.update_layout(height=650)
    fig = apply_chart_style(fig)
    return fig

def create_map(data=listings_clean):

    fig = px.scatter_map(
        data,
        lat="latitude",
        lon="longitude",
        color="neighbourhood_cleansed",
        hover_name="neighbourhood_cleansed",
        color_discrete_sequence=COLOUR_PALETTE,
        zoom=11,
        height=800,
        opacity=0.6,
        title="Geographical Distribution of Airbnb Listings in Copenhagen"
    )

    fig.update_layout(
        map=dict(
            center=dict(lat=55.6804, lon=12.5585),
            zoom=11,
            style="open-street-map"
        ),
        height=800,
        margin=dict(l=10, r=10, t=60, b=10),
        legend_title="Neighbourhood"
    )
    fig = apply_chart_style(fig)
    return fig


def create_room_type_chart(data=listings_clean):

    room_type_percentages = (
        pd.crosstab(
            data["neighbourhood_cleansed"],
            data["room_type"],
            normalize="index"
        ) * 100
    ).round(2).reindex(
        columns=["Entire home/apt", "Private room", "Shared room"],
        fill_value=0
    )

    fig = px.bar(
        room_type_percentages.reset_index(),
        x="neighbourhood_cleansed",
        y=["Entire home/apt", "Private room", "Shared room"],
        title="Room Type Distribution Across Copenhagen Neighbourhoods",
        labels={
            "neighbourhood_cleansed": "Neighbourhood",
            "value": "Percentage of Listings (%)",
            "variable": "Room Type"
        },
        barmode="stack",
        color_discrete_map=ROOM_COLORS    )

    fig.update_layout(
        yaxis=dict(title="Percentage of Listings (%)", range=[0, 100]),
        xaxis=dict(title="Neighbourhood", tickangle=-45),
        height=650,
        legend_title="Room Type"
    )
    fig = apply_chart_style(fig)
    return fig

def create_host_type_chart(data=listings_clean):

    host_type_percentages = (
        pd.crosstab(
            data["neighbourhood_cleansed"],
            data["host_type"],
            normalize="index"
        ) * 100
    ).round(2).reindex(
        columns=["Single-listing host", "Multi-listing host"],
        fill_value=0
    )

    fig = px.bar(
        host_type_percentages.reset_index(),
        x="neighbourhood_cleansed",
        y=["Single-listing host", "Multi-listing host"],
        title="Host Type Distribution Across Copenhagen Neighbourhoods",
        labels={
            "neighbourhood_cleansed": "Neighbourhood",
            "value": "Percentage of Listings (%)",
            "variable": "Host Type"
        },
        barmode="stack",
        # color_discrete_sequence=COLOUR_PALETTE
        color_discrete_map=HOST_COLORS
    )

    fig.update_layout(
        yaxis=dict(title="Percentage of Listings (%)", range=[0, 100]),
        xaxis=dict(title="Neighbourhood", tickangle=-45),
        height=650,
        legend_title="Host Type"
    )

    fig = apply_chart_style(fig)
    return fig

if __name__ == "__main__":

    create_neighbourhood_chart().show()
    create_map().show()
    create_room_type_chart().show()
    create_host_type_chart().show()