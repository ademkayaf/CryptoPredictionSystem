export class StorageService {
  private storage: Storage

  constructor(useSessionStorage: boolean = false) {
    this.storage = useSessionStorage ? sessionStorage : localStorage
  }

  get<T>(key: string): T | null {
    try {
      const item = this.storage.getItem(key)
      return item ? (JSON.parse(item) as T) : null
    } catch {
      return null
    }
  }

  set<T>(key: string, value: T): void {
    try {
      this.storage.setItem(key, JSON.stringify(value))
    } catch (error) {
      console.error('Failed to set storage item', error)
    }
  }

  remove(key: string): void {
    this.storage.removeItem(key)
  }

  clear(): void {
    this.storage.clear()
  }

  has(key: string): boolean {
    return this.storage.getItem(key) !== null
  }
}
