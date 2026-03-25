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

# Why is my range showing up as 0? I have tried to convert the data to integers but it is still showing up as 0. I have also tried to print out the sorted data and it looks correct, but the range is still 0. I am not sure what I am doing wrong.
# I tryied changing the sorted data to a list of floats instead of integers, 
def rolling_avg(data: list, k: int) -> float:
    """
    CHALLENGE FUNCTION (Optional)
    """
    pass


def run(file: str):
    """
    Process heart rate data from the a file by cleaning and
    calculating summary statistics. Print out final values.

    Args:
        filename (str): The path to the data file (e.g., 'data/phase0.txt').

    Returns:
        float, float, float: You will return the average, median, and range.
    """
    data = []

    # open file using file I/O and read it into the `data` list

    file_object = open(file)
    for line in file_object:
        data.append(line.strip())
    


    # Use `clean_heartrate_data` to clean the data and remove invalid entries
    cleaned_list, removed_values = clean_heartrate_data(data)
    for item in removed_values:
        print(f"removed invalid values: {item}")
        for item in cleaned_list:
            print(f"cleaned values: {item}")
    # calculate the average, median, and range of this file using the functions you've wrote
    avg = average(cleaned_list)
    med = median(cleaned_list)
    rng = range(cleaned_list)

    # print out your data quality measure to the console
    print(f"Data quality measure: {len(cleaned_list)}/{len(data)} valid values")

    # print out your descriptive statistics to the console
    print(f"Average: {avg}")
    print(f"Median: {med}")
    print(f"Range: {rng}")

if __name__ == "__main__":
    run ("data/phase0.txt")
    run ("data/phase1.txt")
    run("data/phase2.txt")
    run ("data/phase3.txt")
 