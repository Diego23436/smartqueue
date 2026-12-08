export default function Skeleton({ width = '100%', height = '1rem', lines = 1, className = '', ...props }) {
  return <span className={className} aria-hidden="true" {...props}>{Array.from({ length: lines }, (_, index) => <span key={index} className="sq-skeleton" style={{ display: 'block', width: index === lines - 1 ? width : '100%', height, marginBottom: index < lines - 1 ? 8 : 0 }} />)}</span>
}
