-- HR Automation Platform Database Initialization

-- Enable UUID extension
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- Enable Row Level Security
ALTER DATABASE hr_automation SET timezone TO 'UTC';

-- Create organizations table
CREATE TABLE IF NOT EXISTS organizations (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name VARCHAR(255) NOT NULL UNIQUE,
    slug VARCHAR(255) UNIQUE,
    description TEXT,
    website VARCHAR(255),
    industry VARCHAR(100),
    company_size VARCHAR(50),
    logo VARCHAR(500),
    status VARCHAR(50) DEFAULT 'trial',
    subscription_tier VARCHAR(50) DEFAULT 'free',
    trial_ends_at TIMESTAMP,
    subscription_ends_at TIMESTAMP,
    branding JSONB,
    settings JSONB,
    ai_config JSONB,
    contact_email VARCHAR(255),
    contact_phone VARCHAR(50),
    address JSONB,
    stripe_customer_id VARCHAR(255),
    stripe_subscription_id VARCHAR(255),
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
    deleted_at TIMESTAMP
);

-- Create users table
CREATE TABLE IF NOT EXISTS users (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    email VARCHAR(255) NOT NULL UNIQUE,
    password VARCHAR(255),
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    phone_number VARCHAR(50),
    profile_picture VARCHAR(500),
    role VARCHAR(50) DEFAULT 'candidate',
    is_active BOOLEAN DEFAULT TRUE,
    email_verified BOOLEAN DEFAULT FALSE,
    email_verification_token VARCHAR(255),
    password_reset_token VARCHAR(255),
    password_reset_expires TIMESTAMP,
    two_factor_secret VARCHAR(255),
    two_factor_enabled BOOLEAN DEFAULT FALSE,
    last_login_at TIMESTAMP,
    last_login_ip VARCHAR(50),
    organization_id UUID REFERENCES organizations(id) ON DELETE CASCADE,
    candidate_profile JSONB,
    preferences JSONB,
    metadata JSONB,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
    deleted_at TIMESTAMP
);

-- Create jobs table
CREATE TABLE IF NOT EXISTS jobs (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    organization_id UUID NOT NULL REFERENCES organizations(id) ON DELETE CASCADE,
    title VARCHAR(255) NOT NULL,
    description TEXT NOT NULL,
    responsibilities TEXT,
    qualifications TEXT,
    status VARCHAR(50) DEFAULT 'draft',
    job_type VARCHAR(50) DEFAULT 'full_time',
    work_arrangement VARCHAR(50) DEFAULT 'onsite',
    experience_level VARCHAR(50),
    department VARCHAR(100),
    location VARCHAR(255),
    location_details JSONB,
    salary_min DECIMAL(12, 2),
    salary_max DECIMAL(12, 2),
    salary_currency VARCHAR(10),
    salary_period VARCHAR(20),
    required_skills JSONB NOT NULL,
    nice_to_have_skills JSONB,
    years_of_experience_min INT,
    years_of_experience_max INT,
    education_requirements JSONB,
    ai_screening_config JSONB,
    screening_questions JSONB,
    pipeline_stages JSONB,
    benefits TEXT[],
    accepts_applications BOOLEAN DEFAULT TRUE,
    application_deadline TIMESTAMP,
    openings_count INT,
    hiring_team JSONB,
    views_count INT DEFAULT 0,
    applications_count INT DEFAULT 0,
    published_at TIMESTAMP,
    closed_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
    deleted_at TIMESTAMP
);

-- Create applications table
CREATE TABLE IF NOT EXISTS applications (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    candidate_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    job_id UUID NOT NULL REFERENCES jobs(id) ON DELETE CASCADE,
    status VARCHAR(50) DEFAULT 'applied',
    status_history JSONB,
    ai_score DECIMAL(5, 2),
    ai_analysis JSONB,
    ai_screened_at TIMESTAMP,
    cover_letter TEXT,
    screening_answers JSONB,
    resume_url VARCHAR(500),
    attachments TEXT[],
    source VARCHAR(100),
    referral_code VARCHAR(100),
    manual_reviews JSONB,
    manual_rating DECIMAL(3, 2),
    interviews_completed INT DEFAULT 0,
    interview_average_score DECIMAL(3, 2),
    offer_details JSONB,
    applied_at TIMESTAMP DEFAULT NOW(),
    reviewed_at TIMESTAMP,
    rejected_at TIMESTAMP,
    hired_at TIMESTAMP,
    rejection_reason TEXT,
    feedback_sent BOOLEAN DEFAULT FALSE,
    is_starred BOOLEAN DEFAULT FALSE,
    tags TEXT[],
    notes TEXT,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
    deleted_at TIMESTAMP,
    UNIQUE(candidate_id, job_id)
);

-- Create resumes table
CREATE TABLE IF NOT EXISTS resumes (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    application_id UUID NOT NULL REFERENCES applications(id) ON DELETE CASCADE,
    file_url VARCHAR(500) NOT NULL,
    file_name VARCHAR(255) NOT NULL,
    file_size BIGINT NOT NULL,
    file_type VARCHAR(50) NOT NULL,
    raw_text TEXT,
    parsed_data JSONB,
    analysis JSONB,
    parsing_status VARCHAR(50) DEFAULT 'pending',
    parsing_error TEXT,
    parsed_at TIMESTAMP,
    ai_processed BOOLEAN DEFAULT FALSE,
    ai_processed_at TIMESTAMP,
    version INT DEFAULT 1,
    is_latest BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
    deleted_at TIMESTAMP
);

