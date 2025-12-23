"""Template external client."""

from app.integrations.base.base_client import BaseExternalClient
from app.integrations.base.client_interface import IExternalClient


class TemplateClient(BaseExternalClient, IExternalClient):
    """Example external client."""

    async def get_resource(self, resource_id: str):
        return await self.get(f"/resource/{resource_id}")

