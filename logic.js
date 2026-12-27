const i = data.findIndex(row => row.month === v.end)
const n = Number(v.span)
const labels = Object.fromEntries(configs.find(c => c[0] === 'measure')[2])
const notes = {
  project_units: 'All projects marked FINISHED contribute declared units plus villas, including non-residential units.',
  housing_cue: 'Include a whole project if it declares villas or its description contains a housing term. Commercial units may remain.',
  narrow_cue: 'Apply the housing test and drop whole projects mentioning uses such as shops, hotels or offices. This also drops homes in mixed projects.',
  villas: 'Count the declared villa field only. Villas already contribute to the all-project figure.',
  no_cancel: 'Drop all finished projects with a cancellation date on file. The register does not explain the sequence of status changes.'
}
function compare(span, field) {
  const prev = i - (v.base === 'year' ? 12 : span)
  function total(at) {
    let sum = 0
    for (let j = 0; j < span; j += 3) sum += data[at-j][field]
    return sum
  }
  const units = total(i), before = total(prev), delta = units - before
  return [span + 'm · ' + labels[field], f(units,0), f(before,0), f(delta,0),
          before ? pct(100 * delta / before) : 'n/a']
}
const chosen = compare(n, v.measure)
const prev = i - (v.base === 'year' ? 12 : n)
const range = at => {
  const end = data[at].month, [y,m] = end.split('-').map(Number)
  return new Date(Date.UTC(y,m-n,1)).toISOString().slice(0,7) + ' – ' + end
}
const table = [n,...[3,6,12].filter(t => t !== n)].flatMap(t =>
    [v.measure,...Object.keys(labels).filter(k => k !== v.measure)].map(k => compare(t,k)))
view([[labels[v.measure] + ' · ' + n + ' months',chosen[1]],
      [v.base === 'year' ? 'One year ago' : 'Previous '+n+' months',chosen[2]],['Change',chosen[4]]],
     range(i) + ' versus ' + range(prev) + '. ' + notes[v.measure] +
     ' Each row ends in ' + v.end + ' and compares with ' +
     (v.base === 'year' ? 'the same months a year earlier.' : 'the immediately preceding window of equal length.') +
     ' Rows overlap. Do not add them. A zero baseline gives no percentage change.',
     ['Window · measure','Units','Comparison','Difference','Change'],table,chosen[0])
