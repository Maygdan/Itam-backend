from fastapi import FastAPI, HTTPException
import httpx

app = FastAPI()

async def validate_and_fix_url(url: str):
    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    try:
        async with httpx.AsyncClient() as client:
            response = await client.head(url, timeout=5.0, allow_redirects=True) # type: ignore
            if not (200 <= response.status_code < 300):
                response = await client.get(url, timeout=5.0, allow_redirects=True) # type: ignore
                if not (200 <= response.status_code < 300):
                    raise HTTPException(status_code=422, detail=f"Ссылка недоступна. Код состояния: {response.status_code}")
    except httpx.RequestError as e:
        raise HTTPException(status_code=422, detail=f"Ошибка при проверке ссылки: {str(e)}")
    except httpx.HTTPStatusError as e:
        raise HTTPException(status_code=422, detail=f"Ошибка HTTP при проверке ссылки: {str(e)}")