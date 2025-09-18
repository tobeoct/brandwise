# AI-Powered Brand-Intelligent Content Generation Platform - MVP Requirements

## Project Overview
Create a marketing automation platform that captures company brand guidelines through interactive onboarding, then uses OpenAI assistants to generate consistently on-brand content with iterative refinement capabilities.

## Core Features for MVP

### 1. Interactive Brand Onboarding System
- Multi-step wizard interface to capture:
  - Company name and industry
  - Target audience demographics
  - Brand voice and tone (professional, casual, friendly, authoritative)
  - Key messaging pillars (3-5 core messages)
  - Do's and Don'ts for communication
  - Color preferences and visual style descriptors
  - Content goals (awareness, engagement, conversion, education)
- Save brand profile to database
- Generate comprehensive brand prompt for OpenAI Assistant

### 2. OpenAI Assistant Management
- Automatic assistant creation using captured brand guidelines
- Convert brand profile into structured system prompts
- Store assistant IDs and manage versions
- Prevent duplicate assistant creation
- Handle assistant updates when brand guidelines change

### 3. Content Generation Engine
- Document upload and analysis (PDF, DOCX, TXT)
- Content brief input (goals, target audience, key points, platform)
- AI-powered style selection: Use OpenAI to analyze the content goal and automatically determine the 3 most effective content styles
- Generate 3 AI-recommended style variations based on goal analysis
- Iterative refinement with additional prompts
- Brand compliance checking before output

### 4. Basic Scheduling System
- Simple calendar interface
- Schedule posts for specific dates/times
- Basic post storage and management
- Export functionality for social media platforms

### 5. Performance Tracking Dashboard
- Post performance metrics display
- Basic analytics charts
- Content history and versions
- Simple insights generation

## Technical Requirements

### Backend (Python/FastAPI)
```python
# Core Dependencies
fastapi==0.104.1
sqlalchemy==2.0.21
psycopg2-binary==2.9.7
openai==1.3.0
python-multipart==0.0.6
python-docx==0.8.11
PyPDF2==3.0.1
pydantic==2.4.2
python-jose[cryptography]==3.3.0
passlib[bcrypt]==1.7.4
alembic==1.12.0
uvicorn[standard]==0.24.0
```

### Database Schema
```sql
-- Companies table
CREATE TABLE companies (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    industry VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Brand profiles table
CREATE TABLE brand_profiles (
    id SERIAL PRIMARY KEY,
    company_id INTEGER REFERENCES companies(id),
    target_audience TEXT,
    brand_voice VARCHAR(50),
    messaging_pillars TEXT[], 
    dos_and_donts TEXT,
    visual_style TEXT,
    content_goals TEXT[],
    system_prompt TEXT,
    assistant_id VARCHAR(255),
    version INTEGER DEFAULT 1,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Content generations table  
CREATE TABLE content_generations (
    id SERIAL PRIMARY KEY,
    company_id INTEGER REFERENCES companies(id),
    content_brief TEXT,
    content_goal VARCHAR(100),
    target_platform VARCHAR(50),
    document_context TEXT,
    recommended_styles JSONB,  -- AI-selected styles with reasoning
    generated_variations JSONB,
    selected_content TEXT,
    refinement_prompts TEXT[],
    final_content TEXT,
    scheduled_date TIMESTAMP,
    status VARCHAR(50) DEFAULT 'draft',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Performance metrics table
CREATE TABLE performance_metrics (
    id SERIAL PRIMARY KEY,
    content_id INTEGER REFERENCES content_generations(id),
    platform VARCHAR(50),
    likes INTEGER DEFAULT 0,
    shares INTEGER DEFAULT 0,
    comments INTEGER DEFAULT 0,
    impressions INTEGER DEFAULT 0,
    engagement_rate DECIMAL(5,4),
    posted_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### API Endpoints Structure
```python
# Authentication
POST /auth/register
POST /auth/login

# Brand Management
POST /companies
GET /companies/{company_id}
PUT /companies/{company_id}/brand-profile
GET /companies/{company_id}/brand-profile

# Content Generation
POST /companies/{company_id}/content/analyze-goal        # AI style recommendation
POST /companies/{company_id}/content/generate           # Generate with AI-selected styles
POST /companies/{company_id}/content/{content_id}/refine
GET /companies/{company_id}/content
PUT /companies/{company_id}/content/{content_id}/schedule

# Analytics
GET /companies/{company_id}/analytics/dashboard
GET /companies/{company_id}/analytics/content-performance
```

### Frontend (React/Next.js)
```javascript
// Key Components Needed:

// 1. Brand Onboarding Wizard
components/BrandOnboarding/
  - WizardStep.jsx
  - CompanyInfo.jsx  
  - AudienceDefinition.jsx
  - BrandVoice.jsx
  - MessagingPillars.jsx
  - GuidelinesReview.jsx

// 2. Content Generation Interface
components/ContentGeneration/
  - ContentBrief.jsx
  - DocumentUpload.jsx
  - GoalAnalysis.jsx (shows AI-recommended styles)
  - StyleVariations.jsx (displays 3 AI-selected styles with reasoning)
  - ContentRefinement.jsx
  - ContentPreview.jsx

// 3. Scheduling Interface  
components/Scheduling/
  - Calendar.jsx
  - PostScheduler.jsx
  - ScheduledPosts.jsx

