import { render, screen } from '@testing-library/react'
import { describe, expect, it } from 'vitest'
import App, { CANDIDACY_DISCLAIMER } from './App'

describe('App', () => {
  it('always shows the candidacy disclaimer', () => {
    render(<App />)
    expect(screen.getByRole('note').textContent).toBe(CANDIDACY_DISCLAIMER)
  })
})
