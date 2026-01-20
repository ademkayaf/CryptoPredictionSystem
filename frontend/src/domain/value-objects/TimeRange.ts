export class TimeRange {
  constructor(
    public readonly start: Date,
    public readonly end: Date
  ) {
    if (start >= end) {
      throw new Error('Start date must be before end date')
    }
  }

  contains(date: Date): boolean {
    return date >= this.start && date <= this.end
  }

  durationInDays(): number {
    const diff = this.end.getTime() - this.start.getTime()
    return Math.ceil(diff / (1000 * 60 * 60 * 24))
  }

  durationInHours(): number {
    const diff = this.end.getTime() - this.start.getTime()
    return Math.ceil(diff / (1000 * 60 * 60))
  }
}
