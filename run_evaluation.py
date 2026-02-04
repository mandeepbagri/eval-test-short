
import json
import os


def convert_string_to_array(string: str) -> list[str]:
    """
    Converts a string to an array of words,
    removing leading and trailing spaces and converting to lowercase.
    Example:
        "Spain, Germany,  USA  " -> ["spain", "germany", "us"]
    """
    s = "Spain, Germany, USA"
    arr = s.split(',')
    for i in range(len(arr)):
        arr[i] = arr[i].strip().lower()
    return arr


def lowercase_array(array: list[str]) -> list[str]:
    """
    Converts all strings in an array to lowercase.
    Example:
        ["Spain", "Germany", "USA"] -> ["spain", "germany", "usa"]
    """
    return [arr.strip().lower() for arr in array]


def run_evaluation_pipeline(golden_dataset_path: str, api_response_path: str):
    """Runs evaluation pipeline and outputs the accuracy for both brands and countries"""

    f_gds = open("/Users/data/golden_dataset.json", 'r')
    f_api = open("/Users/data/api_responses.json", 'r')
    golden_dataset = json.load(f_gds)
    api_responses = json.load(f_api)

    print('Golden dataset \n', golden_dataset)
    print('API responses \n', api_responses)

    f_gds.close()
    f_api.close()


if __name__ == "__main__":
    base_dir = os.path.dirname(__file__)
    base_dir = os.path.dirname(__file__)
    print(run_evaluation_pipeline(
        golden_dataset_path=os.path.join(base_dir, "data", "golden_dataset.json"),
        api_response_path=os.path.join(base_dir, "data", "api_responses.json")
    ))