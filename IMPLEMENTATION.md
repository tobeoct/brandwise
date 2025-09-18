# AI-Powered Brand-Intelligent Marketing Platform - Clean MVP Requirements

## Project Overview
Create a marketing automation platform that captures company brand guidelines through interactive onboarding, uses AI to generate platform-optimized content, and provides real social media posting with analytics.

## Core MVP Features

### 1. Brand Onboarding System
- Interactive multi-step wizard to capture:
  - Company name and industry
  - Target audience demographics  
  - Brand voice (professional, casual, friendly, authoritative, technical)
  - Core messaging (3-5 key messages)
  - Communication guidelines (do's and don'ts)
  - Content goals (awareness, engagement, leads, education)
- Generate comprehensive brand prompt for AI assistant
- Store brand profile in database

### 2. AI Assistant Management
- Automatic OpenAI Assistant creation using brand guidelines
- Convert brand profile into structured system prompts
- Store assistant IDs mapped to companies
- Version control for brand updates

### 3. Smart Content Generation
**Two-Phase AI Process:**
- **Phase 1 - Goal Analysis**: AI analyzes content goal and recommends 3 optimal content styles
- **Phase 2 - Content Creation**: Generate content using AI-recommended styles
- Document upload and analysis for context
- Iterative refinement with additional prompts
- Platform-specific optimization (Twitter, LinkedIn, Facebook)

### 4. Social Media Integration
- Real API integrations for Twitter, LinkedIn, Facebook
- Platform-specific content optimization with AI
- OAuth authentication for social accounts
- Immediate posting and scheduling capabilities
- Cross-platform campaign management

### 5. Analytics & Insights  
- Real-time metrics collection from social platforms
- Cross-platform performance dashboard
- AI-generated insights and recommendations
- Campaign effectiveness tracking

## Technical Architecture

### Backend Stack (Python/FastAPI)
```python
# Core dependencies
fastapi==0.104.1
sqlalchemy==2.0.21
psycopg2-binary==2.9.7
openai==1.3.0
tweepy==4.14.0
linkedin-api==2.0.0
facebook-sdk==3.1.0
python-multipart==0.0.6
python-docx==0.8.11
PyPDF2==3.0.1
pydantic==2.4.2
python-jose[cryptography]==3.3.0
passlib[bcrypt]==1.7.4
alembic==1.12.0
uvicorn[standard]==0.24.0
PyYAML==6.0.1
Jinja2==3.1.2
celery==5.3.4
redis==5.0.1
```

