export default function AgentLayout({ title = 'Agent workspace', userName = 'Agent', children }) {
  return <div className="sq-layout"><header className="sq-agent-header"><span className="sq-agent-title">{title}</span><span className="sq-agent-user">{userName}</span></header><main>{children}</main></div>
}
