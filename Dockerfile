FROM nginx:1.30.8-alpine3.24

LABEL org.opencontainers.image.source="https://github.com/1HazyOne707/github-showcase" \
      org.opencontainers.image.title="GitHub Showcase dashboard" \
      org.opencontainers.image.description="Static GitHub Showcase dashboard served by Nginx"

COPY docs/ /usr/share/nginx/html/

EXPOSE 80

HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
  CMD wget -q -O /dev/null http://127.0.0.1/ || exit 1
