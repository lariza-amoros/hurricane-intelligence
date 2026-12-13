class Hurricane:

    def __init__(self, name, wind_speed):

        self.name = name

        self.wind_speed = wind_speed

    def describe(self):

        return (
            f"{self.name} has winds of "
            f"{self.wind_speed} mph."
        )

storm = Hurricane("Example Storm", 120)

print(storm.describe())