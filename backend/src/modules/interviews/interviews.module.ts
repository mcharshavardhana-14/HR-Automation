import { Module } from '@nestjs/common';
import { TypeOrmModule } from '@nestjs/typeorm';
import { Interview } from './entities/interview.entity';

@Module({
  imports: [TypeOrmModule.forFeature([Interview])],
  providers: [],
  controllers: [],
  exports: [TypeOrmModule],
})
export class InterviewsModule {}
