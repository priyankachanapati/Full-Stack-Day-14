import { randomBytes } from 'node:crypto'
import { mkdtempSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join } from 'node:path'
import { defineConfig } from '@playwright/test'

// Secrets and the database exist only for this run; workers inherit the values.
process.env.E2E_PASSWORD ??= randomBytes(12).toString('hex')
process.env.E2E_DIR ??= mkdtempSync(join(tmpdir(), 'ticket-e2e-'))
const api = 'http://127.0.0.1:8020'

export default defineConfig({
  testDir: './e2e',
  reporter: [['list']],
  use: { baseURL: 'http://localhost:5174', timezoneId: 'UTC', screenshot: 'only-on-failure' },
  webServer: [
    {
      command:
        'uv run alembic upgrade head && uv run python ../frontend/e2e/prepare_data.py && uv run uvicorn ticket_api.main:app --app-dir src --port 8020 --log-level warning',
      cwd: '../backend',
      url: `${api}/health`,
      reuseExistingServer: false,
      env: {
        DATABASE_URL: `sqlite:///${process.env.E2E_DIR}/e2e.db`,
        JWT_SECRET: randomBytes(36).toString('hex'),
        CORS_ORIGINS: 'http://localhost:5174',
        E2E_PASSWORD: process.env.E2E_PASSWORD,
        PYTHONPATH: 'src',
      },
    },
    {
      command: 'npx vite --port 5174 --strictPort',
      url: 'http://localhost:5174',
      reuseExistingServer: false,
      env: { VITE_API_BASE_URL: api },
    },
  ],
})
