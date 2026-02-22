import os


from common.Excels import NewExcel
from common.Web import Web
from common.Web.Web import get_attr

def get_reader(file_path = '') -> NewExcel.Reader:
    reader = None
    
    if not os.path.isfile(file_path):
        print(f"File {file_path} does not exist.")
        return reader

    if file_path.endswith('.xlsx'):
        reader = NewExcel.Reader()
        reader.open_excel(file_path)
        return reader
    
    
#调试
if __name__ == "__main__":
    reader = get_reader('./lib/cases/黑盒测试.xlsx')
    sheetname = reader.get_sheets()
    print(sheetname)
    for sheet in sheetname:
        reader.set_sheet(sheet)
        lines = reader.readline()
        print(lines)
        web = Web.Web()
        for line in lines:
            if len (line[0]) > 0 or len(line[1]) > 0:
                continue
            
            #获取动作
            func = get_attr(web, line[3])
            
            #获取参数
            params = line[4:]
            params = params[:len(params) - params.count('')]
            print(f"执行动作：{line[3]}，参数：{params}")
            func(*params)
        web.close()