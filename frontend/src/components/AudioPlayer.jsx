export default function AudioPlayer({src}){
return (
<div className="audio">
<h2>Audio</h2>
<audio controls src={src}></audio>
</div>
)
}