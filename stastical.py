def average(data: list) -> float:
    """
    Calculate average of a list of integers using a for-loop. Assumes data is clean.
    """
    total = 0
    for item in data:
        total = total + int(item)
        avg = total / len(data) 
    return round(avg, 2)

def median(data: list) -> float:
    """
    """
    sorted_data= sorted(data)
    mid =len(sorted_data) // 2
    if len(sorted_data) % 2 == 0:
        median_data =(sorted_data [mid - 1] + sorted_data[mid]) / 2
    else:
        median_data = sorted_data[mid]  
    return round(median_data, 2)

def range(data: list) -> float:
    """
    """
    print("data:" , sorted_data)
    sorted_data = sorted([float(x) for x in data])
    range_data = (sorted_data[-1]) - (sorted_data[0])
    return round(range_data, 2)