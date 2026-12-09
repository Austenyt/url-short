from fastapi import APIRouter

links_router = APIRouter(tags=['links'])


@links_router.post('/links')
def create_short_link(url: str) -> str:
    return 'test'

@links_router.get('/links')
def get_long_link(link: str) -> str:
    return 'received'
