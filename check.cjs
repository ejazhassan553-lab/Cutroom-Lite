const html=require('fs').readFileSync('index.html','utf8')
const assert=require('node:assert/strict')
const {parse,convert,encode}=Function(html.split('<script>')[1].split('</script>')[0]+'\nreturn {parse,convert,encode}')()
const sample='WEBVTT\r\n\r\ncue1\r\n00:01.000 --> 00:03.000\r\nیہ ایک چھوٹا ٹیسٹ'
const rows=parse(convert(sample,'Auto',2))
assert.deepEqual(rows,[[1000,2000,'یہ ایک'],[2000,3000,'چھوٹا ٹیسٹ']])
assert.deepEqual(parse(encode(rows,'VTT')),rows)
assert.equal(encode(rows,'TXT'),'یہ ایک\nچھوٹا ٹیسٹ')
assert.equal(parse(convert('hello my friend','TXT',2))[1][1],1200)
assert.throws(()=>parse('00:01.000 --> 00:00.000\nbad'))
for(let n=1;n<70;n++)for(let k=2;k<=6;k++){
 const words=Array.from({length:n},(_,i)=>'word'+i)
 const chunks=parse(convert(words.join(' '),'TXT',k))
 assert.equal(chunks.at(-1)[1],400*n)
 assert.equal(chunks.map(r=>r[2]).join(' '),words.join(' '))
 chunks.forEach(([a,b,s],i)=>{
  assert.equal(a,i?chunks[i-1][1]:0)
  assert(s.split(' ').length<=k)
 })
}
