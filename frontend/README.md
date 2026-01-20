# Crypto Prediction System - Frontend

Vue 3 + TypeScript frontend application for the Crypto Prediction System.

## Features

- **Clean Architecture**: Domain-driven design with clear separation of concerns
- **TypeScript**: Full type safety with strict mode
- **Real-time Updates**: Polling and SSE support for live data
- **Modern UI**: PrimeVue components with dark/light theme support
- **State Management**: Pinia stores with type-safe actions

## Setup

```bash
npm install
```

## Development

```bash
npm run dev
```

## Build

```bash
npm run build
```

## Type Checking

```bash
npm run type-check
```

## Linting

```bash
npm run lint
```

## Testing

```bash
npm run test
```

## Project Structure

```
src/
├── core/              # Core infrastructure (API, errors, logging, validation)
├── domain/            # Domain layer (entities, interfaces, types)
├── application/       # Application layer (use cases, DTOs)
├── infrastructure/    # Infrastructure layer (repositories, services, mappers)
├── presentation/      # Presentation layer (components, stores, views)
└── shared/            # Shared utilities
```

## Environment Variables

Create a `.env` file:

```
VITE_API_BASE_URL=http://localhost:8000
```
