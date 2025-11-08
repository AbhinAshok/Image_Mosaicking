export async function stitchImages(files){
  const f = new FormData();
  files.forEach(x => f.append("images", x));
  const res = await fetch("/api/stitch/", { method:"POST", body:f });
  return res.json();
}
