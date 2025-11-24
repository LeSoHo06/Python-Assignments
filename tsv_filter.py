import os

def main():
    # Ask the user for the input TSV filename and validate it
    input_file = input("Please enter the input TSV filename: ")
    check_input_file(input_file)

    # Ask the user for the output TSV filename and validate it
    output_file = input("Please enter the output TSV filename: ")
    check_output_file(output_file)

    # Read data from the input TSV file
    column_names, column_types, distinct_column_values, records = read_input_file(input_file)

    # Display the column information to the user
    print("\nThe TSV file has the following columns:")
    for index in range(len(column_names)):
        print(f"{index + 1}. {column_names[index]} ({column_types[index]})")

    # Get columns to exclude from the output
    columns_to_exclude = None
    while columns_to_exclude is None:
        columns_to_exclude = get_unique_integers_from_user("Numbers of the columns to exclude separated by commas: ", len(column_names), 0)
    
    # Create a list of columns to include in the output, excluding the specified columns
    output_columns = [i for i in range(len(column_names)) if i + 1 not in columns_to_exclude]


    # Initialize filters for filtering rows based on column values
    filters = []
    print("\nThe TSV file has the following columns:")
    for index in range(len(column_names)):
        print(f"{index + 1}. {column_names[index]} ({column_types[index]})")


    # Get columns to filter on
    columns_to_filter = None
    while columns_to_filter is None:
        columns_to_filter = get_unique_integers_from_user("Numbers of the columns to filter for separated by commas: ", len(column_names), 0)


    # For each selected filter column, prompt the user for values to exclude
    for column_index in columns_to_filter:
        column_values = distinct_column_values[column_index - 1]
        print(f"\n{column_names[column_index - 1]} contains the following values:")
        for index in range(len(column_values)):
            print(f"{index + 1}: {column_values[index]}")
        values_to_exclude = get_unique_integers_from_user("Numbers of the values to exclude for separated by commas: ", len(column_values), 1)
        
        # Append the filter criteria (column index and values to exclude) to the filters list
        filters.append((column_index - 1, [column_values[i - 1] for i in values_to_exclude]))


    # Display the selected operations to the user
    print_operations(column_names, output_columns, filters)

    # Write the filtered output to the specified output file
    write_output_file(output_file, column_names, records, output_columns, filters)





# Verify if the input file exists
def check_input_file(input_file):
    if os.path.exists(input_file):
        print("Checking input file... Success!")
    else:
        raise FileNotFoundError("Error: File does not exist.")
    




# Reads the TSV file with the name given as argument. If successful, returns the
# a tuple of four lists: The column names, column types, distinct column values
# (list of lists) and the records (list of lists). Otherwise, raises an
# exception.
def read_input_file(input_file):
    file = open(input_file, "r")
    lines = file.readlines()
    column_names = lines[0].strip().split('\t') # Extract column names from the header (first line)
    records = [line.strip().split('\t') for line in lines[1:]] # Extract records from the remaining lines


    num_columns = len(column_names)
    columns = [] # Initialize an empty list to store columns, each column will be represented as a list of values
    for i in range(num_columns):
        columns.append([])

    # Populate the columns list by iterating through each record and appending the corresponding value to each column
    for record in records:
        for i in range(num_columns):
            columns[i].append(record[i])


    column_types = []
    distinct_column_values = []


    # Determine the data type of each column and collect distinct values
    for column_values in columns:
        # If all values in the column are digits, classify it as 'integer'
        if all(value.isdigit() for value in column_values):
            column_types.append("integer")
        # If all values are either 'true' or 'false' (case insensitive), classify it as 'boolean'
        elif all(value.lower() in ["true", "false"] for value in column_values):
            column_types.append("boolean")
        # Otherwise, classify the column as 'string'
        else:
            column_types.append("string")

        # Collect distinct values for the column, ensuring they are sorted
        distinct_column_values.append(sorted(set(column_values)))

    # Ensure they are flat lists before returning the results
    return column_names, column_types, distinct_column_values, records





# Asks the user to input a comma-seperated list of unique integers between 1 and
# the given maximum value with the given minimum length using the given
# description, and returns the list of integers. Repeatedly asks the user upon
# invalid input.
def get_unique_integers_from_user(description, max_value, min_length):
    valid_input = False
    while not valid_input:
        user_input = input(description)
        integers = [int(value) for value in user_input.split(",") if value.isdigit()]
        if len(set(integers)) == len(integers) and all(1 <= value <= max_value for value in integers) and len(integers) >= min_length:
            valid_input = True
        else:
            print("Invalid answer. Please retry.")

    return integers





# Checks that the given argument is a valid output file name. If this is not
# the case, raises an exception. Returns None.
def check_output_file(output_file):
   if not output_file or os.path.isdir(output_file):
        raise ValueError(f"Invalid output file name: {output_file}")





# Writes the column names and the given records to the TSV file with the given
# name, only taking into account the given column indices in output columns and
# filters (a list of pairs of column indices and a list of corresponding values
# to exclude).
def write_output_file(output_file, column_names, records, output_columns, filters):
    file = open(output_file, "w")
    file.write("\t".join([column_names[i] for i in output_columns]) + "\n")
    for record in records:
        include_record = True
        for column_index, values_to_exclude in filters:
            if record[column_index] in values_to_exclude:
                include_record = False
        if include_record:
            file.write("\t".join([record[i] for i in output_columns]) + "\n")
    file.close()
    print(f"\nThe output TSV file {output_file} has been successfully created.")





# Prints a summary of the copying and filtering operations to be applied to
# generate the TSV file for the given column names, the column indices provided
# as output columns to be copied and the filters (a list of pairs of column
# indices and a list of corresponding values to exclude).
def print_operations(column_names, output_columns, filters):
    output_column_names = [column_names[i] for i in output_columns]
    print(f"\nProcessing columns: {', '.join(output_column_names)}")
    for column_index, values_to_exclude in filters:
        column_name = column_names[column_index]
        excluded_values = "or".join(values_to_exclude)
        print(f"{column_name} != {excluded_values}")





if __name__ == '__main__':
    main()







# Note: The information used to solve this assignment was gathered from ChatGPT 4.0 and the official Python documentation.
# ChatGPT helped me find mistakes and improve the overall code quality.
# Specifically, the website https://www.python.org was used to understand and implement the appropriate exception handling.
