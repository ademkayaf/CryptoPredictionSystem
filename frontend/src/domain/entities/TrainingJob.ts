export type TrainingJobStatus = 'pending' | 'running' | 'completed' | 'failed' | 'cancelled'

export class TrainingJob {
  constructor(
    public readonly jobId: string,
    public readonly status: TrainingJobStatus,
    public readonly modelTypes: string[],
    public readonly progress: number = 0,
    public readonly createdAt: Date = new Date(),
    public readonly startedAt?: Date,
    public readonly completedAt?: Date,
    public readonly error?: string,
    public readonly results?: Record<string, unknown>
  ) {
    this.validate()
  }

  private validate(): void {
    if (this.progress < 0 || this.progress > 100) {
      throw new Error('Progress must be between 0 and 100')
    }
  }

  isRunning(): boolean {
    return this.status === 'running'
  }

  isCompleted(): boolean {
    return this.status === 'completed'
  }

  hasFailed(): boolean {
    return this.status === 'failed'
  }

  isPending(): boolean {
    return this.status === 'pending'
  }
}
