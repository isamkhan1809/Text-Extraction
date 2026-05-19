import styles from './ChunkCard.module.css'

export default function ChunkCard({ chunk }) {
  return (
    <div className={styles.card}>
      <div className={styles.meta}>
        <span className={`${styles.type} ${styles[chunk.type]}`}>
          {chunk.type}
        </span>
        <span className={styles.source} title={chunk.source}>
          {chunk.source}
        </span>
        <span className={styles.chars}>{chunk.text.length} chars</span>
      </div>
      <p className={styles.text}>{chunk.text}</p>
    </div>
  )
}
