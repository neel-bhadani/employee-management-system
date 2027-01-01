const assert = require('node:assert/strict')
const test = require('node:test')
const fs = require('node:fs')
const {selectRows, paginate, statistics} = Function(
  fs.readFileSync('frontend/query.js','utf8') + '\nreturn {selectRows,paginate,statistics}')()
const rows = ['Asha','Leo','Ash'].map((full_name,id) => ({
  id,full_name,department:id?'Sales':'Design',employment_status:id===2?'Inactive':'Active',
  designation:'Artist',employee_code:'EMP-00'+id,email:'user@example.org',phone_number:'1234567',
  salary:[20,3,100][id]
}))
const ids = options => selectRows(rows,{search:'',sort:'id',direction:1,...options}).map(r=>r.id)
test('search',()=>assert.deepEqual(ids({search:'ASH'}),[0,2]))
test('department',()=>assert.deepEqual(ids({department:'Sales'}),[1,2]))
test('status',()=>assert.deepEqual(ids({status:'Active'}),[0,1]))
test('combined',()=>assert.deepEqual(ids({search:'ash',department:'Sales',status:'Inactive'}),[2]))
test('sorting',()=>assert.deepEqual(ids({sort:'salary',direction:-1}),[2,0,1]))
test('pagination',()=>assert.deepEqual(paginate(rows,2,2),[rows[2]]))
test('statistics',()=>assert.deepEqual(statistics(rows),{Employees:3,Active:2,Inactive:1,Departments:2}))
test('decimal salary',()=> {
  const pay = [{...rows[0],salary:10.11},{...rows[1],salary:10.2}]
  assert.equal(selectRows(pay,{search:'',sort:'salary',direction:1})[0].salary,10.11)
})
