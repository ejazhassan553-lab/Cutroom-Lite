const html=require('fs').readFileSync('index.html','utf8')
const assert=require('node:assert/strict')
const fields={src:{value:html.split('spellcheck=false>')[1].split('</textarea>')[0]},limit:{value:'3'}}
let blob
const document={getElementById:id=>fields[id]??={},createElement:()=>({click(){}})}
const URL={createObjectURL:b=>blob=b}
const setTimeout=()=>{}
eval(html.split('<script>')[1].split('</script>')[0])
assert.match(fields.status.textContent,/5 captions/)
fields.src.value='1\r\n00:00:01,000 --> 00:00:03,000\r\nیہ ایک چھوٹا ٹیسٹ'
fields.split.onclick()
fields.out.value=fields.out.value.replace('ٹیسٹ','test')
fields.save.onclick()
blob.text().then(t=>assert.match(t,/00:00:02,000 --> 00:00:03,000\r\nچھوٹا test/))
fields.src.value='00:00:02,000 --> 00:00:01,000\nbad'
fields.split.onclick()
assert.equal(fields.save.disabled,true)
