from fastapi import FastAPI
import uuid
import httpx
import json

app = FastAPI()


@app.get("/search")
async def search(query: str, language: str = "en", limit: int = 20):
    async with httpx.AsyncClient(timeout=10) as client:
        crawl_args = json.dumps({
            "queries": query,
            "language": language,
            "limit": limit
        })
        response = await client.get("http://localhost:9081/crawl.json", params={
            "spider_name": "text_search",
            "start_requests": True,
            "crawl_args": crawl_args
        })
        response_data = response.json()
        print(response_data)

        res = {
            "id": str(uuid.uuid4()),
            "status": "success",
            "data": response_data['items']
        }
        return res
