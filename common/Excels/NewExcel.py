import os.path
import openpyxl


class Reader:
    
    
    def __init__(self):
        self.workbook = None
        self.worksheet = None
        self.rows = 0
        self.current_row = 0
        
    def open_excel(self, file_path):
        if not os.path.isfile(file_path):
            print(f"File {file_path} does not exist.")
            return
        
        openpyxl.Workbook.encoding = 'utf-8'
        self.workbook = openpyxl.load_workbook(filename = file_path)
        self.worksheet = self.workbook[self.workbook.sheetnames[0]]
        self.rows = self.worksheet.max_row
        self.current_row = 0
        return
    
    def get_sheets(self):
        sheets = self.workbook.sheetnames
        return sheets
        
    def set_sheet(self, sheet_name):
        
        self.worksheet = self.workbook[sheet_name]
        self.rows = self.worksheet.max_row
        self.current_row = 0
        return
        
    def readline(self):
        lines = []
        for row in self.worksheet.rows:
            line = []
            for cell in row:
                if cell.value is None:
                    line.append("")
                else:
                    line.append(str(cell.value))
            lines.append(line)
        return lines
        
        
        