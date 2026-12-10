import os
import uuid
from pathlib import Path

from supabase import create_client

BUCKET_NAME = "careerlens-resumes"


def save_resume_file(contents, original_filename, user_id, content_type=None):
    extension = Path(original_filename).suffix.lower()
    unique_filename = f"{uuid.uuid4().hex}{extension}"

    supabase_url = os.getenv("SUPABASE_URL")
    supabase_key = os.getenv("SUPABASE_SERVICE_ROLE_KEY")

    # Production: Save resume to Supabase Storage
    if supabase_url and supabase_key:
        client = create_client(supabase_url, supabase_key)

        object_path = f"user_{user_id}/{unique_filename}"

        client.storage.from_(BUCKET_NAME).upload(
            path=object_path,
            file=contents,
            file_options={
                "content-type": content_type or "application/octet-stream",
                "upsert": "false"
            }
        )

        return f"supabase://{BUCKET_NAME}/{object_path}"

    # Local development fallback
    upload_dir = Path(__file__).resolve().parent.parent / "uploads"
    upload_dir.mkdir(parents=True, exist_ok=True)

    local_path = upload_dir / f"user_{user_id}_{unique_filename}"
    local_path.write_bytes(contents)

    return str(local_path)