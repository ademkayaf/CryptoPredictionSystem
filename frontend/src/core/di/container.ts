export class Container {
  private services = new Map<string, () => unknown>()
  private singletons = new Map<string, unknown>()

  register<T>(key: string, factory: () => T, singleton: boolean = false): void {
    if (singleton) {
      this.services.set(key, () => {
        if (!this.singletons.has(key)) {
          this.singletons.set(key, factory())
        }
        return this.singletons.get(key) as T
      })
    } else {
      this.services.set(key, factory as () => unknown)
    }
  }

  resolve<T>(key: string): T {
    const factory = this.services.get(key)
    if (!factory) {
      throw new Error(`Service ${key} not found in container`)
    }
    return factory() as T
  }

  has(key: string): boolean {
    return this.services.has(key)
  }

  clear(): void {
    this.services.clear()
    this.singletons.clear()
  }
}
