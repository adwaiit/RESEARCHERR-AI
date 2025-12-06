import { useState } from 'react'
const [input, setInput] = useState('')
const [summary, setSummary] = useState('')
const [audioUrl, setAudioUrl] = useState(null)
const [loading, setLoading] = useState(false)


async function handleProcess(){
setLoading(true)
setSummary('')
setAudioUrl(null)


try{
const res = await processText(input)
setSummary(res.summary)
if(res.audioBase64){
const blob = b64toBlob(res.audioBase64, 'audio/mp3')
setAudioUrl(URL.createObjectURL(blob))
}
}catch(err){
console.error(err)
alert('Error processing text — check backend logs')
}finally{
setLoading(false)
}
}


function b64toBlob(b64Data, contentType=''){
const byteCharacters = atob(b64Data)
const byteArrays = []
const sliceSize = 512
for(let offset=0; offset<byteCharacters.length; offset+=sliceSize){
const slice = byteCharacters.slice(offset, offset+sliceSize)
const byteNumbers = new Array(slice.length)
for(let i=0;i<slice.length;i++) byteNumbers[i]=slice.charCodeAt(i)
const byteArray = new Uint8Array(byteNumbers)
byteArrays.push(byteArray)
}
return new Blob(byteArrays, { type: contentType })
}


return (
<div className="container">
<div className="card">
<h1>TextGen → Summarize → TTS</h1>
<TextInputBox value={input} onChange={setInput} />
<div style={{display:'flex', gap:12}}>
<button onClick={handleProcess} disabled={loading || !input}> {loading ? 'Processing...' : 'Run'}</button>
</div>


{summary && <SummaryBox text={summary} />}
{audioUrl && <AudioPlayer src={audioUrl} />}
</div>
</div>
)
