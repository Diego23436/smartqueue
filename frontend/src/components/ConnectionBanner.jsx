export default function ConnectionBanner({ connected = false, message }) {
  const text = message ?? (connected ? 'Connection restored. Queue updates are live.' : 'Connection lost. We’ll reconnect automatically.')
  return <div className={`sq-connection${connected ? ' sq-connection--connected' : ''}`} role="status" aria-live="polite"><span aria-hidden="true">{connected ? '●' : '●'}</span>{text}</div>
}
