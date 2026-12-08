export default function Toast({ message, type = 'info', role = 'status', onDismiss }) {
  if (!message) return null
  return <div className={`sq-toast sq-toast--${type}`} role={role}>{message}{onDismiss && <button type="button" onClick={onDismiss} aria-label="Dismiss notification" style={{ marginLeft: 16, color: 'inherit', background: 'transparent', border: 0 }}>×</button>}</div>
}
