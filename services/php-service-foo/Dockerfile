# syntax=docker/dockerfile:1.6
FROM php:8.2-fpm-alpine3.18 AS base

LABEL org.opencontainers.image.title="php-service-foo"
LABEL org.opencontainers.image.description="Sample PHP microservice"
LABEL org.opencontainers.image.version="1.0.0"
LABEL org.opencontainers.image.source="https://gitlab.example.org/monorepo"

RUN addgroup -S app && adduser -S app -G app
WORKDIR /app

COPY composer.json composer.lock ./
RUN apk add --no-cache git libzip-dev unzip \
    && docker-php-ext-install pdo pdo_mysql \
    && curl -sS https://getcomposer.org/installer | php -- --install-dir=/usr/local/bin --filename=composer \
    && composer install --no-interaction --no-progress --prefer-dist

COPY src/ ./src/
COPY public/ ./public/
COPY --from=composer/composer:2.6 /usr/bin/composer /usr/local/bin/composer
RUN chown -R app:app /app

USER app
CMD ["php", "-S", "0.0.0.0:8080", "-t", "public"]
EXPOSE 8080
