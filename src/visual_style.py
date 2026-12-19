
import plotly.express as px

FONT_FAMILY = "Arial, sans-serif"

COLOUR_PALETTE = px.colors.qualitative.Safe
ROOM_COLORS = {
    "Entire home/apt": "#0072B2",
    "Private room": "#E69F00",
    "Shared room": "#009E73"
}

HOST_COLORS = {
    "Single-listing host": "#0072B2",
    "Multi-listing host": "#E69F00"
}
def apply_chart_style(fig, title=None):

    fig.update_layout(
        template="plotly_white",

        font=dict(
            family=FONT_FAMILY,
            size=14,
            color="#333333"
        ),

        title=dict(
            text=title if title else fig.layout.title.text,
            font=dict(
                family=FONT_FAMILY,
                size=21,
                color="#222222"
            ),
            x=0.02,
            xanchor="left"
        ),

        legend=dict(
            font=dict(size=13),
            title_font=dict(size=14)
        ),

        xaxis=dict(
            title_font=dict(size=15),
            tickfont=dict(size=13)
        ),

        yaxis=dict(
            title_font=dict(size=15),
            tickfont=dict(size=13)
        ),

        margin=dict(l=50, r=30, t=70, b=50)
    )

    return fig
