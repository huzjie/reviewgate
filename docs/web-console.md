# Web 控制台

React + Vite + TypeScript 深色主题控制台。

## 启动

```bash
cd web
npm install
npm run dev          # http://localhost:5173
```

开发模式通过 Vite 代理把 `/api` 转发到 `http://localhost:8000`。

## 构建

```bash
npm run build        # 输出到 web/dist/
```

构建产物会被 Dockerfile 打进镜像，由 FastAPI 静态托管（生产部署时配置静态挂载即可）。

## 功能

- 提交 diff 并运行审查（可切换是否用 LLM）
- 展示裁决、评分、文件数、findings 表格
- 展示全部静态规则目录
