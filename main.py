# Hệ thống phát hiện được lỗi khi sai id nhưng chỉ hiện thông báo đơn giản trong khi chương trình vẫn chạy bình thường
# Nhập trạng thái khác ["PENDING", "SHIPPING", "DELIVERED"] nhưng vẫn trả về mã 200 OK
# CHỉ return để hiện thông báo nhưng status hiện thị ở hệ thống luôn là 200 OK

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Literal

app = FastAPI()

orders_db = [
    {"id": 1, "customer_name": "Nguyen Van A", "status": "PENDING"},
    {"id": 2, "customer_name": "Tran Thi B", "status": "SHIPPING"}
]

class StatusUpdate(BaseModel):
    status: Literal["PENDING", "SHIPPING", "DELIVERED"]

@app.get("/orders/{order_id}")
def get_order(order_id: int):
    return next((o for o in orders_db if o["id"] == order_id), None)

@app.put("/orders/{order_id}/status")
def update_order_status(order_id: int, status: StatusUpdate):
    order = next((o for o in orders_db if o["id"] == order_id), None)
    
    raise HTTPException (
        status_code = 404,
        detail = "Not found"
    )