### Database Schema
```sql
-- Companies table
CREATE TABLE companies (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    industry VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Brand profiles table
CREATE TABLE brand_profiles (
    id SERIAL PRIMARY KEY,
    company_id INTEGER REFERENCES companies(id),
    target_audience TEXT,
    brand_voice VARCHAR(50),
    core_messages TEXT[],
    communication_guidelines TEXT,
    content_goals TEXT[],
    assistant_id VARCHAR(255) UNIQUE,
    system_prompt TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Social media accounts
CREATE TABLE social_accounts (
    id SERIAL PRIMARY KEY,
    company_id INTEGER REFERENCES companies(id),
    platform VARCHAR(20) NOT NULL, -- 'twitter', 'linkedin', 'facebook'
    account_name VARCHAR(255),
    access_token TEXT,
    refresh_token TEXT,
    token_expires_at TIMESTAMP,
    is_active BOOLEAN DEFAULT true,
    connected_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Content generations (AI content creation)
CREATE TABLE contents (
    id SERIAL PRIMARY KEY,
    company_id INTEGER REFERENCES companies(id),
    content_brief TEXT NOT NULL,
    content_goal VARCHAR(100),
    document_context TEXT,
    recommended_styles JSONB, -- AI style analysis results
    generated_content JSONB,  -- Platform-optimized content for each platform
    final_selections JSONB,   -- User's selected content per platform
    status VARCHAR(50) DEFAULT 'draft',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Campaigns (actual posting to social media)
CREATE TABLE campaigns (
    id SERIAL PRIMARY KEY,
    company_id INTEGER REFERENCES companies(id),
    content_id INTEGER REFERENCES contents(id),
    campaign_name VARCHAR(255),
    target_platforms TEXT[],
    scheduled_date TIMESTAMP,
    status VARCHAR(50) DEFAULT 'draft', -- 'draft', 'scheduled', 'published', 'failed'
    platform_results JSONB, -- Post IDs, URLs, success/failure per platform
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    published_at TIMESTAMP
);

-- Analytics (aggregated insights)
CREATE TABLE campaign_analytics (
    id SERIAL PRIMARY KEY,
    campaign_id INTEGER REFERENCES campaigns(id),
    total_impressions INTEGER DEFAULT 0,
    total_engagement INTEGER DEFAULT 0,
    total_clicks INTEGER DEFAULT 0,
    engagement_rate DECIMAL(5,4),
    platform_breakdown JSONB, -- Metrics per platform
    ai_insights TEXT,
    collected_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Directory Structure
```
backend/
├── main.py                      # FastAPI app
├── models/                      # SQLAlchemy models
│   ├── __init__.py
│   ├── company.py
│   ├── brand.py
│   ├── content.py
│   └── campaign.py
├── services/
│   ├── __init__.py
│   ├── content_service.py        # AI content generation
│   ├── brand_service.py         # Brand management
│   └── social_service.py        # Social media integrations
├── clients/
│   ├── __init__.py
│   ├── openai.py        # AI content generation
├── integrations/
│   ├── __init__.py
│   ├── base_platform.py         # Abstract social platform
│   ├── twitter_platform.py
│   ├── linkedin_platform.py
│   └── facebook_platform.py
├── prompts/
│   ├── __init__.py
│   ├── prompt_manager.py        # Prompt management system
│   └── templates/
│       ├── style_analysis.yaml
│       ├── twitter_optimization.yaml
│       ├── linkedin_optimization.yaml
│       └── facebook_optimization.yaml
├── api/
│   ├── __init__.py
│   ├── auth.py
│   ├── companies.py
│   ├── content.py
│   ├── campaigns.py
│   └── analytics.py
├── database/
│   ├── __init__.py
│   ├── connection.py
│   └── migrations/
└── requirements.txt

frontend/
├── pages/
│   ├── auth/
│   ├── onboarding/
│   ├── content/
│   ├── campaigns/
│   └── analytics/
├── components/
│   ├── BrandOnboarding/
│   ├── ContentGeneration/
│   ├── CampaignManager/
│   └── Analytics/
├── services/
│   ├── api.js
│   └── auth.js
└── package.json
```

## API Endpoints

### Authentication
```
POST /auth/register
POST /auth/login
POST /auth/logout
```

### Brand Management
```
POST /companies                              # Create company
GET  /companies/{id}                         # Get company
POST /companies/{id}/brand-onboarding        # Complete brand onboarding
GET  /companies/{id}/brand-profile           # Get brand profile
PUT  /companies/{id}/brand-profile           # Update brand profile
```

### Social Media Accounts
```
POST /companies/{id}/social-accounts/connect/{platform}  # OAuth connect
GET  /companies/{id}/social-accounts                     # List accounts
DELETE /companies/{id}/social-accounts/{account_id}      # Disconnect
```

### Content Generation
```
POST /companies/{id}/content/analyze-goal    # AI style recommendation
POST /companies/{id}/content/generate        # Generate platform content
POST /companies/{id}/content/{id}/refine     # Refine content
GET  /companies/{id}/content                 # List content
```

### Campaign Management
```
POST /companies/{id}/campaigns               # Create campaign
POST /companies/{id}/campaigns/{id}/publish  # Publish immediately
POST /companies/{id}/campaigns/{id}/schedule # Schedule for later
GET  /companies/{id}/campaigns               # List campaigns
GET  /companies/{id}/campaigns/{id}/status   # Get campaign status
```

### Analytics
```
GET  /companies/{id}/campaigns/{id}/analytics    # Campaign performance
GET  /companies/{id}/analytics/dashboard         # Overall dashboard
POST /companies/{id}/campaigns/{id}/refresh      # Refresh metrics
```

## Prompt Engineering System

### YAML Template Structure
```yaml
name: "template_name"
version: "1.0"
description: "Template description"
model: "gpt-4"
temperature: 0.7

