export default function VisitorLayout({ officeName = 'SmartQueue', logo, children }) {
  return <div className="sq-layout"><header className="sq-visitor-header"><div className="sq-office-brand"><span className="sq-brand-logo">{logo ?? officeName.slice(0, 1).toUpperCase()}</span>{officeName}</div></header><main>{children}</main></div>
}
