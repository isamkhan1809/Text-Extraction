import DropZone from './DropZone'
import FileList from './FileList'
import UrlInput from './UrlInput'
import styles from './InputPanel.module.css'

export default function InputPanel({
  files, urls, loading,
  onAddFiles, onRemoveFile, onUrlsChange, onExtract,
}) {
  return (
    <div className={styles.card}>
      <p className={styles.sectionLabel}>📁 Upload Files</p>

      <DropZone onAddFiles={onAddFiles} />

      {files.size > 0 && (
        <FileList files={files} onRemove={onRemoveFile} />
      )}

      <UrlInput value={urls} onChange={onUrlsChange} />

      <button
        className={styles.extractBtn}
        onClick={onExtract}
        disabled={loading}
      >
        {loading
          ? <><span className={styles.spinner} />Extracting…</>
          : '⚡ Extract Text'
        }
      </button>
    </div>
  )
}
