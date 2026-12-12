from fastapi import FastAPI, status, Body
from fastapi.responses import JSONResponse

app = FastAPI()

@app.post("/api/v1/couriers/login")
async def courier_login(login: str = Body(None), password: str = Body(None)):
    # 1. Проверка: есть ли логин?
    if not login:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={"message": "Login is required"}
        )

    # 2. Проверка: есть ли пароль?
    if not password:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={"message": "Password is required"}
        )

    # 3. ПРОВЕРКА: Неверные данные (та самая причина ошибки!)
    # Если логин "wrong" ИЛИ пароль "wrong" (или любая другая логика проверки)
    if login == "wrong" or password == "wrong":
        return JSONResponse(
            status_code=status.HTTP_401_UNAUTHORIZED,
            content={"message": "Invalid credentials"}
        )

    # 4. Успешный вход (если все проверки пройдены)
    return {
        "id": 1,
        "token": "test_token_123",
        "name": "Test Courier"
    }