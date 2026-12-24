import os

import gspread
from dotenv import load_dotenv


def get_worksheet() -> gspread.Worksheet:
    """Open the first worksheet of the configured spreadsheet."""

    load_dotenv()
    client = gspread.service_account(filename=os.environ["GOOGLE_CREDENTIALS"])
    return client.open_by_key(os.environ["SPREADSHEET_ID"]).sheet1
