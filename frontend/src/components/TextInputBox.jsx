export default function TextInputBox({value, onChange}){
return (
<textarea value={value} onChange={(e)=>onChange(e.target.value)} rows={6} placeholder="Enter prompt or starting text..." />
)
}