// 4. Analytics Dashboard
components/Analytics/
  - Dashboard.jsx
  - PerformanceCharts.jsx
  - ContentHistory.jsx
```

## AI-Powered Style Selection System

### Style Selection Workflow
1. **Goal Analysis**: Parse content goal and context using OpenAI
2. **Style Recommendation**: AI determines 3 optimal content styles for the specific goal
3. **Dynamic Style Generation**: Create content variations using AI-recommended approaches
4. **Style Reasoning**: Provide explanation for why each style was selected

### Style Selection Prompt Template
```text
TASK: Analyze content goal and recommend 3 optimal content styles

CONTENT CONTEXT:
Goal: {content_goal}
Platform: {target_platform}
Audience: {target_audience}
Industry: {company_industry}
Content Type: {content_type}

BRAND PROFILE:
Voice: {brand_voice}
Messaging: {core_messages}

ANALYSIS REQUIRED:
1. Identify the primary objective (awareness, engagement, conversion, education, etc.)
2. Consider platform-specific best practices
3. Account for audience preferences and behavior
4. Align with brand voice and industry norms

OUTPUT FORMAT:
{
  "recommended_styles": [
    {
      "style_name": "Descriptive style name",
      "description": "Brief explanation of approach",
      "reasoning": "Why this style works for the goal",
      "key_characteristics": ["trait1", "trait2", "trait3"]
    }
  ]
}

Recommend exactly 3 distinct styles optimized for achieving the stated goal.
```

### 1. System Prompt Template Structure
```text
BRAND CONTEXT:
Company: {company_name}
Industry: {industry}  
Voice: {brand_voice}
Audience: {target_audience}

MESSAGING FRAMEWORK:
Core Messages: {messaging_pillars}
Communication Guidelines: {dos_and_donts}

CONTENT REQUIREMENTS:
Style: {content_style}
Goals: {content_goals}
Platform: {target_platform}

CONSTRAINTS:
- Always maintain {brand_voice} tone
- Never use: {forbidden_terms}
- Always include: {required_elements}
- Length: {content_length} words
```

### 2. Dynamic Content Generation Prompt Structure
```text
TASK: Generate {content_type} content for {platform} using {selected_style}

BRAND CONTEXT:
Company: {company_name}
Industry: {industry}  
Voice: {brand_voice}
Audience: {target_audience}
Core Messages: {messaging_pillars}

CONTENT REQUIREMENTS:
Brief: {content_brief}
Goal: {content_goal}
Supporting Documents: {document_summary}
Target Outcome: {desired_action}

STYLE APPLICATION: {selected_style}
Characteristics: {style_characteristics}
Approach: {style_description}
Reasoning: {style_reasoning}

OUTPUT FORMAT:
- Headline: [compelling title aligned with {selected_style}]
- Main Content: [content body following {selected_style} approach]  
- Call to Action: [specific CTA optimized for {content_goal}]
- Hashtags: [relevant tags if social media]
- Style Note: [brief note on how {selected_style} serves the {content_goal}]

BRAND CHECK: Ensure content aligns with brand voice while implementing the {selected_style} approach.
```

### 3. Refinement Prompt Template
```text
REFINEMENT REQUEST: {user_feedback}

CURRENT CONTENT:
{existing_content}

MODIFY CONTENT TO:
{specific_improvements}

MAINTAIN:
- Brand voice and tone
- Core messaging alignment
- Platform best practices

OUTPUT: Revised content incorporating requested changes while preserving brand consistency.
```

## Key Technical Considerations

### 1. OpenAI Assistant Management
- Check for existing assistants before creating new ones
- Use company_id + brand_profile_version as unique identifier
- Implement proper error handling for OpenAI API calls
- Store assistant configurations for reproducibility

### 2. Prompt Engineering
- Version control for prompt templates
- A/B testing framework for prompt effectiveness
- Dynamic prompt construction based on context
- Fallback prompts for different scenarios

### 3. Content Processing
- Document parsing with error handling
- Content length validation
- Brand compliance scoring
- Output sanitization and formatting

### 4. Performance & Scalability
- Implement caching for frequently accessed brand profiles
- Queue system for content generation (Celery + Redis)
- Rate limiting for OpenAI API calls
- Database indexing for performance

## Success Metrics for MVP

### Technical Metrics
- Content generation time < 30 seconds
- System uptime > 99%
- API response time < 2 seconds
- Zero data loss during operations

### Business Metrics  
- Brand consistency score > 85% (manual evaluation)
- User onboarding completion rate > 80%
- Content iteration usage rate > 60%
- Time savings vs manual creation > 70%


Prompt Management System Requirements
Implementation Approach
Use a custom prompt management system with YAML templates and a Python prompt manager class. This demonstrates enterprise-level prompt engineering practices and maintains clean separation of concerns.
Required Structure
backend/prompts/
├── templates/
│   ├── style_analysis.yaml
│   ├── content_generation.yaml
│   ├── content_refinement.yaml
│   └── brand_compliance.yaml
├── prompt_manager.py
└── validators.py
Key Features Required

YAML Template Storage: Structured prompt templates with metadata
Variable Validation: Required variables and validation rules
Template Versioning: Version control for prompt templates
Jinja2 Rendering: Dynamic prompt generation with variables
Error Handling: Robust error handling for missing variables/templates
Performance Tracking: Log token usage and response times

NOTE: I would migrate to using langchain for prompt management so build things modularly. Not just for the prompts other features as well. cause i would be moving to agentic later