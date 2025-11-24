import inspect
import io
import os
import pytest
import tsv_filter_scaffold
import uuid

###############################################################################
### Test cases: Check Scaffold Compliance
###############################################################################

def test_scaffold_main():
    "Checks that the module has a main function"
    assert 'main' in dir(tsv_filter_scaffold) and inspect.isfunction(tsv_filter_scaffold.main), "main function defined"

def test_scaffold_read_input_file_argument(empty_file):
    "Executes read_input_file on an empty file"
    tsv_filter_scaffold.read_input_file(empty_file)

def test_scaffold_read_input_file_return(empty_file):
    "Executes read_input_file on an empty file and checks whether it return a tuple of four empty lists"
    column_names, columns_types, column_values, records = tsv_filter_scaffold.read_input_file(empty_file)
    assert column_names == [], "No columns"
    assert columns_types == [], "No column types"
    assert column_values == [], "No column values"
    assert records == [], "No records"

def test_scaffold_get_unique_integers_from_user_arguments(monkeypatch):
    "Executes get_unique_integers_from_user(\"\", 100, 0) and simulates one empty line of user input (user directly presses enter)"
    stdin = io.StringIO("\n")
    monkeypatch.setattr("sys.stdin", stdin)
    return tsv_filter_scaffold.get_unique_integers_from_user("", 100, 0)

def test_scaffold_get_unique_integers_from_user_return(monkeypatch):
    """
    Executes get_unique_integers_from_user(\"\", 100, 0), simulates one empty line of user input (user directly presses enter),
    and checks that the function returns an empty list
    """
    assert test_scaffold_get_unique_integers_from_user_arguments(monkeypatch) == [], "No columns selects"

def test_scaffold_check_output_file_argument():
    "Executes check_output_file(path), where path is not an existing file nor a directory"
    tsv_filter_scaffold.check_output_file(str(uuid.uuid4()))

def test_scaffold_check_output_file_return():
    "Executes check_output_file(path), where path is not an existing file nor a directory and checks that the function returns None"
    assert tsv_filter_scaffold.check_output_file(str(uuid.uuid4())) == None

def test_scaffold_write_output_file_argument():
    """"
    Executes write_output_file(path, [], [], [], []), where path is not an existing file nor a directory
    """
    file_name = str(uuid.uuid4())
    result = tsv_filter_scaffold.write_output_file(file_name, [], [], [], [])
    delete_files([file_name])
    return result

def test_scaffold_write_output_file_return():
    """"
    Executes write_output_file(path, [], [], [], []), where path is not an existing file nor a directory,
    and checks that the function returns None
    """
    assert test_scaffold_write_output_file_argument() == None

def test_scaffold_write_output_file_file():
    """"
    Executes write_output_file(path, [], [], [], []), where path is not an existing file nor a directory,
    and checks that it creates a file at path
    """
    file_name = str(uuid.uuid4())
    tsv_filter_scaffold.write_output_file(file_name, [], [], [], [])
    os.remove(file_name) # Throws if file does not exist

def test_scaffold_print_operations_argument():
    "Executes print_operations([], [], [])"
    tsv_filter_scaffold.print_operations([], [], [])

def test_scaffold_print_operations_return():
    "Executes print_operations([], [], []) and checks that the function returns None"
    assert test_scaffold_print_operations_argument() == None

###############################################################################
### Test fixtures
###############################################################################

@pytest.fixture
def empty_file(tmpdir):
    empty_file_name = str(uuid.uuid4())
    file_path = os.path.join(tmpdir, empty_file_name)
    open(os.path.join(tmpdir, empty_file_name), 'a').close()
    yield file_path
    os.remove(file_path)

###############################################################################
### Helper functions
###############################################################################

def delete_files(files):
    for f in files:
        try:
            os.remove(f)
        except FileNotFoundError:
            pass
