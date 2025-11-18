import { Entity, Column, ManyToOne, JoinColumn, OneToMany } from 'typeorm';
import { BaseEntity } from '@/common/entities/base.entity';
import { UserRole } from '@/common/enums/user-role.enum';
import { Organization } from '../../organizations/entities/organization.entity';
import { Application } from '../../applications/entities/application.entity';

@Entity('users')
export class User extends BaseEntity {
  @Column()
  email: string;

  @Column({ nullable: true })
  password: string;

  @Column({ name: 'first_name' })
  firstName: string;

  @Column({ name: 'last_name' })
  lastName: string;

  @Column({ nullable: true, name: 'phone_number' })
  phoneNumber: string;

  @Column({ nullable: true, name: 'profile_picture' })
  profilePicture: string;

  @Column({
    type: 'enum',
    enum: UserRole,
    default: UserRole.CANDIDATE,
  })
  role: UserRole;

  @Column({ default: true, name: 'is_active' })
  isActive: boolean;

  @Column({ default: false, name: 'email_verified' })
  emailVerified: boolean;

  @Column({ nullable: true, name: 'email_verification_token' })
  emailVerificationToken: string;

  @Column({ nullable: true, name: 'password_reset_token' })
  passwordResetToken: string;

  @Column({ type: 'timestamp', nullable: true, name: 'password_reset_expires' })
  passwordResetExpires: Date;

  @Column({ nullable: true, name: 'two_factor_secret' })
  twoFactorSecret: string;

  @Column({ default: false, name: 'two_factor_enabled' })
  twoFactorEnabled: boolean;

  @Column({ type: 'timestamp', nullable: true, name: 'last_login_at' })
  lastLoginAt: Date;

  @Column({ nullable: true, name: 'last_login_ip' })
  lastLoginIp: string;

  // Organization relationship (null for super admin and candidates)
  @Column({ nullable: true, name: 'organization_id' })
  organizationId: string;

  @ManyToOne(() => Organization, (organization) => organization.users, {
    nullable: true,
  })
  @JoinColumn({ name: 'organization_id' })
  organization: Organization;

  // Candidate-specific fields
  @Column({ type: 'jsonb', nullable: true, name: 'candidate_profile' })
  candidateProfile: {
    resumeUrl?: string;
    portfolioUrl?: string;
    linkedinUrl?: string;
    githubUrl?: string;
    skills?: string[];
    experience?: Array<{
      company: string;
      title: string;
      startDate: string;
      endDate?: string;
      description: string;
    }>;
    education?: Array<{
      institution: string;
      degree: string;
      field: string;
      graduationDate: string;
    }>;
    certifications?: Array<{
      name: string;
      issuer: string;
      date: string;
    }>;
  };

  // Preferences
  @Column({ type: 'jsonb', nullable: true })
  preferences: {
    emailNotifications?: boolean;
    smsNotifications?: boolean;
    jobAlerts?: boolean;
    newsletter?: boolean;
    timezone?: string;
    language?: string;
  };

  // Metadata
  @Column({ type: 'jsonb', nullable: true })
  metadata: Record<string, any>;

  // Relationships
  @OneToMany(() => Application, (application) => application.candidate)
  applications: Application[];

  // Virtual fields
  get fullName(): string {
    return `${this.firstName} ${this.lastName}`;
  }
}
