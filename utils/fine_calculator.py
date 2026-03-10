# utils/fine_calculator.py

def calculate_fine(days_overdue, daily_rate=0.50, max_fine=None, grace_days=0):
    """
    Calculate fine for overdue books.

    Args:
        days_overdue (int): Number of days past the due date.
        daily_rate (float): Fine amount per day (default 0.50).
        max_fine (float, optional): Maximum total fine cap.
        grace_days (int): Number of days with no fine after due date.

    Returns:
        float: Total fine amount.
    """
    if days_overdue <= grace_days:
        return 0.0
    fine = (days_overdue - grace_days) * daily_rate
    if max_fine is not None:
        fine = min(fine, max_fine)
    return fine