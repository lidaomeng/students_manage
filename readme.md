# 学生信息管理系统

## 技术栈

| 层次 | 技术 |
|------|------|
| 前端 | Vue 3 + TypeScript + Element Plus + Pinia + Vue Router + Vite |
| 后端 | Python 3.11 + FastAPI + SQLAlchemy 2 |
| 数据库 | MySQL 8.0 |
| 认证 | JWT（Bearer Token） |

## 项目结构

```
students_manage/
├── backend/          # FastAPI 后端
│   ├── app/
│   │   ├── models/   # SQLAlchemy ORM 模型
│   │   ├── routers/  # 路由（auth / students）
│   │   ├── schemas/  # Pydantic 校验模型
│   │   └── utils/    # JWT 工具
│   ├── main.py
│   └── requirements.txt
├── frontend/         # Vue3 前端
│   └── src/
│       ├── api/      # Axios 请求封装
│       ├── router/   # Vue Router
│       ├── stores/   # Pinia 状态
│       ├── types/    # TypeScript 类型
│       └── views/    # 页面组件
├── db/
│   └── schema.sql    # 数据库建表脚本
└── prd/              # 产品需求文档
```

## 快速启动

### 1. 初始化数据库

```bash
mysql -u root -p < db/schema.sql
```

### 2. 启动后端

```bash
cd backend
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

pip install -r requirements.txt
cp .env.example .env        # 填写 DB_PASSWORD 和 SECRET_KEY
python main.py
```

后端启动后访问：
- API 文档：http://localhost:8001/api/docs
- 健康检查：http://localhost:8001/

### 3. 启动前端

```bash
cd frontend
npm install
npm run dev
```

前端访问：http://localhost:5173

## API 接口

| 方法 | 路径 | 说明 |
|------|------|------|
| POST | `/api/v1/auth/register` | 用户注册 |
| POST | `/api/v1/auth/login` | 用户登录 |
| GET  | `/api/v1/students` | 学生列表（分页+筛选） |
| POST | `/api/v1/students` | 新增学生 |
| GET  | `/api/v1/students/{id}` | 学生详情 |
| PUT  | `/api/v1/students/{id}` | 更新学生 |
| DELETE | `/api/v1/students/{id}` | 删除学生 |

> 学生相关接口均需在请求头中携带 `Authorization: Bearer <token>`

## 功能说明

- **注册/登录**：支持用户名或邮箱登录，JWT 有效期 24 小时
- **学生列表**：分页展示，支持姓名、学号、专业、年级、状态多维度筛选
- **CRUD**：新增、编辑（部分更新）、删除，学号全局唯一校验
- **字段**：学号、姓名、性别、出生日期、手机号、邮箱、班级、专业、年级、入学日期、状态、家庭地址
