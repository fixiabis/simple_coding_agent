# Simple coding agent

## 前置準備

請確保已安裝 uv，接著執行以下指令：

```bash
# 建立虛擬環境
uv venv

# 安裝相關依賴和設定
uv sync

# 啟用紀錄，可以參考: https://ai.pydantic.dev/logfire/
logfile auth
```

接著，建立 `.env` 檔案，放入你的 OPENAI_API_KEY：

```
OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

## 執行
```
python main.py
```
