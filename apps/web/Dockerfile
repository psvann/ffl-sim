FROM node:20-slim

WORKDIR /app
COPY package.json pnpm-lock.yaml* /app/
RUN corepack enable && corepack prepare pnpm@9.0.0 --activate
RUN pnpm install --frozen-lockfile || pnpm install

COPY . /app

EXPOSE 3000
CMD ["pnpm", "dev", "--host", "0.0.0.0"]
