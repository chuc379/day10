README_RUN.md
1️⃣ Cài PostgreSQL (nếu chưa có)

Tải: https://www.postgresql.org/download/

Port mặc định: 5432

Username mặc định: postgres

Password:123456

2️⃣ Tạo database & user

Mở psql hoặc pgAdmin, chạy:

-- Tạo user mới
CREATE USER auth_user WITH PASSWORD '123456';

-- Tạo database
CREATE DATABASE auth_service;

-- Cấp quyền full cho user mới
GRANT ALL PRIVILEGES ON DATABASE auth_service TO auth_user;

3️⃣ Import schema & dữ liệu
psql -h localhost -p 5432 -U auth_user -d auth_service -f path/to/auth_schema.sql


-h localhost → host

-p 5432 → port PostgreSQL

-U auth_user → user

-d auth_service → database

✅ Sau khi chạy xong, database có schema auth với tables users, roles, refresh_tokens và data mẫu.



5️⃣ Cài dependencies Python
conda create -n auth_env python=3.11 -y
conda activate auth_env

pip install fastapi uvicorn "pydantic[email]" passlib[bcrypt] python-jose sqlalchemy psycopg2-binary

6️⃣ Chạy web FastAPI
uvicorn app.main:app --reload


Mở trình duyệt: http://127.0.0.1:8000/docs

Thử login user admin / 123456 và test POST /auth/create