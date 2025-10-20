# syntax=docker/dockerfile:1.6
FROM node:20.9.0-alpine3.18 AS build
WORKDIR /app
COPY package.json package-lock.json tsconfig.json vite.config.ts .eslintrc.cjs .prettierrc ./
COPY src ./src
COPY public ./public
RUN npm ci && npm run build

FROM nginx:1.25-alpine
LABEL org.opencontainers.image.title="js-service-bar"
LABEL org.opencontainers.image.description="Sample Vue.js microservice"
LABEL org.opencontainers.image.version="1.0.0"
LABEL org.opencontainers.image.source="https://gitlab.example.org/monorepo"
COPY --from=build /app/dist /usr/share/nginx/html
RUN adduser -D -u 1001 appuser
USER appuser
EXPOSE 8080
CMD ["nginx", "-g", "daemon off;"]
