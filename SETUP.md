# HR Automation Platform - Setup Guide

This guide will help you set up and run the HR Automation Platform locally.

## Prerequisites

Before you begin, ensure you have the following installed:

- **Node.js** 18+ and npm 9+
- **Python** 3.11+
- **PostgreSQL** 15+
- **Redis** 7+
- **Docker** and **Docker Compose** (recommended for easy setup)

## Quick Start with Docker Compose (Recommended)

The fastest way to get started is using Docker Compose:

### 1. Clone the Repository

```bash
git clone <repository-url>
cd HR-Automation
```

### 2. Set Up Environment Variables

```bash
# Copy example environment files
cp .env.example .env
cp backend/.env.example backend/.env
cp ai-service/.env.example ai-service/.env
cp frontend/.env.example frontend/.env

# Edit .env files and add your configuration
# IMPORTANT: Add your OpenAI API key in ai-service/.env
```

### 3. Start All Services

```bash
docker-compose up -d
```

This will start:
- PostgreSQL database on port 5432
- Redis on port 6379
- MinIO (S3-compatible storage) on ports 9000 (API) and 9001 (Console)
- Backend API on port 4000
- AI Service on port 8000
- Frontend on port 3000
- Adminer (Database UI) on port 8080

### 4. Initialize the Database

The database will be automatically initialized with the schema from `database/init.sql`.

### 5. Access the Application

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:4000/api
- **API Documentation**: http://localhost:4000/api/docs
- **AI Service**: http://localhost:8000
- **AI Service Docs**: http://localhost:8000/docs
- **MinIO Console**: http://localhost:9001 (minioadmin / minioadmin)
- **Adminer (DB)**: http://localhost:8080

### Default Credentials

**Super Admin**:
- Email: admin@hr-automation.com
- Password: admin123 (⚠️ CHANGE THIS IN PRODUCTION!)

## Manual Setup (Without Docker)

If you prefer to run services individually:

### 1. Database Setup

```bash
# Create database
createdb hr_automation

# Run initialization script
psql -d hr_automation -f database/init.sql
```

### 2. Redis Setup

```bash
# Start Redis server
redis-server
```

### 3. Backend Setup

```bash
cd backend

# Install dependencies
npm install

# Run database migrations
npm run migration:run

# Start development server
npm run start:dev
```

The backend will be available at http://localhost:4000

### 4. AI Service Setup

```bash
cd ai-service

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Download spaCy model
python -m spacy download en_core_web_sm

# Start development server
uvicorn main:app --reload --port 8000
```

The AI service will be available at http://localhost:8000

### 5. Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

The frontend will be available at http://localhost:3000

## Configuration

### Backend Configuration (.env)

```env
# Database
DB_HOST=localhost
DB_PORT=5432
DB_USERNAME=postgres
DB_PASSWORD=postgres
DB_DATABASE=hr_automation

# Redis
REDIS_HOST=localhost
REDIS_PORT=6379

# JWT
JWT_SECRET=your-super-secret-jwt-key
JWT_EXPIRATION=1d

# AI Service
AI_SERVICE_URL=http://localhost:8000
```

### AI Service Configuration (.env)

```env
# OpenAI (required for AI features)
OPENAI_API_KEY=sk-your-openai-api-key
OPENAI_MODEL=gpt-4-turbo-preview

# Database (for direct access if needed)
DB_HOST=localhost
DB_PORT=5432
DB_USER=postgres
DB_PASSWORD=postgres
DB_NAME=hr_automation
```

### Frontend Configuration (.env)

```env
NEXT_PUBLIC_API_URL=http://localhost:4000
NEXT_PUBLIC_WS_URL=ws://localhost:4000
```

## Testing

### Backend Tests

```bash
cd backend
npm run test
npm run test:e2e
npm run test:cov
```

### AI Service Tests

```bash
cd ai-service
pytest
pytest --cov
```

### Frontend Tests

```bash
cd frontend
npm run test
```

## Development Workflow

### 1. Create a New Feature Branch

```bash
git checkout -b feature/your-feature-name
```

### 2. Make Changes

Edit code in your preferred editor. Hot reload is enabled for all services.

### 3. Run Linters

```bash
# Backend
cd backend && npm run lint

# Frontend
cd frontend && npm run lint
```

### 4. Format Code

```bash
# Backend
cd backend && npm run format

# Frontend
cd frontend && npm run format
```

### 5. Commit Changes

```bash
git add .
git commit -m "feat: your feature description"
```

## Database Management

### Create a New Migration

```bash
cd backend
npm run migration:generate -- -n MigrationName
```

### Run Migrations

```bash
npm run migration:run
```

### Revert Last Migration

```bash
npm run migration:revert
```

### Seed Database

```bash
npm run seed
```

## Accessing Services

### MinIO (S3 Storage)

1. Open http://localhost:9001
2. Login with: minioadmin / minioadmin
3. Create a bucket named `hr-automation` if it doesn't exist

### Database Admin (Adminer)

1. Open http://localhost:8080
2. System: PostgreSQL
3. Server: postgres
4. Username: postgres
5. Password: postgres
6. Database: hr_automation

### API Documentation

- **Backend API**: http://localhost:4000/api/docs (Swagger UI)
- **AI Service**: http://localhost:8000/docs (FastAPI auto-docs)

## Troubleshooting

### Port Already in Use

If you get a "port already in use" error:

```bash
# Find process using the port (e.g., 4000)
lsof -i :4000

# Kill the process
kill -9 <PID>
```

### Database Connection Issues

```bash
# Check if PostgreSQL is running
pg_isready

# Restart PostgreSQL
sudo service postgresql restart
```

### Redis Connection Issues

```bash
# Check if Redis is running
redis-cli ping

# Should return: PONG
```

### NPM Install Errors

```bash
# Clear npm cache
npm cache clean --force

# Delete node_modules and reinstall
rm -rf node_modules package-lock.json
npm install
```

### Python Dependencies Issues

```bash
# Upgrade pip
pip install --upgrade pip

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

## Next Steps

1. **Configure OpenAI API Key**: Add your OpenAI API key to `ai-service/.env` to enable AI features
2. **Customize Branding**: Update organization branding in the database or UI
3. **Set Up Email**: Configure SMTP settings in backend/.env for email notifications
4. **Configure Storage**: Set up AWS S3 or use MinIO for file storage
5. **Review Security**: Change default passwords and secrets before deploying

## Production Deployment

For production deployment instructions, see [DEPLOYMENT.md](DEPLOYMENT.md)

## Getting Help

- **Documentation**: See README.md for detailed documentation
- **Issues**: Report issues on GitHub
- **Support**: Contact support@hr-automation.com

## License

This project is licensed under the MIT License - see LICENSE file for details.
