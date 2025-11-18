import { Module } from '@nestjs/common';
import { ConfigModule, ConfigService } from '@nestjs/config';
import { TypeOrmModule } from '@nestjs/typeorm';
import { BullModule } from '@nestjs/bull';
import { ScheduleModule } from '@nestjs/schedule';
import { EventEmitterModule } from '@nestjs/event-emitter';
import { ThrottlerModule } from '@nestjs/throttler';

// Configuration
import { typeOrmConfig } from './config/typeorm.config';
import { redisConfig } from './config/redis.config';
import { validateEnv } from './config/env.validation';

// Modules
import { AuthModule } from './modules/auth/auth.module';
import { UsersModule } from './modules/users/users.module';
import { OrganizationsModule } from './modules/organizations/organizations.module';
import { JobsModule } from './modules/jobs/jobs.module';
import { CandidatesModule } from './modules/candidates/candidates.module';
import { ApplicationsModule } from './modules/applications/applications.module';
import { ResumesModule } from './modules/resumes/resumes.module';
import { ScreeningModule } from './modules/screening/screening.module';
import { InterviewsModule } from './modules/interviews/interviews.module';
import { AssessmentsModule } from './modules/assessments/assessments.module';
import { PipelineModule } from './modules/pipeline/pipeline.module';
import { AnalyticsModule } from './modules/analytics/analytics.module';
import { NotificationsModule } from './modules/notifications/notifications.module';
import { IntegrationsModule } from './modules/integrations/integrations.module';
import { StorageModule } from './modules/storage/storage.module';

// Common
import { HealthController } from './common/controllers/health.controller';

@Module({
  imports: [
    // Configuration
    ConfigModule.forRoot({
      isGlobal: true,
      envFilePath: ['.env.local', '.env'],
      validate: validateEnv,
    }),

    // Database
    TypeOrmModule.forRootAsync({
      imports: [ConfigModule],
      useFactory: typeOrmConfig,
      inject: [ConfigService],
    }),

    // Queue (Bull with Redis)
    BullModule.forRootAsync({
      imports: [ConfigModule],
      useFactory: redisConfig,
      inject: [ConfigService],
    }),

    // Rate Limiting
    ThrottlerModule.forRootAsync({
      imports: [ConfigModule],
      useFactory: (config: ConfigService) => ({
        ttl: 60, // 1 minute
        limit: config.get('RATE_LIMIT_MAX_REQUESTS') || 100,
      }),
      inject: [ConfigService],
    }),

    // Scheduling
    ScheduleModule.forRoot(),

    // Event Emitter
    EventEmitterModule.forRoot(),

    // Feature Modules
    AuthModule,
    UsersModule,
    OrganizationsModule,
    JobsModule,
    CandidatesModule,
    ApplicationsModule,
    ResumesModule,
    ScreeningModule,
    InterviewsModule,
    AssessmentsModule,
    PipelineModule,
    AnalyticsModule,
    NotificationsModule,
    IntegrationsModule,
    StorageModule,
  ],
  controllers: [HealthController],
})
export class AppModule {}
