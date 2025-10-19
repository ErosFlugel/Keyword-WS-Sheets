import requests
from urllib.parse import urlparse

def validate_url_and_check_string(url: str, search_string: str) -> dict:
    """
    Validates a URL and checks if a given string is present within the webpage content.

    Args:
        url (str): The URL of the webpage to validate and check.
        search_string (str): The string to search for within the webpage content.

    Returns:
        dict: A dictionary containing the validation result, search result, and an error message if any.
              Example: {"is_valid_url": True, "string_found": True, "error": None}
    """
    result = {"is_valid_url": False, "string_found": False, "error": None}

    # 1. URL Validation
    try:
        parsed_url = urlparse(url)
        if not all([parsed_url.scheme, parsed_url.netloc]):
            result["error"] = "Invalid URL format: Missing scheme or network location."
            return result
        result["is_valid_url"] = True
    except Exception as e:
        result["error"] = f"URL parsing error: {e}"
        return result

    # 2. Fetch webpage content
    try:
        response = requests.get(url, timeout=10, verify=False)
        response.raise_for_status()  # Raise HTTPError for bad responses (4xx or 5xx)
        webpage_content = response.text
    except requests.exceptions.RequestException as e:
        result["error"] = f"Failed to retrieve webpage content: {e}"
        return result

    # 3. String Search
    if search_string in webpage_content:
        result["string_found"] = True
    else:
        result["string_found"] = False

    return result

if __name__ == "__main__":
    
    url1 = "https://www.google.com"
    string1 = "Google"
    res1 = validate_url_and_check_string(url1, string1)
    print(res1)


    # # Example Usage
    # print("--- Test Case 1: Valid URL, String Found ---")
    # url1 = "https://www.google.com"
    # string1 = "Google"
    # res1 = validate_url_and_check_string(url1, string1)
    # print(f"URL: {url1}, String: '{string1}'\nResult: {res1}\n")

    # print("--- Test Case 2: Valid URL, String Not Found ---")
    # url2 = "https://www.google.com"
    # string2 = "NonExistentString123"
    # res2 = validate_url_and_check_string(url2, string2)
    # print(f"URL: {url2}, String: '{string2}'\nResult: {res2}\n")

    # print("--- Test Case 3: Invalid URL Format ---")
    # url3 = "invalid-url"
    # string3 = "example"
    # res3 = validate_url_and_check_string(url3, string3)
    # print(f"URL: {url3}, String: '{string3}'\nResult: {res3}\n")

    # print("--- Test Case 4: Non-existent Domain ---")
    # url4 = "https://www.nonexistentdomain123456789.com"
    # string4 = "test"
    # res4 = validate_url_and_check_string(url4, string4)
    # print(f"URL: {url4}, String: '{string4}'\nResult: {res4}\n")

    # print("--- Test Case 5: Valid URL, Case Sensitivity (Expected Not Found) ---")
    # url5 = "https://www.example.com"
    # string5 = "EXAMPLE"
    # res5 = validate_url_and_check_string(url5, string5)
    # print(f"URL: {url5}, String: '{string5}'\nResult: {res5}\n")

    # print("--- Test Case 6: Valid URL, Empty String (Expected Found if content exists) ---")
    # url6 = "https://www.google.com"
    # string6 = ""
    # res6 = validate_url_and_check_string(url6, string6)
    # print(f"URL: {url6}, String: '{string6}'\nResult: {res6}\n")

    # print("--- Test Case 7: Valid URL, String Found (Case Insensitive) ---")
    # # For case-insensitive search, one would typically convert both to lower case
    # # For this example, we'll keep it case-sensitive as per the initial request.
    # url7 = "https://www.python.org"
    # string7 = "Python"
    # res7 = validate_url_and_check_string(url7, string7)
    # print(f"URL: {url7}, String: '{string7}'\nResult: {res7}\n")
