# FastAPI Register Login Me

Luồng chính:

1. `POST /auth/register`
2. `POST /auth/login`
3. Lấy `access_token`
4. Gọi `GET /auth/me` với `Authorization: Bearer <access_token>`

## Cài đặt

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Tạo database MySQL:

```sql
CREATE DATABASE student_auth CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

Copy `.env.example` thành `.env` và sửa thông tin MySQL.

## Chạy

```bash
uvicorn main:app --reload
```

Mở Swagger:

`http://127.0.0.1:8000/docs`

## Test

Đăng ký:

```json
{
  "email": "student01@gmail.com",
  "password": "Rikkei@123",
  "full_name": "Nguyễn Văn An"
}
```

Đăng nhập:

```json
{
  "email": "student01@gmail.com",
  "password": "Rikkei@123"
}
```

Sau khi nhận token, chọn Authorize trong Swagger và nhập:

`Bearer <access_token>`

Sau đó gọi `/auth/me`.
