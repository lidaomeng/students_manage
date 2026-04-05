# ── 阶段 1：构建 Vue 应用 ────────────────────────────────────────────────────
FROM node:20-alpine AS builder

WORKDIR /app

COPY package*.json ./
RUN npm ci

COPY . .
RUN npm run build

# ── 阶段 2：Nginx 提供静态文件 ───────────────────────────────────────────────
FROM nginx:1.27-alpine

# 移除默认配置（k8s ConfigMap 会挂载 default.conf）
RUN rm /etc/nginx/conf.d/default.conf

# 复制构建产物
COPY --from=builder /app/dist /usr/share/nginx/html

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
