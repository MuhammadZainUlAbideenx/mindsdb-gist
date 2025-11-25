from fastapi import APIRouter
from app.services.gist_service import GistService
from app.utils.rss_builder import build_rss_feed
from app.models.gist_models import GistCreateRequest

router = APIRouter()
service = GistService()

@router.post("/gists")
async def create_gist(payload: GistCreateRequest):
    return await service.create_gist(payload)

@router.get("/gists/{gist_id}")
async def get_gist(gist_id: str):
    return await service.get_gist(gist_id)

@router.get("/rss")
async def rss_feed():
    gists = await service.list_gists()
    xml = build_rss_feed(gists)
    return xml
