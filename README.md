# Pokeneas (Flask) — Pokedex Paisa

## Endpoints
- `/api/pokenea` → JSON aleatorio: id, nombre, altura, habilidad y `container_id`
- `/pokenea` → Vista con imagen (desde S3) + frase + `container_id`
- `/healthz` → Healthcheck
- `/` → redirige a `/pokenea`

## Variables de entorno
- `PUBLIC_URL_BASE` (recomendado si tus objetos S3 son **públicos**), ej: `https://<bucket>.s3.<region>.amazonaws.com`
- `AWS_REGION`, `S3_BUCKET`, `PRESIGN_EXPIRES` (si usas **presign** con boto3)
- `SECRET_KEY` (opcional)

## Correr local
```bash
python -m venv .venv
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
gunicorn -b 0.0.0.0:8000 wsgi:app
# http://localhost:8000/pokenea
```

## Docker local
```bash
docker build -t pokeneas:local .
docker run --rm -p 8000:8000 ^
  -e PUBLIC_URL_BASE="https://mi-bucket.s3.us-east-1.amazonaws.com" ^
  pokeneas:local
```

## S3
1. Crea bucket en misma región que tus instancias.
2. Sube imágenes con keys como `pokeneas/arepachu.png`.
3. Opción A (público): desactiva **Block Public Access** y usa `PUBLIC_URL_BASE`.
4. Opción B (privado): deja privado y usa `AWS_REGION`, `S3_BUCKET` + credenciales para enlaces presignados.

## CI/CD a DockerHub
1. Crea repo en DockerHub `<usuario>/pokeneas`.
2. En GitHub → Settings → Secrets and variables → Actions:
   - `DOCKERHUB_USERNAME`
   - `DOCKERHUB_TOKEN`
   - (opcional) `IMAGE_NAME` (por defecto `pokeneas`)
3. Push a `main` → se construye y publica `latest`.

## Despliegue en AWS (Docker Swarm)
- 4 instancias (1 líder + 3 managers) con Docker.
```bash
# instalar docker
curl -fsSL https://get.docker.com | sh
sudo usermod -aG docker $USER && newgrp docker
# líder
docker swarm init --advertise-addr <IP_LIDER>
# en cada manager
docker swarm join --token <TOKEN_MANAGER> <IP_LIDER>:2377
# verificar
docker node ls
# crear servicio (10 réplicas)
docker service create --name pokeneas --replicas 10 -p 80:8000   -e PUBLIC_URL_BASE="https://mi-bucket.s3.us-east-1.amazonaws.com"   --with-registry-auth <DOCKERHUB_USERNAME>/pokeneas:latest
# probar
curl http://<IP_LIDER>/api/pokenea
```

## Estructura
```
app/
  __init__.py
  routes.py
  models.py
  s3.py
  templates/pokenea.html
config.py
wsgi.py
requirements.txt
Dockerfile
docker-compose.yml
.github/workflows/docker-image.yml
```
