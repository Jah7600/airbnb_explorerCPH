from dash import Dash, html, dcc, Input, Output
from plotly import data

# Import (where) visualization functions
from src.rq_analysis_where import (
    create_neighbourhood_chart,
    create_map,
    create_room_type_chart,
    create_host_type_chart,
    listings_clean
)

# Import (when) visualisation functions
from src.rq_analysis_when import (
    create_weekly_availability_chart,
    create_weekly_price_chart,
    create_score_heatmap,
    get_best_stay,
    categories,
    filter_dashboard
)   


# Initialize Dash
app = Dash(__name__)

app.title = "Copenhagen Airbnb Explorer"

def chart_description(text):
    return html.P(
        text,
        style={
            "fontSize": "14px",
            "color": "#555555",
            "marginTop": "5px",
            "fontStyle": "italic",
            "marginBottom": "10px"
        }
    )

app.layout = html.Div([

    # Dashboard heading
    html.H1(
        "Copenhagen Airbnb Explorer",
        style={"textAlign": "center"}
    ),

    html.P(
        "Explore where and when to stay in Copenhagen.",
        style={"textAlign": "center"}
    ),

    html.Hr(),

    # Dashboard filters
    html.Div([

        html.Div([
        html.Label("Neighbourhood"),
        dcc.Dropdown(
            id="neighbourhood-filter",
            options=sorted(listings_clean["neighbourhood_cleansed"].dropna().unique()),
            multi=True,
            placeholder="All neighbourhoods"
        )
    ]),

    html.Div([
        html.Label("Room type"),
        dcc.Dropdown(
            id="room-type-filter",
            options=sorted(listings_clean["room_type"].dropna().unique()),
            multi=True,
            placeholder="All room types"
        )
    ]),

    html.Div([
        html.Label("Travel period"),
        dcc.DatePickerRange(
            id="date-filter",
            display_format="DD/MM/YYYY"
        )
    ]),

    html.Div([
        html.Label("Maximum nightly price"),
        dcc.Input(
            id="price-filter",
            type="number",
            min=0,
            placeholder="No limit"
        )
    ]),

    html.Button(
    "Clear filters",
    id="clear-filters",
    n_clicks=0,
    style={
        "padding": "8px 15px",
        "backgroundColor": "#f0f0f0",
        "border": "1px solid #ccc",
        "borderRadius": "5px",
        "cursor": "pointer"
    }
),

], style={
    "display": "grid",
    "gridTemplateColumns": "repeat(4, 1fr)",
    "gap": "20px",
    "padding": "20px",
    "position": "sticky",
    "top": "0",
    "zIndex": 1000,
    "backgroundColor": "white",
    "boxShadow": "0 2px 5px rgba(0,0,0,0.1)",
    "alignItems": "end"
}),

html.Hr(),

    # WHERE section
    html.H2("Where to stay in Copenhagen?"),

    # First row
    html.Div([

        html.Div([
            html.H3("Listings by Neighbourhood"),
            chart_description(
                "Compare how many Airbnb rentals are listed in each neighbourhood."
            ),
            dcc.Graph(id="neighbourhood-chart", figure=create_neighbourhood_chart())
        ], style={"width": "49%"}),

        html.Div([
            html.H3("Geographical Distribution"),
            chart_description(
                "Explore where Airbnb rentals are located across Copenhagen."
                ),
            dcc.Graph(id="map-chart", figure=create_map())
        ], style={"width": "49%"})

    ], style={
        "display": "flex",
        "gap": "2%",
        "marginBottom": "30px"
    }),

    # Second row
    html.Div([

        html.Div([
            html.H3("Room Types Across Neighbourhoods"),
            chart_description(
                "Compare the types of accommodation offerred in each neighbourhood."
            ),
            dcc.Graph(id="room-type-chart", figure=create_room_type_chart())
        ], style={"width": "49%"}),

        html.Div([
            html.H3("Host Types Across Neighbourhoods"),
            chart_description(
                    "Look at how many properties are offered by single and multiple-property hosts."
            ),
            dcc.Graph(id="host-type-chart", figure=create_host_type_chart())
        ], style={"width": "49%"})

    ], style={
        "display": "flex",
        "gap": "2%",
        "marginBottom": "30px"
    }),

    html.Hr(),

    # WHEN section
    html.H2("When to stay in Copenhagen?"),

    html.Div([
        html.H3("Weekly Availability by Neighbourhood"),
        chart_description(
            "Identify which weeks and neighbourhoods provide a higher likelihood of finding available listings."
        ),
        dcc.Graph(id="availability-chart", figure=create_weekly_availability_chart())
    ]),

    html.Div([
        html.H3("Weekly Median Price by Neighbourhood"),
        chart_description(
            "Compare average advertised prices per night for different times of the year - to find more affordable travel periods."
    ),
        dcc.Graph(id="price-chart", figure=create_weekly_price_chart())
    ]),

    html.Hr(),

        # Combined WHERE and WHEN section
    html.H2("Where and when to stay in Copenhagen?"),

    html.Div([
        html.H3("What matters most to you?"),

        dcc.Dropdown(
            id="traveller-category",
            options=[{"label": c, "value": c} for c in categories],
            value="Best value",
            clearable=False,
            style={"width": "350px"}
        ),

        html.P(
            id="category-hint",
            style={"fontSize": "14px", 
                   "color": "#666666", 
                   "marginTop": "8px", 
                   "fontStyle": "italic"}
        ),

        html.Div([
            html.H3(
                "Our top pick for your stay",
                style={"marginTop": "0"}
                ),
                html.P(
                    id="recommendation",
                    style={
                        "fontSize": "18px",
                        "marginBottom": "0"
                        }
                        )
                        ], style={
                            "backgroundColor": "#eef6f0",
                            "border": "1px solid #b5d5bf",
                            "borderRadius": "12px",
                            "padding": "20px",
                            "marginTop": "20px",
                            "marginBottom": "30px"
                            }),

        
        html.H3("Best Neighbourhoods and Travel Periods"),
        chart_description(
            "Explore the best neighbourhoods and travel periods based on your preferences."
        ),
        dcc.Graph(id="score-heatmap", figure=create_score_heatmap())

    ])

], style={
    "padding": "20px",
    "maxWidth": "1600px",
    "margin": "auto"
})

