# AI-Powered HR Automation Platform

A comprehensive, multi-tenant SaaS platform for intelligent recruitment and candidate management.

## 🚀 Features

### Multi-Tenant Architecture
- Isolated workspaces for multiple organizations
- Custom branding per organization
- Scalable microservices infrastructure

### AI-Powered Screening
- Automated resume parsing and analysis
- Intelligent candidate scoring and ranking
- Skill extraction and matching
- Bias detection and mitigation
- Red flag identification

### Comprehensive Dashboards
- **Super Admin**: Platform management and analytics
- **Organization Admin**: HR management and configuration
- **Recruiter/HR Manager**: Day-to-day recruitment
- **Hiring Manager**: Department-level decisions
- **Interviewer**: Interview management and feedback
- **Candidate**: Unified application tracking

### Advanced Workflows
- Multi-stage recruitment pipeline
- Collaborative hiring decisions
- Automated communications
- Interview scheduling
- Assessment management
- Offer management

### Analytics & Compliance
- Real-time recruitment metrics
- AI performance tracking
- GDPR/CCPA compliance
- Bias detection and reporting
- Audit trails

## 🏗️ Architecture

```
hr-automation/
├── backend/              # NestJS API server
├── ai-service/          # Python AI/ML service
├── frontend/            # Next.js web application
├── shared/              # Shared types and utilities
├── database/            # Database migrations and seeds
└── infrastructure/      # Docker, K8s configs
```

## 🛠️ Technology Stack

### Backend
- **Framework**: NestJS (Node.js + TypeScript)
- **Database**: PostgreSQL 15+
- **Cache**: Redis
- **Queue**: Bull (Redis-based)
- **Storage**: S3-compatible (AWS S3 / MinIO)
- **Auth**: JWT + Passport

### AI Service
- **Framework**: FastAPI (Python)
- **ML/NLP**:
  - spaCy for NLP
  - OpenAI GPT-4 for advanced analysis
  - scikit-learn for scoring algorithms
  - PyPDF2, python-docx for document parsing
- **Vector DB**: Pinecone/Weaviate for semantic search

### Frontend
- **Framework**: Next.js 14+ (React 18+)
- **Language**: TypeScript
- **Styling**: Tailwind CSS + shadcn/ui
- **State Management**: Zustand + React Query
- **Forms**: React Hook Form + Zod
- **Charts**: Recharts / Chart.js

### Infrastructure
- **Containerization**: Docker + Docker Compose
- **Orchestration**: Kubernetes (production)
- **CI/CD**: GitHub Actions
- **Monitoring**: Prometheus + Grafana
- **Logging**: ELK Stack

## 🚦 Getting Started

### Prerequisites
- Node.js 18+ and npm/yarn
- Python 3.11+
- Docker and Docker Compose
- PostgreSQL 15+
- Redis 7+

### Quick Start

1. **Clone the repository**
```bash
git clone <repository-url>
cd HR-Automation
```

2. **Set up environment variables**
```bash
cp .env.example .env
# Edit .env with your configuration
```

3. **Start with Docker Compose**
```bash
docker-compose up -d
```

4. **Run database migrations**
```bash
cd backend
npm run migration:run
```

5. **Seed initial data**
```bash
npm run seed
```

6. **Access the application**
- Frontend: http://localhost:3000
- Backend API: http://localhost:4000
- AI Service: http://localhost:8000
- API Docs: http://localhost:4000/api/docs

### Development Setup

#### Backend
```bash
cd backend
npm install
npm run start:dev
```

#### AI Service
```bash
cd ai-service
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

#### Frontend
```bash
cd frontend
npm install
npm run dev
```

## 📊 Database Schema

The platform uses a multi-tenant PostgreSQL schema with row-level security:

- **organizations**: Tenant isolation
- **users**: All user types with role-based access
- **job_postings**: Job descriptions and requirements
- **candidates**: Candidate profiles and resumes
- **applications**: Job applications with AI scores
- **interviews**: Interview scheduling and feedback
- **assessments**: Pre-screening assessments
- **pipeline_stages**: Customizable hiring stages

## 🤖 AI Engine

### Resume Parsing Pipeline
1. **Document Processing**: Extract text from PDF/DOCX
2. **Entity Recognition**: Identify skills, experience, education
3. **Normalization**: Standardize job titles, companies
4. **Matching**: Calculate relevance scores
5. **Red Flag Detection**: Identify potential concerns

### Scoring Algorithm
```
Overall Score (0-100) =
  (Skill Match × 35%) +
  (Experience Relevance × 25%) +
  (Education Fit × 15%) +
  (Career Trajectory × 10%) +
  (Cultural Alignment × 10%) +
  (Achievement Impact × 5%)
```

### Bias Mitigation
- Anonymization options
- Demographic-blind scoring
- Regular fairness audits
- Diverse training data

## 🔒 Security

- End-to-end encryption
- Row-level security (RLS) in PostgreSQL
- JWT-based authentication
- Role-based access control (RBAC)
- Rate limiting and DDoS protection
- Regular security audits
- SOC 2 Type II compliance

## 🧪 Testing

```bash
# Backend tests
cd backend
npm run test
npm run test:e2e
npm run test:cov

# AI service tests
cd ai-service
pytest
pytest --cov

# Frontend tests
cd frontend
npm run test
npm run test:e2e
```

## 📈 Monitoring & Observability

- **Metrics**: Prometheus + Grafana dashboards
- **Logs**: Centralized logging with ELK
- **Tracing**: OpenTelemetry + Jaeger
- **Alerts**: PagerDuty integration
- **Uptime**: StatusPage for public status

## 🌍 Deployment

### Production Deployment
```bash
# Build images
docker-compose -f docker-compose.prod.yml build

# Deploy to Kubernetes
kubectl apply -f infrastructure/k8s/

# Or use Helm
helm install hr-automation ./infrastructure/helm
```

### Environment Variables
See `.env.example` for all required configuration options.

## 📝 API Documentation

- **REST API**: http://localhost:4000/api/docs (Swagger)
- **GraphQL**: http://localhost:4000/graphql (Playground)
- **AI Service**: http://localhost:8000/docs (FastAPI docs)

## 🤝 Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidelines.

## 📄 License

This project is licensed under the MIT License - see [LICENSE](LICENSE) file.

## 📞 Support

- Documentation: https://docs.hr-automation.com
- Email: support@hr-automation.com
- Slack: https://hr-automation.slack.com

## 🗺️ Roadmap

### Phase 1 (Current)
- [x] Multi-tenant architecture
- [x] AI resume parsing
- [x] Basic dashboards
- [ ] Core recruitment pipeline

### Phase 2
- [ ] Advanced analytics
- [ ] Video interview analysis
- [ ] Mobile app
- [ ] Third-party integrations (ATS, HRIS)

### Phase 3
- [ ] Advanced AI features (candidate recommendations)
- [ ] White-label options
- [ ] Enterprise SSO
- [ ] Custom workflow builder

---

**Built with ❤️ for modern HR teams**
