# SmartQueue Frontend

The SmartQueue frontend is a React application built with Vite. It provides interfaces for visitors, agents, administrators, and queue displays.

## Technologies

- React
- Vite
- React Router
- Vitest
- React Testing Library
- ESLint
- Prettier

## Project Structure

- `src/pages/visitor/` - Visitor pages
- `src/pages/agent/` - Agent pages
- `src/pages/admin/` - Administration pages
- `src/pages/display/` - Queue display page
- `src/components/` - Shared components
- `src/hooks/` - Custom React hooks
- `src/lib/` - Shared utilities
- `tests/` - Frontend tests

## Getting Started

Install dependencies:

    npm install

Start the development server:

    npm run dev

## Available Commands

| Command                | Description              |
| ---------------------- | ------------------------ |
| `npm run dev`          | Start development server |
| `npm run build`        | Build for production     |
| `npm run lint`         | Check code quality       |
| `npm run format`       | Format files             |
| `npm run format:check` | Check formatting         |
| `npm test -- --run`    | Run tests                |

## API Proxy

The Vite development server forwards:

- `/api/office` to `http://localhost:5001`
- `/api/ticket` to `http://localhost:5002`

## Continuous Integration

The GitHub Actions workflow is located at `.github/workflows/ci-frontend.yml`.

It runs linting, formatting checks, tests, dependency security checks, and the production build.
