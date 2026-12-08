import assert from 'node:assert/strict'
import { createElement } from 'react'
import { renderToStaticMarkup } from 'react-dom/server'
import { createServer } from 'vite'

const vite = await createServer({ configFile: false, appType: 'custom', logLevel: 'silent', server: { middlewareMode: true }, plugins: [] })
try {
  const load = async (name) => (await vite.ssrLoadModule(`/src/components/${name}.jsx`)).default
  const html = (Component, props = {}) => renderToStaticMarkup(createElement(Component, props))
  const check = (name, run) => {
    run()
    console.log(`PASS ${name}`)
  }
  const Button = await load('Button')
  const StatusBadge = await load('StatusBadge')
  const TicketCard = await load('TicketCard')
  const DataTable = await load('DataTable')
  const Dialog = await load('Dialog')
  const Toast = await load('Toast')
  const EmptyState = await load('EmptyState')
  const Skeleton = await load('Skeleton')
  const ConnectionBanner = await load('ConnectionBanner')
  const VisitorLayout = await load('VisitorLayout')
  const AgentLayout = await load('AgentLayout')
  const AdminLayout = await load('AdminLayout')

  check('Button', () => {
    assert.match(html(Button, { children: 'Save' }), /Save/)
    assert.match(html(Button, { loading: true, children: 'Save' }), /Loading…/)
  })
  check('StatusBadge', () => assert.match(html(StatusBadge, { status: 'Waiting' }), /Waiting/))
  check('TicketCard', () => {
    const markup = html(TicketCard, { ticketNumber: 'A024', service: 'General Consultation', status: 'Called', counter: '2' })
    assert.match(markup, /A024/)
    assert.match(markup, /General Consultation/)
    assert.match(markup, /Counter 2/)
  })
  check('DataTable', () => {
    const markup = html(DataTable, { columns: [{ key: 'ticket', label: 'Ticket' }], rows: [{ ticket: 'A024' }] })
    assert.match(markup, /Ticket/)
    assert.match(markup, /A024/)
  })
  check('Dialog', () => {
    const markup = html(Dialog, { open: true, title: 'Cancel ticket?', children: 'This cannot be undone.' })
    assert.match(markup, /Cancel ticket\?/)
    assert.match(markup, /This cannot be undone\./)
    assert.match(markup, /Confirm/)
  })
  check('Toast', () => assert.match(html(Toast, { message: 'Ticket saved' }), /Ticket saved/))
  check('EmptyState', () => {
    const markup = html(EmptyState, { title: 'No tickets', description: 'Join a queue to begin.' })
    assert.match(markup, /No tickets/)
    assert.match(markup, /Join a queue to begin\./)
  })
  check('Skeleton', () => assert.equal((html(Skeleton, { lines: 2 }).match(/sq-skeleton/g) ?? []).length, 2))
  check('ConnectionBanner', () => assert.match(html(ConnectionBanner), /Connection lost/))
  check('VisitorLayout', () => {
    const markup = html(VisitorLayout, { officeName: 'Central Office', children: 'Join queue' })
    assert.match(markup, /Central Office/)
    assert.match(markup, /Join queue/)
  })
  check('AgentLayout', () => {
    const markup = html(AgentLayout, { title: 'Counter 2', userName: 'Mina', children: 'Next ticket' })
    assert.match(markup, /Counter 2/)
    assert.match(markup, /Mina/)
    assert.match(markup, /Next ticket/)
  })
  check('AdminLayout', () => {
    const markup = html(AdminLayout, { children: 'Overview' })
    for (const label of ['Today', 'Services', 'Counters', 'Agents', 'QR code', 'Overview']) assert.match(markup, new RegExp(label))
  })
} finally {
  await vite.close()
}