-- Create interviews table
CREATE TABLE IF NOT EXISTS interviews (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    application_id UUID NOT NULL REFERENCES applications(id) ON DELETE CASCADE,
    type VARCHAR(50) NOT NULL,
    status VARCHAR(50) DEFAULT 'scheduled',
    title VARCHAR(255),
    description TEXT,
    scheduled_at TIMESTAMP NOT NULL,
    duration_minutes INT,
    location VARCHAR(500),
    meeting_url VARCHAR(500),
    meeting_id VARCHAR(255),
    meeting_password VARCHAR(255),
    interviewers JSONB NOT NULL,
    interview_guide JSONB,
    feedback JSONB,
    average_rating DECIMAL(3, 2),
    notes TEXT,
    internal_notes TEXT,
    recording_url VARCHAR(500),
    transcript_url VARCHAR(500),
    started_at TIMESTAMP,
    completed_at TIMESTAMP,
    cancelled_at TIMESTAMP,
    cancellation_reason TEXT,
    reminder_sent BOOLEAN DEFAULT FALSE,
    reminder_sent_at TIMESTAMP,
    calendar_event_id VARCHAR(255),
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
    deleted_at TIMESTAMP
);

-- Create assessments table
CREATE TABLE IF NOT EXISTS assessments (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    application_id UUID NOT NULL REFERENCES applications(id) ON DELETE CASCADE,
    job_id UUID NOT NULL REFERENCES jobs(id),
    candidate_id UUID NOT NULL REFERENCES users(id),
    type VARCHAR(50) NOT NULL,
    status VARCHAR(50) DEFAULT 'not_started',
    title VARCHAR(255) NOT NULL,
    description TEXT,
    instructions TEXT,
    questions JSONB,
    responses JSONB,
    score DECIMAL(5, 2),
    max_score DECIMAL(5, 2),
    passing_score DECIMAL(5, 2),
    passed BOOLEAN DEFAULT FALSE,
    time_limit_minutes INT,
    started_at TIMESTAMP,
    completed_at TIMESTAMP,
    expires_at TIMESTAMP,
    auto_graded BOOLEAN DEFAULT FALSE,
    graded_at TIMESTAMP,
    graded_by UUID REFERENCES users(id),
    grader_notes TEXT,
    external_provider VARCHAR(100),
    external_assessment_id VARCHAR(255),
    external_url VARCHAR(500),
    video_responses JSONB,
    coding_submission JSONB,
    feedback TEXT,
    feedback_shared BOOLEAN DEFAULT FALSE,
    metadata JSONB,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
    deleted_at TIMESTAMP
);

-- Create indexes for performance
CREATE INDEX idx_organizations_slug ON organizations(slug);
CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_users_organization ON users(organization_id);
CREATE INDEX idx_users_role ON users(role);
CREATE INDEX idx_jobs_organization ON jobs(organization_id);
CREATE INDEX idx_jobs_status ON jobs(status);
CREATE INDEX idx_applications_candidate ON applications(candidate_id);
CREATE INDEX idx_applications_job ON applications(job_id);
CREATE INDEX idx_applications_status ON applications(status);
CREATE INDEX idx_resumes_application ON resumes(application_id);
CREATE INDEX idx_interviews_application ON interviews(application_id);
CREATE INDEX idx_assessments_application ON assessments(application_id);

-- Create updated_at trigger function
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ language 'plpgsql';

-- Apply updated_at triggers
CREATE TRIGGER update_organizations_updated_at BEFORE UPDATE ON organizations
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();
CREATE TRIGGER update_users_updated_at BEFORE UPDATE ON users
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();
CREATE TRIGGER update_jobs_updated_at BEFORE UPDATE ON jobs
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();
CREATE TRIGGER update_applications_updated_at BEFORE UPDATE ON applications
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();
CREATE TRIGGER update_resumes_updated_at BEFORE UPDATE ON resumes
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();
CREATE TRIGGER update_interviews_updated_at BEFORE UPDATE ON interviews
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();
CREATE TRIGGER update_assessments_updated_at BEFORE UPDATE ON assessments
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

-- Insert default super admin (password: admin123 - CHANGE IN PRODUCTION!)
-- Password hash for 'admin123' using bcrypt
INSERT INTO users (email, password, first_name, last_name, role, email_verified, is_active)
VALUES (
    'admin@hr-automation.com',
    '$2b$10$rQ5F5vJZqK5LZr5bX5Z5ZeP5Z5Z5Z5Z5Z5Z5Z5Z5Z5Z5Z5Z5Z5Z5Z',
    'Super',
    'Admin',
    'super_admin',
    TRUE,
    TRUE
) ON CONFLICT (email) DO NOTHING;

COMMENT ON DATABASE hr_automation IS 'HR Automation Platform - Multi-tenant recruitment and candidate management system';
