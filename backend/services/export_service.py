import io
import csv
from typing import List, Dict
from openpyxl import Workbook


def generate_xlsx(data_rows: List[Dict]) -> io.BytesIO:
    wb = Workbook()
    ws = wb.active
    ws.title = "种植总结"

    if not data_rows:
        ws.append(["暂无数据"])
        output = io.BytesIO()
        wb.save(output)
        output.seek(0)
        return output

    headers = list(data_rows[0].keys())
    ws.append(headers)
    for row in data_rows:
        ws.append([row[h] for h in headers])

    for col in ws.columns:
        max_length = max(len(str(cell.value or "")) for cell in col)
        ws.column_dimensions[col[0].column_letter].width = min(max_length + 4, 30)

    output = io.BytesIO()
    wb.save(output)
    output.seek(0)
    return output


def generate_csv(data_rows: List[Dict]) -> str:
    if not data_rows:
        return "暂无数据"

    output = io.StringIO()
    headers = list(data_rows[0].keys())
    writer = csv.DictWriter(output, fieldnames=headers)
    writer.writeheader()
    for row in data_rows:
        writer.writerow(row)
    return output.getvalue()
