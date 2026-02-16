FROM node:25-alpine

WORKDIR /app

# Copy project files
COPY package*.json ./
COPY tsconfig.json ./
COPY src ./src

# Install dependencies
RUN npm ci --only=production && npm run build

# Expose server (if needed for future versions)
EXPOSE 3000

# Set token via environment variable
ENV GITHUB_TOKEN=""

# Run the server
CMD ["npm", "start"]
