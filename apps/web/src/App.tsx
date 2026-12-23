// M0 placeholder shell. The map, filters, weight sliders and site panel land in M5.
export const CANDIDACY_DISCLAIMER =
  'Candidate sites come from land-use codes and do not indicate that a property is for sale or lease. Scores are illustrative, not investment advice.'

function App() {
  return (
    <main>
      <h1>CRE site-selection scorer</h1>
      <p>Explainable scores for candidate commercial and industrial parcels in Tampa Bay, built on free public data.</p>
      <footer>
        <p role="note">{CANDIDACY_DISCLAIMER}</p>
      </footer>
    </main>
  )
}

export default App
