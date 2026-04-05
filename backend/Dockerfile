FROM python:3.11-slim

WORKDIR /app

# 先单独拷贝依赖文件，利用层缓存
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 拷贝源码
COPY . .

EXPOSE 8001

CMD ["python", "main.py"]
