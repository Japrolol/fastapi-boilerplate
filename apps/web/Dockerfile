FROM node:22-alpine AS builder
WORKDIR /app

COPY package.json ./
COPY tsconfig.json vite.config.ts index.html eslint.config.js components.json ./
COPY src ./src

RUN npm install && npm run build

FROM nginx:1.27-alpine AS runtime
COPY --from=builder /app/dist /usr/share/nginx/html
COPY nginx/nginx.conf /etc/nginx/conf.d/default.conf
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
