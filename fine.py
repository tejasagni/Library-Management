def calculate_fine(days_late):
    fine = 0
    rate = 10
    week = 1

    while days_late > 0:
        days_in_week = min(7, days_late)
        fine += days_in_week * rate
        days_late -= days_in_week

        week += 1
        rate = 10 * week

    return fine
