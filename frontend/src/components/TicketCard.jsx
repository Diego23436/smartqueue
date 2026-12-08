import StatusBadge from './StatusBadge.jsx'

const variants = ['waiting', 'almost', 'called', 'served', 'absent', 'cancelled']

export default function TicketCard({ ticketNumber, number, service, status = 'Waiting', counter, estimatedWait, variant, className = '' }) {
  const state = variants.includes(variant ?? status.toLowerCase()) ? (variant ?? status.toLowerCase()) : 'waiting'
  const displayedNumber = ticketNumber ?? number ?? '—'
  return (
    <article className={`sq-ticket sq-ticket--${state} ${className}`.trim()} aria-label={`Ticket ${displayedNumber}`}>
      <div className="sq-ticket__top"><p className="sq-ticket__number">{displayedNumber}</p><StatusBadge status={status} /></div>
      {service && <p className="sq-ticket__service">{service}</p>}
      <div className="sq-ticket__meta">
        {counter && <span>Counter {counter}</span>}
        {estimatedWait && <span>Est. wait {estimatedWait}</span>}
      </div>
    </article>
  )
}
