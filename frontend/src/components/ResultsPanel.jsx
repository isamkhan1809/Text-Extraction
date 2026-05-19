import ChunkCard from './ChunkCard'
import styles from './ResultsPanel.module.css'

export default function ResultsPanel({ result }) {
  if (!result) {
    return (
      <div className={styles.card}>
        <div className={styles.empty}>
          <div className={styles.emptyIcon}>🧠</div>
          <p>Upload files or paste URLs,<br />then click <strong>Extract Text</strong> to build your dataset.</p>
        </div>
      </div>
    )
  }

  const handleDownload = () => {
    const a = document.createElement('a')
    a.href = `/download/${result.job_id}`
    a.download = 'training_data.json'
    a.click()
  }

  return (
    <div className={styles.card}>
      <p className={styles.sectionLabel}>📊 Extraction Results</p>

      <div className={styles.stats}>
        <StatBox value={result.total_chunks}  label="Text Chunks" />
        <StatBox value={result.total_sources} label="Sources" />
        <StatBox value={result.errors.length} label="Errors" accent={result.errors.length > 0} />
      </div>

      <button className={styles.downloadBtn} onClick={handleDownload}>
        ⬇️ Download training_data.json
      </button>

      <div className={styles.previewHeader}>
        <p className={styles.sectionLabel} style={{ margin: 0 }}>🔍 Preview</p>
        <span className={styles.previewBadge}>{result.total_chunks} chunks</span>
      </div>

      <div className={styles.chunkList}>
        {result.preview.map((chunk, i) => (
          <ChunkCard key={i} chunk={chunk} />
        ))}
      </div>

      {result.errors.length > 0 && (
        <div className={styles.errorPanel}>
          <p className={styles.errorTitle}>⚠️ Errors encountered</p>
          <ul className={styles.errorList}>
            {result.errors.map((e, i) => <li key={i}>{e}</li>)}
          </ul>
        </div>
      )}
    </div>
  )
}

function StatBox({ value, label, accent }) {
  return (
    <div className={styles.statBox}>
      <div className={`${styles.statValue} ${accent ? styles.statAccentError : ''}`}>
        {value}
      </div>
      <div className={styles.statLabel}>{label}</div>
    </div>
  )
}
