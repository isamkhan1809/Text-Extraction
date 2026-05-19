import { useRef, useState } from 'react'
import styles from './DropZone.module.css'

const ACCEPTED = '.pdf,.docx,.pptx,.xlsx,.txt,.md,.html,.htm'

export default function DropZone({ onAddFiles }) {
  const inputRef = useRef(null)
  const [dragging, setDragging] = useState(false)

  const handleDrop = (e) => {
    e.preventDefault()
    setDragging(false)
    onAddFiles([...e.dataTransfer.files])
  }

  const handleChange = (e) => {
    onAddFiles([...e.target.files])
    e.target.value = ''
  }

  return (
    <div
      className={`${styles.zone} ${dragging ? styles.dragging : ''}`}
      onClick={() => inputRef.current?.click()}
      onDragOver={(e) => { e.preventDefault(); setDragging(true) }}
      onDragLeave={() => setDragging(false)}
      onDrop={handleDrop}
    >
      <input
        ref={inputRef}
        type="file"
        multiple
        accept={ACCEPTED}
        className={styles.input}
        onChange={handleChange}
        onClick={(e) => e.stopPropagation()}
      />
      <div className={styles.icon}>📂</div>
      <p className={styles.label}>
        <strong>Click to browse</strong> or drag &amp; drop files here
      </p>
      <p className={styles.types}>PDF · DOCX · PPTX · XLSX · TXT · MD · HTML</p>
    </div>
  )
}
