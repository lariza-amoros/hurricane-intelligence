from pathlib import Path
import plotly.express as px

def create_visualizations(
    df,
    name,
    output_dir
):
    output_dir = Path(output_dir)
    output_dir.mkdir(
        parents=True,
        exist_ok=True
    )

        # Hurricane trajectory
    track = px.scatter_geo(
        df,
        lat="latitude",
        lon="longitude",
        color="wind_mph",
        hover_data=[
            "datetime",
            "pressure_hpa"
        ],
        title=f"Hurricane {name} Track",
        color_continuous_scale="Turbo"
    )

    track.update_geos(
        fitbounds="locations"
    )

    track.write_html(
        output_dir / "track.html"
    )
        # Wind speed evolution
    wind = px.line(
        df,
        x="datetime",
        y="wind_mph",
        title=f"Hurricane {name} Wind Speed",
        labels={
            "datetime": "Date and Time (UTC)",
            "wind_mph": "Wind Speed (mph)"
        }
    )

    wind.write_html(
        output_dir / "wind.html"
    )
    
    # Pressure evolution

    pressure = px.line(
        df,
        x="datetime",
        y="pressure_hpa",
        title=f"Hurricane {name} Pressure",
        labels={
            "datetime": "Date and Time (UTC)",
            "pressure_hpa": "Pressure (hPa)"
        }
    )
        
          
    pressure.write_html(
        output_dir / "pressure.html"
    )
    
    # Wind Pressure evolution

    relationship= px.scatter(
        df,
        x="pressure_hpa",
        y="wind_mph",
        title=f"Hurricane {name} Wind-Pressure Relationship",
        labels={
            "pressure_hpa": "Pressure (hPa)",
            "wind_mph": "Wind Speed (mph)"
        }
    )
        
          
    relationship.write_html(
        output_dir / "wind_pressure.html"
    )
    

   

   
