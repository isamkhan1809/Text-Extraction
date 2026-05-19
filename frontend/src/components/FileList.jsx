import styles from './FileList.module.css'

function formatSize(bytes) {
  if (bytes < 1024) return `${bytes} B`
  if (bytes < 1024 * 1024) return `${(bytes / 1024).toFixed(1)} KB`
  return `${(bytes / (1024 * 1024)).toFixed(1)} MB`
}

export default function FileList({ files, onRemove }) {
  return (
    <ul className={styles.list}>
      {[...files.values()].map((file) => {
        const ext = file.name.split('.').pop().toUpperCase()
        return (
          <li key={file.name} className={styles.item}>
            <span className={styles.ext}>{ext}</span>
            <span className={styles.name} title={file.name}>{file.name}</span>
            <span className={styles.size}>{formatSize(file.size)}</span>
            <button
              className={styles.remove}
              onClick={() => onRemove(file.name)}
              aria-label={`Remove ${file.name}`}
            >
              ✕
            </button>
          </li>
        )
      })}
    </ul>
  )
}
