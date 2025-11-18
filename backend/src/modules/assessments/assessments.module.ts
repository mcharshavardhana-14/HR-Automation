import { Module } from '@nestjs/common';
import { TypeOrmModule } from '@nestjs/typeorm';
import { Assessment } from './entities/assessment.entity';

@Module({
  imports: [TypeOrmModule.forFeature([Assessment])],
  providers: [],
  controllers: [],
  exports: [TypeOrmModule],
})
export class AssessmentsModule {}
