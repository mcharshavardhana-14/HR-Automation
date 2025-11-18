import { Entity, Column, ManyToOne, JoinColumn } from 'typeorm';
import { BaseEntity } from '@/common/entities/base.entity';
import { Application } from '../../applications/entities/application.entity';

export enum InterviewType {
  PHONE_SCREEN = 'phone_screen',
  VIDEO = 'video',
  ONSITE = 'onsite',
  TECHNICAL = 'technical',
  BEHAVIORAL = 'behavioral',
  HR = 'hr',
  PANEL = 'panel',
  FINAL = 'final',
}

export enum InterviewStatus {
  SCHEDULED = 'scheduled',
  IN_PROGRESS = 'in_progress',
  COMPLETED = 'completed',
  CANCELLED = 'cancelled',
  RESCHEDULED = 'rescheduled',
  NO_SHOW = 'no_show',
}

@Entity('interviews')
export class Interview extends BaseEntity {
  @Column({ name: 'application_id' })
  applicationId: string;

  @ManyToOne(() => Application, (application) => application.interviews)
  @JoinColumn({ name: 'application_id' })
  application: Application;

  @Column({
    type: 'enum',
    enum: InterviewType,
  })
  type: InterviewType;

  @Column({
    type: 'enum',
    enum: InterviewStatus,
    default: InterviewStatus.SCHEDULED,
  })
  status: InterviewStatus;

  @Column({ nullable: true })
  title: string;

  @Column({ type: 'text', nullable: true })
  description: string;

  // Scheduling
  @Column({ type: 'timestamp', name: 'scheduled_at' })
  scheduledAt: Date;

  @Column({ type: 'int', nullable: true, name: 'duration_minutes' })
  durationMinutes: number;

  @Column({ nullable: true })
  location: string;

  @Column({ nullable: true, name: 'meeting_url' })
  meetingUrl: string; // Zoom, Google Meet, etc.

  @Column({ nullable: true, name: 'meeting_id' })
  meetingId: string;

  @Column({ nullable: true, name: 'meeting_password' })
  meetingPassword: string;

  // Interviewers
  @Column({ type: 'jsonb', name: 'interviewers' })
  interviewers: Array<{
    userId: string;
    name: string;
    email: string;
    role: string;
  }>;

  // Interview Guide
  @Column({ type: 'jsonb', nullable: true, name: 'interview_guide' })
  interviewGuide: {
    topics?: string[];
    questions?: Array<{
      question: string;
      category: string;
      expectedAnswer?: string;
    }>;
    competencies?: string[];
  };

  // Feedback and Evaluation
  @Column({ type: 'jsonb', nullable: true })
  feedback: Array<{
    interviewerId: string;
    interviewerName: string;
    overallRating: number; // 1-5
    recommendation: 'strong_hire' | 'hire' | 'maybe' | 'no_hire' | 'strong_no_hire';
    competencyRatings?: Array<{
      competency: string;
      rating: number;
      notes: string;
    }>;
    strengths: string[];
    weaknesses: string[];
    notes: string;
    submittedAt: Date;
  }>;

  @Column({ type: 'decimal', precision: 3, scale: 2, nullable: true, name: 'average_rating' })
  averageRating: number;

  // Notes
  @Column({ type: 'text', nullable: true })
  notes: string;

  @Column({ type: 'text', nullable: true, name: 'internal_notes' })
  internalNotes: string;

  // Recording (if applicable)
  @Column({ nullable: true, name: 'recording_url' })
  recordingUrl: string;

  @Column({ nullable: true, name: 'transcript_url' })
  transcriptUrl: string;

  // Timestamps
  @Column({ type: 'timestamp', nullable: true, name: 'started_at' })
  startedAt: Date;

  @Column({ type: 'timestamp', nullable: true, name: 'completed_at' })
  completedAt: Date;

  @Column({ type: 'timestamp', nullable: true, name: 'cancelled_at' })
  cancelledAt: Date;

  @Column({ type: 'text', nullable: true, name: 'cancellation_reason' })
  cancellationReason: string;

  // Reminders
  @Column({ default: false, name: 'reminder_sent' })
  reminderSent: boolean;

  @Column({ type: 'timestamp', nullable: true, name: 'reminder_sent_at' })
  reminderSentAt: Date;

  // Calendar Integration
  @Column({ nullable: true, name: 'calendar_event_id' })
  calendarEventId: string;
}
