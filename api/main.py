import os
import requests
from fastapi import FastAPI, BackgroundTasks

app = FastAPI()

ACCOUNTS = [
    {"n": "FPI_SX5ITWK", "p": "COREX_MASRY_IVUY4TQLI"},
    {"n": "FPI_SXTZNVU", "p": "COREX_MASRY_FBNYWHNLW"},
    {"n": "FPI_SXCPS9D", "p": "COREX_MASRY_WV6CHRCO4"},
    {"n": "FPI_SXDUYM3", "p": "COREX_MASRY_QGCKP8QNQ"},
    {"n": "FPI_SXWD4JM", "p": "COREX_MASRY_FO9WQNAZT"},
    {"n": "FPI_SXE1PHS", "p": "COREX_MASRY_CLTTD3ESE"},
    {"n": "FPI_SXKYLIQ", "p": "COREX_MASRY_QQ8ZANZPM"},
    {"n": "FPI_SX5DVK3", "p": "COREX_MASRY_SIMIWL6UB"},
    {"n": "FPI_SX8XGD8", "p": "COREX_MASRY_OMGERRYND"},
    {"n": "FPI_SXSWAXM", "p": "COREX_MASRY_PZ8QWHCL0"}
]

def bot_attack_logic(team_code, user, pwd):
    try:
        login_url = "https://freefire.api.garena.com/v1/login"
        res = requests.post(login_url, json={"username": user, "password": pwd}, timeout=10)
        token = res.json().get("access_token")
        if token:
            join_url = "https://freefire.api.garena.com/v1/team/join"
            headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
            payload = {"team_code": str(team_code)}
            for _ in range(5):
                requests.post(join_url, json=payload, headers=headers)
    except:
        pass

@app.get("/api/attack")
async def attack(team_code: str, background_tasks: BackgroundTasks):
    for acc in ACCOUNTS:
        background_tasks.add_task(bot_attack_logic, team_code, acc['n'], acc['p'])
    return {"status": "success", "message": f"Attack launched on {team_code}"}

@app.get("/")
async def root():
    return {"message": "ARCHITECT API IS ACTIVE"}
