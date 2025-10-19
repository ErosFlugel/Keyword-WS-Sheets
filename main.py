from src.ws_keyword.web_validator import validate_url_and_check_string
from src.sheet.sheet_api import sheet

# Insert here the name of the sheet you want to work with
SHEET_NAME="Keyword-web"

page = input("Ingrese la página: ")
word = input("Ingrese la palabra clave a buscar: ")

#WorksheetSheet
keyword_web_worksheet = sheet.worksheet(SHEET_NAME)

#Página
keyword_web_worksheet.update_cell(2,2, page)

#Palabra clave
keyword_web_worksheet.update_cell(2,3, word)

#Existe
validation_result = validate_url_and_check_string(page, word)
word_found = validation_result["string_found"] if (validation_result["is_valid_url"] and not validation_result["error"]) else validation_result["error"]

print(validation_result)

keyword_web_worksheet.update_cell(2,4, word_found)
