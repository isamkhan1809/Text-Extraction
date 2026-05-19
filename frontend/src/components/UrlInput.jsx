import styles from './UrlInput.module.css'

export default function UrlInput({ value, onChange }) {
  return (
    <div className={styles.wrapper}>
      <label className={styles.label} htmlFor="url-input">
        🌐 Web URLs — one per line
      </label>
      <textarea
        id="url-input"
        className={styles.textarea}
        value={value}
        onChange={(e) => onChange(e.target.value)}
        placeholder={'https://example.com/docs\nhttps://another-site.com/page'}
        rows={4}
        spellCheck={false}
      />
    </div>
  )
}
