export default function Button({ variant = 'primary', loading = false, disabled = false, children, className = '', type = 'button', ...props }) {
  return (
    <button className={`sq-button sq-button--${variant} ${className}`.trim()} type={type} disabled={disabled || loading} aria-busy={loading || undefined} {...props}>
      {loading && <span className="sq-spinner" aria-hidden="true" />}
      {loading ? 'Loading…' : children}
    </button>
  )
}
