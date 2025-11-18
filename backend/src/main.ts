import { NestFactory } from '@nestjs/core';
import { ValidationPipe, VersioningType } from '@nestjs/common';
import { SwaggerModule, DocumentBuilder } from '@nestjs/swagger';
import { ConfigService } from '@nestjs/config';
import * as compression from 'compression';
import helmet from 'helmet';
import { AppModule } from './app.module';
import { HttpExceptionFilter } from './common/filters/http-exception.filter';
import { TransformInterceptor } from './common/interceptors/transform.interceptor';
import { LoggingInterceptor } from './common/interceptors/logging.interceptor';

async function bootstrap() {
  const app = await NestFactory.create(AppModule, {
    logger: ['error', 'warn', 'log', 'debug', 'verbose'],
  });

  const configService = app.get(ConfigService);

  // Security
  app.use(helmet());
  app.use(compression());

  // CORS
  app.enableCors({
    origin: configService.get('CORS_ORIGINS')?.split(',') || '*',
    credentials: configService.get('CORS_CREDENTIALS') === 'true',
  });

  // API Versioning
  app.enableVersioning({
    type: VersioningType.URI,
    defaultVersion: '1',
  });

  // Global prefix
  app.setGlobalPrefix('api');

  // Global pipes
  app.useGlobalPipes(
    new ValidationPipe({
      whitelist: true,
      forbidNonWhitelisted: true,
      transform: true,
      transformOptions: {
        enableImplicitConversion: true,
      },
    }),
  );

  // Global filters
  app.useGlobalFilters(new HttpExceptionFilter());

  // Global interceptors
  app.useGlobalInterceptors(new LoggingInterceptor(), new TransformInterceptor());

  // Swagger API Documentation
  const config = new DocumentBuilder()
    .setTitle('HR Automation Platform API')
    .setDescription(
      'AI-Powered HR Automation Platform - Comprehensive recruitment and candidate management system',
    )
    .setVersion('1.0')
    .addBearerAuth()
    .addTag('Authentication', 'User authentication and authorization')
    .addTag('Organizations', 'Multi-tenant organization management')
    .addTag('Users', 'User management and profiles')
    .addTag('Jobs', 'Job posting and management')
    .addTag('Candidates', 'Candidate profiles and applications')
    .addTag('Applications', 'Application tracking and management')
    .addTag('Resumes', 'Resume parsing and analysis')
    .addTag('Screening', 'AI-powered candidate screening')
    .addTag('Interviews', 'Interview scheduling and management')
    .addTag('Assessments', 'Pre-screening assessments')
    .addTag('Pipeline', 'Recruitment pipeline management')
    .addTag('Analytics', 'Recruitment analytics and reporting')
    .addTag('Notifications', 'Email and in-app notifications')
    .addTag('Integrations', 'Third-party integrations')
    .addTag('Admin', 'Super admin operations')
    .build();

  const document = SwaggerModule.createDocument(app, config);
  SwaggerModule.setup('api/docs', app, document);

  const port = configService.get('PORT') || 4000;
  await app.listen(port);

  console.log(`
    ╔════════════════════════════════════════════════════════╗
    ║                                                        ║
    ║   🚀 HR Automation Platform API                       ║
    ║                                                        ║
    ║   Server running on: http://localhost:${port}           ║
    ║   API Documentation: http://localhost:${port}/api/docs ║
    ║   Environment: ${configService.get('NODE_ENV')}                  ║
    ║                                                        ║
    ╚════════════════════════════════════════════════════════╝
  `);
}

bootstrap();
