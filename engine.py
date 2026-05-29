git add .import yfinance as yf
from database import USERS_DB, TRANSACTIONS_DB
from datetime import datetime

def process_buy_order(username: str, ticker: str, quantity: int):
    """
    手写的核心买入逻辑
    """
    # 1. 验证用户是否存在
    if username not in USERS_DB:
        return {"success": False, "message": "找不到该玩家！"}
        
    # 2. 触发 yfinance 查实时现价
    ticker_upper = ticker.upper()
    try:
        stock = yf.Ticker(ticker_upper)
        current_price = stock.fast_info.last_price
        if current_price is None:
            return {"success": False, "message": f"找不到股票代码: {ticker_upper}"}
    except Exception as e:
        return {"success": False, "message": f"获取股价失败: {str(e)}"}
        
    # 3. 计算总花费
    total_cost = current_price * quantity
    user_data = USERS_DB[username]
    
    # 4. 裁判开始校验：钱够不够？
    if user_data["cash"] < total_cost:
        return {
            "success": False, 
            "message": f"资金不足！需要 ${round(total_cost, 2)}，当前仅剩 ${round(user_data['cash'], 2)}"
        }
        
    # 5. 校验通过，扣减现金
    user_data["cash"] -= total_cost
    
    # 6. 更新持仓
    if ticker_upper in user_data["positions"]:
        user_data["positions"][ticker_upper] += quantity
    else:
        user_data["positions"][ticker_upper] = quantity
        
    # 7. 记录流水
    tx_log = {
        "username": username,
        "ticker": ticker_upper,
        "type": "BUY",
        "quantity": quantity,
        "price": round(current_price, 2),
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    TRANSACTIONS_DB.append(tx_log)
    
    return {
        "success": True,
        "message": f"成功买入 {quantity} 股 {ticker_upper}！",
        "current_cash": round(user_data["cash"], 2),
        "current_positions": user_data["positions"]
    }