## if __name__ == "__main__":
    ## app.run(debug=True)

@app.callback(
    Output("neighbourhood-chart", "figure"),
    Output("map-chart", "figure"),
    Output("room-type-chart", "figure"),
    Output("host-type-chart", "figure"),
    Output("availability-chart", "figure"),
    Output("price-chart", "figure"),
    # Output("score-heatmap", "figure"),
    Output("recommendation", "children"),
    Input("neighbourhood-filter", "value"),
    Input("room-type-filter", "value"),
    Input("price-filter", "value"),
    Input("date-filter", "start_date"),
    Input("date-filter", "end_date"),
    Input("traveller-category", "value")
)

def update_dashboard(neighbourhoods, room_types, max_price,
                     start_date, end_date, category):

    data, weekly, scores = filter_dashboard(
        neighbourhoods, room_types, max_price,
        start_date, end_date
    )

    return (
        create_neighbourhood_chart(data),
        create_map(data),
        create_room_type_chart(data),
        create_host_type_chart(data),
        create_weekly_availability_chart(weekly),
        create_weekly_price_chart(weekly),
        # create_score_heatmap(scores),
        get_best_stay(category, scores)
    )

@app.callback(
    Output("neighbourhood-filter", "value"),
    Output("room-type-filter", "value"),
    Output("date-filter", "start_date"),
    Output("date-filter", "end_date"),
    Output("price-filter", "value"),
    Input("clear-filters", "n_clicks"),
    prevent_initial_call=True
)
def clear_filters(n_clicks):
    return [], [], None, None, None

@app.callback(
    Output("category-hint", "children"),
    Input("traveller-category", "value")
)

def update_category_hint(category):
    hints = {
        "Best value": "To give you a good balance between price and availability.",
        "Budget traveller": "These are the most affordable options.",
        "Crowd favourite": "Stay in neighbourhoods that are popular with guests.",
        "Hidden gem": "Discover good-value neighbourhoods with fewer listings.",
        "Easy to book": "Find places with the highest availability."
    }
    return hints.get(category, "")


if __name__ == "__main__":
    app.run(debug=True, use_reloader=False, host="127.0.0.1", port=8051)