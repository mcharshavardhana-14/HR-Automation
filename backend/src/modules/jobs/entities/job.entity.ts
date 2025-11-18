import { Entity, Column, ManyToOne, JoinColumn, OneToMany } from 'typeorm';
import { BaseEntity } from '@/common/entities/base.entity';
import { Organization } from '../../organizations/entities/organization.entity';
import { Application } from '../../applications/entities/application.entity';

export enum JobStatus {
  DRAFT = 'draft',
  ACTIVE = 'active',
  PAUSED = 'paused',
  CLOSED = 'closed',
  FILLED = 'filled',
}

export enum JobType {
  FULL_TIME = 'full_time',
  PART_TIME = 'part_time',
  CONTRACT = 'contract',
  INTERNSHIP = 'internship',
  TEMPORARY = 'temporary',
}

export enum WorkArrangement {
  REMOTE = 'remote',
  HYBRID = 'hybrid',
  ONSITE = 'onsite',
}

export enum ExperienceLevel {
  ENTRY = 'entry',
  JUNIOR = 'junior',
  MID = 'mid',
  SENIOR = 'senior',
  LEAD = 'lead',
  PRINCIPAL = 'principal',
  EXECUTIVE = 'executive',
}

@Entity('jobs')
export class Job extends BaseEntity {
  @Column({ name: 'organization_id' })
  organizationId: string;

  @ManyToOne(() => Organization, (organization) => organization.jobs)
  @JoinColumn({ name: 'organization_id' })
  organization: Organization;

  @Column()
  title: string;

  @Column({ type: 'text' })
  description: string;

  @Column({ type: 'text', nullable: true })
  responsibilities: string;

  @Column({ type: 'text', nullable: true })
  qualifications: string;

  @Column({
    type: 'enum',
    enum: JobStatus,
    default: JobStatus.DRAFT,
  })
  status: JobStatus;

  @Column({
    type: 'enum',
    enum: JobType,
    default: JobType.FULL_TIME,
    name: 'job_type',
  })
  jobType: JobType;

  @Column({
    type: 'enum',
    enum: WorkArrangement,
    default: WorkArrangement.ONSITE,
    name: 'work_arrangement',
  })
  workArrangement: WorkArrangement;

  @Column({
    type: 'enum',
    enum: ExperienceLevel,
    name: 'experience_level',
  })
  experienceLevel: ExperienceLevel;

  @Column({ nullable: true })
  department: string;

  @Column({ nullable: true })
  location: string;

  @Column({ type: 'jsonb', nullable: true, name: 'location_details' })
  locationDetails: {
    city?: string;
    state?: string;
    country?: string;
    remote?: boolean;
  };

  // Compensation
  @Column({ type: 'decimal', precision: 12, scale: 2, nullable: true, name: 'salary_min' })
  salaryMin: number;

  @Column({ type: 'decimal', precision: 12, scale: 2, nullable: true, name: 'salary_max' })
  salaryMax: number;

  @Column({ nullable: true, name: 'salary_currency' })
  salaryCurrency: string;

  @Column({ nullable: true, name: 'salary_period' })
  salaryPeriod: string; // hourly, monthly, yearly

  // Skills and Requirements
  @Column({ type: 'jsonb', name: 'required_skills' })
  requiredSkills: Array<{
    name: string;
    level?: string; // beginner, intermediate, advanced, expert
    yearsRequired?: number;
  }>;

  @Column({ type: 'jsonb', nullable: true, name: 'nice_to_have_skills' })
  niceToHaveSkills: Array<{
    name: string;
    level?: string;
  }>;

  @Column({ type: 'int', nullable: true, name: 'years_of_experience_min' })
  yearsOfExperienceMin: number;

  @Column({ type: 'int', nullable: true, name: 'years_of_experience_max' })
  yearsOfExperienceMax: number;

  @Column({ type: 'jsonb', nullable: true, name: 'education_requirements' })
  educationRequirements: Array<{
    degree: string; // Bachelor's, Master's, PhD, etc.
    field?: string;
    required: boolean;
  }>;

  // AI Screening Configuration
  @Column({ type: 'jsonb', nullable: true, name: 'ai_screening_config' })
  aiScreeningConfig: {
    enabled: boolean;
    minimumScore?: number;
    autoRejectBelow?: number;
    scoringWeights?: {
      skillMatch?: number;
      experienceRelevance?: number;
      educationFit?: number;
      careerTrajectory?: number;
      culturalAlignment?: number;
      achievementImpact?: number;
    };
    knockoutQuestions?: Array<{
      question: string;
      correctAnswer: string;
      weight: number;
    }>;
  };

  // Screening Questions
  @Column({ type: 'jsonb', nullable: true, name: 'screening_questions' })
  screeningQuestions: Array<{
    question: string;
    type: 'text' | 'boolean' | 'multiple_choice' | 'number';
    required: boolean;
    options?: string[];
  }>;

  // Pipeline Configuration
  @Column({ type: 'jsonb', nullable: true, name: 'pipeline_stages' })
  pipelineStages: Array<{
    name: string;
    order: number;
    automated: boolean;
  }>;

  // Benefits
  @Column({ type: 'simple-array', nullable: true })
  benefits: string[];

  // Application Settings
  @Column({ default: true, name: 'accepts_applications' })
  acceptsApplications: boolean;

  @Column({ type: 'timestamp', nullable: true, name: 'application_deadline' })
  applicationDeadline: Date;

  @Column({ type: 'int', nullable: true, name: 'openings_count' })
  openingsCount: number;

  // Hiring Team
  @Column({ type: 'jsonb', nullable: true, name: 'hiring_team' })
  hiringTeam: Array<{
    userId: string;
    role: string; // hiring_manager, recruiter, interviewer
  }>;

  // Metadata
  @Column({ default: 0, name: 'views_count' })
  viewsCount: number;

  @Column({ default: 0, name: 'applications_count' })
  applicationsCount: number;

  @Column({ type: 'timestamp', nullable: true, name: 'published_at' })
  publishedAt: Date;

  @Column({ type: 'timestamp', nullable: true, name: 'closed_at' })
  closedAt: Date;

  // Relationships
  @OneToMany(() => Application, (application) => application.job)
  applications: Application[];
}
