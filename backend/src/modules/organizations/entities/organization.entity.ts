import { Entity, Column, OneToMany } from 'typeorm';
import { BaseEntity } from '@/common/entities/base.entity';
import { User } from '../../users/entities/user.entity';
import { Job } from '../../jobs/entities/job.entity';

export enum OrganizationStatus {
  ACTIVE = 'active',
  SUSPENDED = 'suspended',
  TRIAL = 'trial',
  INACTIVE = 'inactive',
}

export enum SubscriptionTier {
  FREE = 'free',
  STARTER = 'starter',
  PROFESSIONAL = 'professional',
  ENTERPRISE = 'enterprise',
}

@Entity('organizations')
export class Organization extends BaseEntity {
  @Column({ unique: true })
  name: string;

  @Column({ unique: true, nullable: true })
  slug: string;

  @Column({ type: 'text', nullable: true })
  description: string;

  @Column({ nullable: true })
  website: string;

  @Column({ nullable: true })
  industry: string;

  @Column({ nullable: true, name: 'company_size' })
  companySize: string;

  @Column({ nullable: true })
  logo: string;

  @Column({
    type: 'enum',
    enum: OrganizationStatus,
    default: OrganizationStatus.TRIAL,
  })
  status: OrganizationStatus;

  @Column({
    type: 'enum',
    enum: SubscriptionTier,
    default: SubscriptionTier.FREE,
    name: 'subscription_tier',
  })
  subscriptionTier: SubscriptionTier;

  @Column({ type: 'timestamp', nullable: true, name: 'trial_ends_at' })
  trialEndsAt: Date;

  @Column({ type: 'timestamp', nullable: true, name: 'subscription_ends_at' })
  subscriptionEndsAt: Date;

  // Branding
  @Column({ type: 'jsonb', nullable: true, name: 'branding' })
  branding: {
    primaryColor?: string;
    secondaryColor?: string;
    logoUrl?: string;
    faviconUrl?: string;
  };

  // Settings
  @Column({ type: 'jsonb', nullable: true })
  settings: {
    enableAiScreening?: boolean;
    enableVideoInterviews?: boolean;
    enableAssessments?: boolean;
    emailNotifications?: boolean;
    twoFactorAuth?: boolean;
    dataRetentionDays?: number;
  };

  // AI Configuration
  @Column({ type: 'jsonb', nullable: true, name: 'ai_config' })
  aiConfig: {
    scoringWeights?: {
      skillMatch: number;
      experienceRelevance: number;
      educationFit: number;
      careerTrajectory: number;
      culturalAlignment: number;
      achievementImpact: number;
    };
    minimumScore?: number;
    autoRejectThreshold?: number;
    biasDetectionEnabled?: boolean;
  };

  // Contact Information
  @Column({ nullable: true, name: 'contact_email' })
  contactEmail: string;

  @Column({ nullable: true, name: 'contact_phone' })
  contactPhone: string;

  @Column({ type: 'jsonb', nullable: true })
  address: {
    street?: string;
    city?: string;
    state?: string;
    country?: string;
    postalCode?: string;
  };

  // Billing
  @Column({ nullable: true, name: 'stripe_customer_id' })
  stripeCustomerId: string;

  @Column({ nullable: true, name: 'stripe_subscription_id' })
  stripeSubscriptionId: string;

  // Relationships
  @OneToMany(() => User, (user) => user.organization)
  users: User[];

  @OneToMany(() => Job, (job) => job.organization)
  jobs: Job[];
}
