# 模拟数据库，存放在内存中。重启服务器后数据会重置。
# 预设两个玩家，初始资金 100,000 美元

USERS_DB = {
    "haotian": {
        "cash": 100000.00,
        "positions": {}  # 结构示例: {"GOOG": 40, "AAPL": 10}
    },
    "friend_test": {
        "cash": 100000.00,
        "positions": {}
    }
}

TRANSACTIONS_DB = [] # 存放所有的交易流水历史