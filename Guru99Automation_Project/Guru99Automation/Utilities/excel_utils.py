from pathlib import Path
from openpyxl import load_workbook


class ExcelUtils:
    @staticmethod
    def get_login_credentials():
        """Read the single valid login row from TestData/TestData.xlsx."""
        project_root = Path(__file__).resolve().parents[1]
        excel_path = project_root / "TestData" / "TestData.xlsx"

        if not excel_path.exists():
            raise FileNotFoundError(f"Test data file not found: {excel_path}")

        workbook = load_workbook(excel_path, data_only=True)
        try:
            sheet = workbook.active
            username = sheet["A2"].value
            password = sheet["B2"].value

            if not username or not password:
                raise ValueError(
                    "Login credentials are missing. Enter your generated Guru99 "
                    "UserID in cell A2 and Password in cell B2 of TestData.xlsx."
                )

            return str(username).strip(), str(password).strip()
        finally:
            workbook.close()
