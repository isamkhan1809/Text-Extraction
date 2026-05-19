import { useState, useCallback } from 'react'
import Header from './components/Header'
import InputPanel from './components/InputPanel'
import ResultsPanel from './components/ResultsPanel'
import Toast from './components/Toast'
import styles from './App.module.css'

export default function App() {
  const [files, setFiles] = useState(new Map())     // filename → File
  const [urls, setUrls] = useState('')
  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState(null)
  const [toast, setToast] = useState(null)

  const showToast = useCallback((msg, type = 'success') => {
    setToast({ msg, type })
    setTimeout(() => setToast(null), 3500)
  }, [])

  const addFiles = useCallback((incoming) => {
    setFiles(prev => {
      const next = new Map(prev)
      incoming.forEach(f => next.set(f.name, f))
      return next
    })
  }, [])

  const removeFile = useCallback((name) => {
    setFiles(prev => {
      const next = new Map(prev)
      next.delete(name)
      return next
    })
  }, [])

  const handleExtract = async () => {
    if (files.size === 0 && !urls.trim()) {
      showToast('Add at least one file or URL.', 'error')
      return
    }

    setLoading(true)
    const form = new FormData()
    files.forEach(f => form.append('files', f))
    form.append('urls', urls)

    try {
      const res = await fetch('/extract', { method: 'POST', body: form })
      if (!res.ok) throw new Error(`Server error ${res.status}`)
      const data = await res.json()
      setResult(data)
      showToast(`Extracted ${data.total_chunks} chunks from ${data.total_sources} source(s)!`)
    } catch (err) {
      showToast(err.message, 'error')
    } finally {
      setLoading(false)
    }
  }

  return (
    <>
      <Header />
      <main className={styles.layout}>
        <InputPanel
          files={files}
          urls={urls}
          loading={loading}
          onAddFiles={addFiles}
          onRemoveFile={removeFile}
          onUrlsChange={setUrls}
          onExtract={handleExtract}
        />
        <ResultsPanel result={result} />
      </main>
      <footer className={styles.footer}>
        TextExtract · Pure text extraction for ML training datasets · Headers, footers &amp; images stripped
      </footer>
      {toast && <Toast msg={toast.msg} type={toast.type} />}
    </>
  )
}
