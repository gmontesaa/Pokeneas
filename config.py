import os

class Config:
    # Clave secreta para Flask
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev')

    # --- AWS / S3 CONFIGURACIÓN ---
    # Región donde está tu bucket
    AWS_REGION = os.getenv('AWS_REGION', 'us-east-2')

    # Nombre del bucket
    S3_BUCKET = os.getenv('S3_BUCKET', 'pokenea4908')

    # URL base de acceso público (no necesita credenciales)
    PUBLIC_URL_BASE = os.getenv(
        'PUBLIC_URL_BASE',
        'https://pokenea4908.s3.us-east-2.amazonaws.com'
    )

    # Expiración (solo aplica si usas presigned URLs)
    PRESIGN_EXPIRES = int(os.getenv('PRESIGN_EXPIRES', '3600'))
