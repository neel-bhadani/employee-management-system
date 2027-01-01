function selectRows(rows, {search, department, status, sort, direction}) {
  const query = search.trim().toLowerCase()
  return rows.filter(r =>
    (!department || r.department === department) &&
    (!status || r.employment_status === status) &&
    [r.full_name, r.email, r.employee_code, r.designation, r.phone_number]
      .some(field => field.toLowerCase().includes(query))
  ).sort((a, b) => direction * (typeof a[sort] === "number"
    ? a[sort] - b[sort]
    : String(a[sort]).localeCompare(String(b[sort]), "en", {numeric:true})))
}

function paginate(rows, page, size = 8) {
  return rows.slice((page - 1) * size, page * size)
}

function statistics(rows) {
  const active = rows.filter(r => r.employment_status === 'Active').length
  return {Employees: rows.length, Active: active, Inactive: rows.length - active,
    Departments: new Set(rows.map(r => r.department)).size}
}
