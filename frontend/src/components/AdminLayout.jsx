const links = [
  { label: 'Today', href: '#today' },
  { label: 'Services', href: '#services' },
  { label: 'Counters', href: '#counters' },
  { label: 'Agents', href: '#agents' },
  { label: 'QR code', href: '#qr-code' },
]

export default function AdminLayout({ active = 'Today', officeName = 'SmartQueue', children }) {
  return (
    <div className="sq-layout sq-admin">
      <aside className="sq-admin-sidebar">
        <p className="sq-admin-brand">{officeName}</p>
        <nav className="sq-admin-nav" aria-label="Admin navigation">
          {links.map(({ label, href }) => <a key={label} href={href} aria-current={active === label ? 'page' : undefined}>{label}</a>)}
        </nav>
      </aside>
      <div className="sq-admin-content"><header className="sq-admin-topbar"><span>{active}</span></header><main>{children}</main></div>
    </div>
  )
}
