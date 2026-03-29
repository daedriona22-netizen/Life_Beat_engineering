import cleaner  

def clean_imports(file_path):
    #open the file and read the data into a list
    with open(file_path, 'r') as file:
        line = file.readline()

    imports = []
    other_lines = []
    # sperate import from the rest of the code 
    for line in line:
        if line.startswith("import") or line.startswith("from"):
            imports.append(line)
        else:
            other_lines.append(line)
        used_code = "".join(other_lines)
        clean_imports = []
     # keep only the import statements that are used in the code
        for imp in imports:
            name = imp.replace("import", "").strip()
            if name in used_code:
                clean_imports.append(imp)
     #combine back the cleaned imports with the rest of the code
    new_code = clean_imports + ["\n"] + other_lines
    #overwrite the original file with the cleaned code
    with open(file_path, 'w') as file:
        file.writelines(new_code)
        print("import cleaned successfully")

import stastical 
import data # this is the data file that contains the heart rate data for all the phases. I am using this file to test my code and make sure it is working correctly. I will be using this file to run my code and see if it is able to clean the data and calculate the average, median, and range correctly. I will also be using this file to test my rolling average function once I have implemented it.
import cleaner # this is the cleaner file that contains the function to clean the heart rate data. I am using this file to clean the data before calculating the average, median, and range. I will be using this file to test my clean_heartrate_data function and make sure it is able to remove any invalid values from the data correctly.

def average(data_list:list)-> float:
    cleaned_data = cleaner.clean_heartrate_data(data_list)
    return stastical.average(cleaned_data)
result = average(data.numbers)

print("average;", result)

def median(data_list:list)-> float:
    cleaned_data = cleaner.clean_heartrate_data(data_list)
    return stastical.median(cleaned_data)
result = median(data.numbers)
print("median;", result)

def range(data_list:list)-> float:
    cleaned_data = cleaner.clean_heartrate_data(data_list)
    return stastical.range(cleaned_data)    
result = range(data.numbers)
print("range;", result)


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
    cleaned_list, removed_values = clean_imports(data)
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
    import data
    import cleaner
    import

    numbers = clean.clean_data(data.numbers)
    print("count;", len(numbers)
    print("min;", min(numbers))
    print("max;", max(numbers))
    print(f"Average: {statistics.mean(numbers)}")
    print(f"Median: {statistics.median(numbers)}")
    print(f"Range: {max(numbers) - min(numbers)}")

if __name__ == "__main__":
    run ("data/phase0.txt")
    run ("data/phase1.txt")
    run("data/phase2.txt")
    run ("data/phase3.txt")