system_prompt: |
  System instructions for the AI

user_prompt_template: |
  User prompt with {variables}

required_variables:
  - variable1
  - variable2

validation_rules:
  variable1: "min_length: 10"
  variable2: "enum: [option1, option2]"
```

### Key Templates Needed

#### 1. Style Analysis Template
```yaml
name: "style_analysis"
description: "Analyze content goal and recommend optimal styles"

system_prompt: |
  You are an expert content strategist who analyzes marketing goals and recommends 
  the 3 most effective content styles for achieving specific objectives.

user_prompt_template: |
  ANALYZE CONTENT GOAL:
  
  Goal: {content_goal}
  Platform: {target_platform}
  Audience: {target_audience}
  Industry: {industry}
  Brand Voice: {brand_voice}
  
  Recommend exactly 3 content styles optimized for this goal.
  
  OUTPUT (JSON):
  {{
    "recommended_styles": [
      {{
        "style_name": "Style name",
        "description": "How this style works",
        "reasoning": "Why this achieves the goal",
        "characteristics": ["trait1", "trait2"]
      }}
    ]
  }}

required_variables:
  - content_goal
  - target_platform
  - target_audience
  - industry
  - brand_voice
```

#### 2. Platform Optimization Templates
```yaml
name: "twitter_optimization"
description: "Optimize content for Twitter/X"

system_prompt: |
  You are a Twitter/X expert who optimizes content for maximum engagement.
  
  Twitter Characteristics:
  - 280 character limit
  - 2-3 hashtags optimal
  - Conversational tone
  - Visual content preferred

user_prompt_template: |
  OPTIMIZE FOR TWITTER:
  
  Content: {content}
  Style: {selected_style}
  Goal: {content_goal}
  Brand Voice: {brand_voice}
  
  OUTPUT (JSON):
  {{
    "optimized_content": "Tweet text under 280 chars",
    "hashtags": ["#hashtag1", "#hashtag2"],
    "thread": ["Additional tweets if needed"],
    "character_count": 250
  }}
```

## Workflow Implementation

### 1. Brand Onboarding Flow
```
User Registration → Company Creation → Brand Wizard → AI Assistant Creation
```

### 2. Content Generation Flow
```
Content Brief → Goal Analysis → Style Recommendation → Platform Optimization → Review
```

### 3. Campaign Publishing Flow
```
Select Content → Choose Platforms → Schedule/Publish → Monitor Status → Collect Analytics
```

## Environment Variables
```bash
# Database
DATABASE_URL=postgresql://user:password@localhost:5432/marketing_platform

# OpenAI
OPENAI_API_KEY=your_openai_key

# Social Media APIs
TWITTER_BEARER_TOKEN=your_twitter_bearer_token
TWITTER_API_KEY=your_twitter_api_key
TWITTER_API_SECRET=your_twitter_api_secret
LINKEDIN_CLIENT_ID=your_linkedin_client_id
LINKEDIN_CLIENT_SECRET=your_linkedin_client_secret
FACEBOOK_APP_ID=your_facebook_app_id
FACEBOOK_APP_SECRET=your_facebook_app_secret

# Security
SECRET_KEY=your_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Redis (for Celery)
REDIS_URL=redis://localhost:6379
```

## Success Metrics for MVP

### Technical Metrics
- Content generation time < 30 seconds
- Social media posting success rate > 95%
- API response time < 2 seconds
- Zero data loss during operations

### Business Metrics
- Brand consistency in generated content
- Platform-specific optimization quality
- Campaign publishing reliability  
- Analytics data accuracy

This MVP provides a complete, coherent system that demonstrates advanced AI capabilities, real-world social media integration, and professional software engineering practices suitable for a top-tier capstone project.