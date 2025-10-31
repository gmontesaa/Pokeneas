import os
import boto3
from flask import current_app
from botocore.exceptions import BotoCoreError, NoCredentialsError, ClientError

def _cfg(key: str):
    """Busca primero en variables de entorno, luego en Flask config."""
    v = os.getenv(key)
    if v:
        return v
    try:
        return current_app.config.get(key)
    except Exception:
        return None


def build_image_url(key: str | None) -> str | None:
    """Genera la URL completa para la imagen del Pokenea."""
    if not key:
        return None

    # 1️⃣ Si hay URL pública configurada (modo bucket público)
    base = _cfg("PUBLIC_URL_BASE")
    if base:
        return f"{base.rstrip('/')}/{key}"

    # 2️⃣ Si no hay URL pública, usar boto3 para generar presigned URL (modo privado)
    bucket = _cfg("S3_BUCKET")
    region = _cfg("AWS_REGION")
    expires = int(_cfg("PRESIGN_EXPIRES") or "3600")

    if not bucket or not region:
        print("[WARN] Falta configuración de AWS_REGION o S3_BUCKET")
        return None

    try:
        client = boto3.client("s3", region_name=region)
        return client.generate_presigned_url(
            "get_object",
            Params={"Bucket": bucket, "Key": key},
            ExpiresIn=expires,
        )
    except (BotoCoreError, NoCredentialsError, ClientError) as e:
        print(f"[ERROR] No se pudo generar URL presignada: {e}")
        return None
