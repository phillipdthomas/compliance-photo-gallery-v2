from fastapi import APIRouter, HTTPException
from app.models.schemas import ImagePair

router = APIRouter()

@router.post("/{property_id}/upload-pair")
async def upload_property_image_pair(property_id: str, image_pair: ImagePair):
    """
    Uploads a pair of original and edited images for a specific property.
    Validates input using the ImagePair schema and returns the compliance_id.
    """
    # In a real application, you would save this to a database here.
    # For now, we just return the compliance_id as requested.
    return {"compliance_id": image_pair.compliance_id}
