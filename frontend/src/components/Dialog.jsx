import Button from './Button.jsx'

export default function Dialog({ open = false, title = 'Please confirm', children, confirmLabel = 'Confirm', cancelLabel = 'Cancel', onConfirm, onCancel, danger = false }) {
  if (!open) return null
  return (
    <div className="sq-dialog-backdrop">
      <section className="sq-dialog" role="alertdialog" aria-modal="true" aria-labelledby="sq-dialog-title">
        <h2 id="sq-dialog-title">{title}</h2>
        <p>{children}</p>
        <div className="sq-dialog__actions">
          <Button variant="secondary" onClick={onCancel}>{cancelLabel}</Button>
          <Button variant={danger ? 'danger' : 'primary'} onClick={onConfirm}>{confirmLabel}</Button>
        </div>
      </section>
    </div>
  )
}
