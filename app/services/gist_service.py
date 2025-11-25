import httpx
import os
from app.models.gist_models import GistCreateRequest

GITHUB_API_URL = "https://api.github.com"
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN", "")


class GistService:

    async def create_gist(self, payload: GistCreateRequest):
        url = f"{GITHUB_API_URL}/gists"
        headers = {"Authorization": f"token {GITHUB_TOKEN}"}

        async with httpx.AsyncClient() as client:
            response = await client.post(url, json=payload.dict(), headers=headers)
            return response.json()

    async def get_gist(self, gist_id: str):
        url = f"{GITHUB_API_URL}/gists/{gist_id}"
        headers = {"Authorization": f"token {GITHUB_TOKEN}"}

        async with httpx.AsyncClient() as client:
            response = await client.get(url, headers=headers)
            return response.json()

    async def list_gists(self):
        url = f"{GITHUB_API_URL}/gists"
        headers = {"Authorization": f"token {GITHUB_TOKEN}"}

        async with httpx.AsyncClient() as client:
            response = await client.get(url, headers=headers)
            return response.json()
