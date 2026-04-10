def estimate_reading_time(text):

    words = len(text.split())

    reading_speed = 200

    minutes = words / reading_speed

    return round(minutes, 2)