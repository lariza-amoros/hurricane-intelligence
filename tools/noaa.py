# deterministic programming
import pandas as pd

def parse_coordinate(value: str) -> float:
    """
    Convert a HURDAT2 geographic coordinate
    into a signed decimal coordinate.
    """
    number = float(value[:-1])
    if value[-1] in ("S", "W"):
        number *= -1
    return number

def load_hurricane(
    name: str,
    year: int,
    path: str = "data/hurdat2.txt"
) -> pd.DataFrame:
    """
    Load historical records for a selected
    hurricane from the HURDAT2 dataset.
    """
    records = []
    selected = False

    with open(path, encoding="utf-8") as file:
        for line in file:
            fields = [
                value.strip()
                for value in line.split(",")
            ]

            # Identify hurricane header
            if fields[0].startswith(("AL", "EP", "CP")):
                selected = (
                    fields[1].upper() == name.upper()
                    and fields[0][-4:] == str(year)
                )
                continue

            # Extract hurricane observations
            if selected and len(fields) >= 8:
                records.append({
                    "datetime": fields[0] + fields[1],
                    "event": fields[2],
                    "status": fields[3],
                    "latitude": parse_coordinate(fields[4]),
                    "longitude": parse_coordinate(fields[5]),
                    "wind_knots": int(fields[6]),
                    "pressure_hpa": int(fields[7])
                })

    df = pd.DataFrame(records)

    if df.empty:
        raise ValueError(
            f"Hurricane {name} ({year}) not found."
        )

    # Convert dates into timestamps
    df["datetime"] = pd.to_datetime(
        df["datetime"],
        format="%Y%m%d%H%M",
        utc=True
    )

    # Handle missing observations
    for column in ["wind_knots", "pressure_hpa"]:
        df[column] = df[column].replace(
            -999, float("nan")
        )

    # Convert knots into miles per hour
    df["wind_mph"] = df["wind_knots"] * 1.15078

    return df.sort_values(
        "datetime"
    ).reset_index(drop=True)
    
if __name__ == "__main__":
    df = load_hurricane("MARIA", 2017)
    print(df.head())
    print(df.describe())