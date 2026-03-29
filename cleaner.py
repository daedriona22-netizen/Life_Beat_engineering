def clean_heartrate_data(data: list) -> tuple:
    """
    Clean raw heart-rate data by removing malformed or impossible values.
    """
    clean_data = []
    removed_values = []
    for item in data:
           item = item.strip()
    if item.isdigit():clean_data.append(item)
    else: removed_values.append(item) 
    return (clean_data, removed_values)
