export async function processText(text){
const resp = await fetch('/api/process', {
method: 'POST',
headers: { 'Content-Type': 'application/json' },
body: JSON.stringify({ text })
})
if(!resp.ok) throw new Error('Server error')
const data = await resp.json()
// normalize response
return { summary: data.summary, audioBase64: data.audioBase64 }
}