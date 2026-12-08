export default function EmptyState({ title = 'Nothing here yet', description, action }) {
  return <section className="sq-empty"><h2>{title}</h2>{description && <p>{description}</p>}{action}</section>
}
