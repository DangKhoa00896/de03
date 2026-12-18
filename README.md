# de03 - Ung dung quan ly User (Flask + MySQL)
Sinh vien: Truong Hoang Dang Khoa - DH52300896

## Chay local (Docker)
docker compose up -d --build
Mo http://localhost:8085  (API: /api/users)

## Chay image tu Docker Hub
docker pull dh52300896/de03:1.0
docker run -d -p 8085:5000 dh52300896/de03:1.0

## Deploy
Push len nhanh main -> GitHub Actions chay test -> goi Render Deploy Hook (secret RENDER_DEPLOY_HOOK) -> Render deploy.
