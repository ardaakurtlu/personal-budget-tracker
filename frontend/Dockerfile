# Build stage
FROM node:22-alpine AS build
RUN apk update && apk upgrade --no-cache busybox
WORKDIR /app

COPY package*.json ./
RUN npm ci

COPY . .
RUN npm run build

# Production stage
FROM nginxinc/nginx-unprivileged:alpine
USER root
RUN apk upgrade --no-cache
USER 101
COPY --from=build /app/dist /usr/share/nginx/html
COPY nginx.conf.template /etc/nginx/templates/default.conf.template
ENV API_URL=http://localhost:8000

EXPOSE 8080
CMD ["nginx", "-g", "daemon off;"]