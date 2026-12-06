FROM node:22-bookworm-slim
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci --ignore-scripts
COPY app.js data.json ./
USER node
EXPOSE 9999
CMD ["node", "app.js"]
