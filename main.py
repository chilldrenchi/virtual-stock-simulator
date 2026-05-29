from fastapi import FastAPI
from pydantic import BaseModel
from database import USERS_DB, TRANSACTIONS_DB
import engine

app = FastAPI(title="Virtual Stock Simulator API")

# 定义前端传过来的数据格式（买单请求体）
class TradeRequest(BaseModel):
    username: str
    ticker: str
    quantity: int

@app.get("/api/user/{username}")
def get_user_portfolio(username: str):
    """查询玩家当前的现金和持仓（对应你截图里的 Portfolio 界面数据）"""
    if username in USERS_DB:
        return USERS_DB[username]
    return {"error": "用户不存在"}

@app.post("/api/trade/buy")
def buy_stock_api(request: TradeRequest):
    """接受前端的买入指令，转交给 engine 判定并执行"""
    result = engine.process_buy_order(
        username=request.username,
        ticker=request.ticker,
        quantity=request.quantity
    )
    return result

@app.get("/api/transactions")
def get_all_transactions():
    """查看全服交易历史流"""
    return TRANSACTIONS_DB