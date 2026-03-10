from pydantic import BaseModel
from typing import Optional


class ImagePair(BaseModel):
    """Model representing a pair of original and edited images for compliance."""
    original_url: str
    edited_url: str
    compliance_id: str


class Property(BaseModel):
    """Model representing a property listing."""
    id: Optional[str] = None
    address: str
    city: Optional[str] = None
    state: Optional[str] = None
    zip_code: Optional[str] = None
    price: Optional[float] = None
    status: str = "active"
