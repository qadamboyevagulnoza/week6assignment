def get_daily_temp_swing(weather_day_tuple):
    max_temp = weather_day_tuple[1]
    min_temp = weather_day_tuple[2]
    swing = max_temp - min_temp
    return swing


def find_day_with_largest_swing(weather_data):
    largest_swing = None
    best_day = None

    for day in weather_data:
        swing = get_daily_temp_swing(day)

        if largest_swing is None or swing > largest_swing:
            largest_swing = swing
            best_day = day[0]

    return best_day
def count_days_above_precip(weather_data, threshold):
    count = 0

    for day in weather_data:
        precip = day[3]
        if precip > threshold:
            count += 1

    return count

def get_monthly_summary(weather_data):
    monthly = {}

    for day in weather_data:
        date = day[0]
        max_temp = day[1]
        precip = day[3]

        month = date[:7]

        if month not in monthly:
            monthly[month] = {'max_temps': [], 'total_precip': 0}

        monthly[month]['max_temps'].append(max_temp)
        monthly[month]['total_precip'] += precip

    summary = []

    for month in sorted(monthly.keys()):
        temps = monthly[month]['max_temps']
        avg_max = sum(temps) / len(temps)
        total_precip = monthly[month]['total_precip']
        summary.append((month, avg_max, total_precip))

    return summary

def analyze_weather(weather_data):
    day_with_largest_swing = find_day_with_largest_swing(weather_data)
    num_heavy_rain_days = count_days_above_precip(weather_data, 10.0)
    monthly_summary = get_monthly_summary(weather_data)

    return (day_with_largest_swing, num_heavy_rain_days, monthly_summary)

weather_data = [
    ('2023-10-01', 22, 10, 5.5),
    ('2023-10-02', 25, 11, 0.0),
    ('2023-10-03', 24, 15, 12.0),
    ('2023-11-01', 18, 7, 2.5),
    ('2023-11-02', 15, 6, 15.5),
    ('2023-11-03', 16, 9, 8.0)
]

print(analyze_weather(weather_data))