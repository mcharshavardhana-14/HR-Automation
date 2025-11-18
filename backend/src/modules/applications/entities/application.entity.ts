import { Entity, Column, ManyToOne, JoinColumn, OneToMany, OneToOne } from 'typeorm';
import { BaseEntity } from '@/common/entities/base.entity';
import { ApplicationStatus } from '@/common/enums/application-status.enum';
import { User } from '../../users/entities/user.entity';
import { Job } from '../../jobs/entities/job.entity';
import { Resume } from '../../resumes/entities/resume.entity';
import { Interview } from '../../interviews/entities/interview.entity';

@Entity('applications')
export class Application extends BaseEntity {
  // Candidate (User)
  @Column({ name: 'candidate_id' })
  candidateId: string;

  @ManyToOne(() => User, (user) => user.applications)
  @JoinColumn({ name: 'candidate_id' })
  candidate: User;

  // Job
  @Column({ name: 'job_id' })
  jobId: string;

  @ManyToOne(() => Job, (job) => job.applications)
  @JoinColumn({ name: 'job_id' })
  job: Job;

  // Status
  @Column({
    type: 'enum',
    enum: ApplicationStatus,
    default: ApplicationStatus.APPLIED,
  })
  status: ApplicationStatus;

  @Column({ type: 'jsonb', nullable: true, name: 'status_history' })
  statusHistory: Array<{
    status: ApplicationStatus;
    changedAt: Date;
    changedBy?: string;
    notes?: string;
  }>;

  // AI Screening Results
  @Column({ type: 'decimal', precision: 5, scale: 2, nullable: true, name: 'ai_score' })
  aiScore: number;

  @Column({ type: 'jsonb', nullable: true, name: 'ai_analysis' })
  aiAnalysis: {
    overallScore: number;
    recommendation: 'strong_proceed' | 'proceed' | 'review' | 'reject';
    confidenceLevel: number;
    breakdown: {
      skillMatch: { score: number; details: any };
      experienceRelevance: { score: number; details: any };
      educationFit: { score: number; details: any };
      careerTrajectory: { score: number; details: any };
      culturalAlignment: { score: number; details: any };
      achievementImpact: { score: number; details: any };
    };
    redFlags?: Array<{
      type: string;
      severity: 'low' | 'medium' | 'high';
      description: string;
    }>;
    strengths?: string[];
    weaknesses?: string[];
    suggestedQuestions?: string[];
  };

  @Column({ type: 'timestamp', nullable: true, name: 'ai_screened_at' })
  aiScreenedAt: Date;

  // Application Details
  @Column({ type: 'text', nullable: true, name: 'cover_letter' })
  coverLetter: string;

  @Column({ type: 'jsonb', nullable: true, name: 'screening_answers' })
  screeningAnswers: Array<{
    questionId: string;
    question: string;
    answer: any;
  }>;

  @Column({ nullable: true, name: 'resume_url' })
  resumeUrl: string;

  @Column({ type: 'simple-array', nullable: true, name: 'attachments' })
  attachments: string[];

  // Source Tracking
  @Column({ nullable: true })
  source: string; // job_board, company_website, referral, linkedin, etc.

  @Column({ nullable: true, name: 'referral_code' })
  referralCode: string;

  // Manual Reviews
  @Column({ type: 'jsonb', nullable: true, name: 'manual_reviews' })
  manualReviews: Array<{
    reviewerId: string;
    reviewerName: string;
    rating: number;
    notes: string;
    reviewedAt: Date;
  }>;

  @Column({ type: 'decimal', precision: 3, scale: 2, nullable: true, name: 'manual_rating' })
  manualRating: number;

  // Interview Data
  @Column({ default: 0, name: 'interviews_completed' })
  interviewsCompleted: number;

  @Column({ type: 'decimal', precision: 3, scale: 2, nullable: true, name: 'interview_average_score' })
  interviewAverageScore: number;

  // Offer Details
  @Column({ type: 'jsonb', nullable: true, name: 'offer_details' })
  offerDetails: {
    salary: number;
    currency: string;
    startDate?: Date;
    benefits?: string[];
    offerSentAt?: Date;
    offerExpires?: Date;
    negotiationNotes?: string;
  };

  // Timeline
  @Column({ type: 'timestamp', name: 'applied_at' })
  appliedAt: Date;

  @Column({ type: 'timestamp', nullable: true, name: 'reviewed_at' })
  reviewedAt: Date;

  @Column({ type: 'timestamp', nullable: true, name: 'rejected_at' })
  rejectedAt: Date;

  @Column({ type: 'timestamp', nullable: true, name: 'hired_at' })
  hiredAt: Date;

  // Rejection Details
  @Column({ type: 'text', nullable: true, name: 'rejection_reason' })
  rejectionReason: string;

  @Column({ default: false, name: 'feedback_sent' })
  feedbackSent: boolean;

  // Flags
  @Column({ default: false, name: 'is_starred' })
  isStarred: boolean;

  @Column({ type: 'simple-array', nullable: true })
  tags: string[];

  @Column({ type: 'text', nullable: true })
  notes: string;

  // Relationships
  @OneToOne(() => Resume, (resume) => resume.application, { nullable: true })
  resume: Resume;

  @OneToMany(() => Interview, (interview) => interview.application)
  interviews: Interview[];
}
