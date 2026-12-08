const statuses = ['Open', 'Closed', 'Active', 'Disabled', 'Waiting', 'Called', 'Served', 'Absent', 'Cancelled']

export default function StatusBadge({ status }) {
  const known = statuses.find((item) => item.toLowerCase() === String(status).toLowerCase())
  const label = known ?? status
  return <span className={`sq-status sq-status--${String(label).toLowerCase()}`}>{label}</span>
}
