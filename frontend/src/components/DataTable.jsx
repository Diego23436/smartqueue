export default function DataTable({ columns, rows = [], getRowKey, emptyMessage = 'No records to show.' }) {
  return (
    <div className="sq-table-wrap">
      <table className="sq-table">
        <thead><tr>{columns.map((column) => <th key={column.key} scope="col">{column.label}</th>)}</tr></thead>
        <tbody>
          {rows.length ? rows.map((row, index) => (
            <tr key={getRowKey ? getRowKey(row) : row.id ?? index}>
              {columns.map((column) => <td key={column.key}>{column.render ? column.render(row[column.key], row) : row[column.key]}</td>)}
            </tr>
          )) : <tr><td colSpan={columns.length}>{emptyMessage}</td></tr>}
        </tbody>
      </table>
    </div>
  )
}
