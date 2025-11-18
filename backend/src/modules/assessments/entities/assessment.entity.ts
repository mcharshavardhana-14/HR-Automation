import { Entity, Column } from 'typeorm';
import { BaseEntity } from '@/common/entities/base.entity';

export enum AssessmentType {
  TECHNICAL = 'technical',
  COGNITIVE = 'cognitive',
  PERSONALITY = 'personality',
  SKILL_TEST = 'skill_test',
  CODING_CHALLENGE = 'coding_challenge',
  VIDEO_INTERVIEW = 'video_interview',
  CASE_STUDY = 'case_study',
}

export enum AssessmentStatus {
  NOT_STARTED = 'not_started',
  IN_PROGRESS = 'in_progress',
  COMPLETED = 'completed',
  EXPIRED = 'expired',
  GRADED = 'graded',
}

@Entity('assessments')
export class Assessment extends BaseEntity {
  @Column({ name: 'application_id' })
  applicationId: string;

  @Column({ name: 'job_id' })
  jobId: string;

  @Column({ name: 'candidate_id' })
  candidateId: string;

  @Column({
    type: 'enum',
    enum: AssessmentType,
  })
  type: AssessmentType;

  @Column({
    type: 'enum',
    enum: AssessmentStatus,
    default: AssessmentStatus.NOT_STARTED,
  })
  status: AssessmentStatus;

  @Column()
  title: string;

  @Column({ type: 'text', nullable: true })
  description: string;

  @Column({ type: 'text', nullable: true })
  instructions: string;

  // Assessment Content
  @Column({ type: 'jsonb', nullable: true })
  questions: Array<{
    id: string;
    type: 'multiple_choice' | 'coding' | 'essay' | 'video' | 'file_upload';
    question: string;
    options?: string[];
    correctAnswer?: any;
    points?: number;
    timeLimit?: number; // in seconds
  }>;

  // Candidate Responses
  @Column({ type: 'jsonb', nullable: true })
  responses: Array<{
    questionId: string;
    answer: any;
    timeSpent?: number; // in seconds
    submittedAt?: Date;
  }>;

  // Scoring
  @Column({ type: 'decimal', precision: 5, scale: 2, nullable: true })
  score: number;

  @Column({ type: 'decimal', precision: 5, scale: 2, nullable: true, name: 'max_score' })
  maxScore: number;

  @Column({ type: 'decimal', precision: 5, scale: 2, nullable: true, name: 'passing_score' })
  passingScore: number;

  @Column({ default: false })
  passed: boolean;

  // Timing
  @Column({ type: 'int', nullable: true, name: 'time_limit_minutes' })
  timeLimitMinutes: number;

  @Column({ type: 'timestamp', nullable: true, name: 'started_at' })
  startedAt: Date;

  @Column({ type: 'timestamp', nullable: true, name: 'completed_at' })
  completedAt: Date;

  @Column({ type: 'timestamp', nullable: true, name: 'expires_at' })
  expiresAt: Date;

  // Grading
  @Column({ default: false, name: 'auto_graded' })
  autoGraded: boolean;

  @Column({ type: 'timestamp', nullable: true, name: 'graded_at' })
  gradedAt: Date;

  @Column({ nullable: true, name: 'graded_by' })
  gradedBy: string; // userId

  @Column({ type: 'text', nullable: true, name: 'grader_notes' })
  graderNotes: string;

  // External Integration (HackerRank, Codility, etc.)
  @Column({ nullable: true, name: 'external_provider' })
  externalProvider: string;

  @Column({ nullable: true, name: 'external_assessment_id' })
  externalAssessmentId: string;

  @Column({ nullable: true, name: 'external_url' })
  externalUrl: string;

  // Video Assessment
  @Column({ type: 'jsonb', nullable: true, name: 'video_responses' })
  videoResponses: Array<{
    questionId: string;
    videoUrl: string;
    transcription?: string;
    duration?: number;
    uploadedAt: Date;
  }>;

  // Coding Challenge
  @Column({ type: 'jsonb', nullable: true, name: 'coding_submission' })
  codingSubmission: {
    language?: string;
    code?: string;
    testsPassed?: number;
    totalTests?: number;
    executionTime?: number;
    memoryUsage?: number;
    submittedAt?: Date;
  };

  // Feedback
  @Column({ type: 'text', nullable: true })
  feedback: string;

  @Column({ default: false, name: 'feedback_shared' })
  feedbackShared: boolean;

  // Metadata
  @Column({ type: 'jsonb', nullable: true })
  metadata: Record<string, any>;
}
