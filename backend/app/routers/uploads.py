"""Protected local media uploads."""
import uuid
from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from sqlalchemy.orm import Session
from app.config import settings
from app.database import get_db
from app.models import Admin
from app.security import AuthService
from app.services import AuditService

router=APIRouter(prefix="/api/admin/uploads",tags=["media"])
ALLOWED={"image/jpeg":(b"\xff\xd8\xff",".jpg"),"image/png":(b"\x89PNG\r\n\x1a\n",".png"),"image/webp":(b"RIFF",".webp")}

@router.post("")
async def upload_image(file: UploadFile=File(...),admin: Admin=Depends(AuthService.current_admin),db: Session=Depends(get_db)):
    spec=ALLOWED.get(file.content_type or "")
    if not spec: raise HTTPException(415,"Upload JPG, PNG or WebP images only")
    raw=await file.read(5*1024*1024+1)
    if len(raw)>5*1024*1024: raise HTTPException(413,"Image must be 5 MB or smaller")
    if not raw.startswith(spec[0]) or (file.content_type=="image/webp" and raw[8:12]!=b"WEBP"):
        raise HTTPException(415,"The file contents do not match the selected image type")
    name=f"{uuid.uuid4().hex}{spec[1]}"
    if settings.S3_STORAGE_ENABLED:
        import boto3

        client = boto3.client(
            "s3",
            endpoint_url=settings.S3_ENDPOINT_URL,
            region_name=settings.S3_REGION,
            aws_access_key_id=settings.S3_ACCESS_KEY_ID,
            aws_secret_access_key=settings.S3_SECRET_ACCESS_KEY,
        )
        client.put_object(
            Bucket=settings.S3_BUCKET,
            Key=name,
            Body=raw,
            ContentType=file.content_type,
            CacheControl="public, max-age=31536000, immutable",
        )
        url=f"{settings.S3_PUBLIC_BASE_URL}/{name}"
    else:
        (settings.UPLOAD_DIR/name).write_bytes(raw)
        url=f"/uploads/{name}"
    AuditService.record(db,admin,"image_uploaded",name)
    return {"url":url}
