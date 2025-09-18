# BrandWise - AI-Powered Marketing Automation Platform

A comprehensive AI-powered brand-intelligent marketing automation platform that generates platform-optimized content with intelligent style analysis and content optimization.

## Features

- **Intelligent Content Generation**: AI analyzes goals, recommends optimal styles, and creates platform-specific content
- **Brand Intelligence**: Custom OpenAI assistants trained on your brand voice and guidelines
- **Platform Optimization**: Content tailored for Twitter, LinkedIn, and Facebook
- **Interactive Onboarding**: Multi-step brand profile creation wizard
- **Real-time Content Generation**: Live AI-powered content creation with style analysis
- **Modern Tech Stack**: FastAPI backend, React frontend, PostgreSQL database

## Architecture

### Backend (FastAPI)
- **Database**: PostgreSQL with SQLAlchemy ORM
- **AI Integration**: OpenAI GPT-4 with custom prompt management
- **Prompt System**: YAML-based templates with Jinja2 rendering
- **Caching**: Redis for performance optimization
- **Authentication**: JWT-based user authentication

### Frontend (React/Next.js)
- **UI Framework**: Chakra UI for modern, responsive design
- **State Management**: React hooks with local state
- **Routing**: Next.js file-based routing
- **API Integration**: Axios for backend communication

## Quick Start with Docker

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd brandwise
   ```

2. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env and add your OpenAI API key
   ```

3. **Start the application**
   ```bash
   docker-compose up -d
   ```

4. **Access the application**
   - Frontend: http://localhost:3001
   - Backend API: http://localhost:8001
   - API Documentation: http://localhost:8001/docs

## Manual Development Setup

### Prerequisites
- Python 3.11+
- Node.js 18+
- PostgreSQL
- Redis

### Backend Setup
```bash
cd backend
pip install -r requirements.txt

# Set up environment variables
export OPENAI_API_KEY="your-api-key"
export DATABASE_URL="postgresql://user:password@localhost:5432/brandwise"
export REDIS_URL="redis://localhost:6379"

# Run the server
python simple_main.py
```

### Frontend Setup
```bash
cd frontend
npm install
npm run dev
```

## API Endpoints

### Authentication
- `POST /auth/register` - User registration
- `POST /auth/login` - User login

### Companies
- `POST /api/v1/companies` - Create company
- `GET /api/v1/companies/{id}` - Get company details

### Brand Onboarding
- `POST /api/v1/companies/{id}/brand-onboarding` - Create brand profile

### Content Generation
- `POST /api/v1/companies/{id}/content/analyze-goal` - Phase 1: Analyze content goal
- `POST /api/v1/companies/{id}/content/generate` - Phase 2: Generate platform content

## Project Structure

```
brandwise/
├── backend/                 # FastAPI backend
│   ├── app/
│   │   ├── models/         # Database models
│   │   ├── schemas/        # Pydantic schemas
│   │   └── services/       # Business logic
│   ├── clients/            # External API clients
│   ├── prompts/templates/  # AI prompt templates
│   └── simple_main.py      # Application entry point
├── frontend/               # React frontend
│   ├── pages/             # Next.js pages
│   ├── components/        # React components
│   └── styles/            # CSS styles
└── docker-compose.yml     # Docker configuration
```

## AI Content Generation

### Goal Analysis
- User inputs content goal, brief, and target platform
- AI analyzes the goal and recommends 3 optimal content styles
- Each style includes reasoning and key characteristics

### Content Generation
- User selects preferred style and target platforms
- AI generates platform-optimized content using the selected style
- Output includes optimized content, hashtags, and character counts

## Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `OPENAI_API_KEY` | OpenAI API key for AI integration | Yes |
| `DATABASE_URL` | PostgreSQL connection string | Yes |
| `REDIS_URL` | Redis connection string | Yes |
| `DEBUG` | Enable debug mode | No |
| `SECRET_KEY` | JWT signing key | No |

## Database Schema

The application uses PostgreSQL with the following main tables:
- `users` - User authentication and profiles
- `companies` - Company/brand information
- `brand_profiles` - Brand voice and guidelines
- `content_requests` - Content generation history
- `generated_content` - Generated content storage

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is for educational purposes as part of a capstone project.