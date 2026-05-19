import styles from './Header.module.css'

export default function Header() {
  return (
    <header className={styles.header}>
      <div className={styles.logo}>
        <div className={styles.logoIcon}>⚡</div>
        <span className={styles.logoText}>
          Text<span className={styles.accent}>Extract</span>
        </span>
      </div>
      <div className={styles.badge}>ML Training Data Builder</div>
    </header>
  )
}
