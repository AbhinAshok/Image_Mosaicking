import React, { useState } from "react";
import { stitchImages } from "./api";

export default function App(){
  const [files,setFiles]=useState([]);
  const [out,setOut]=useState("");

  const go = async()=>{
    const r = await stitchImages(files);
    setOut(r.image_base64);
  };

  return <div>
    <h1>Panorama Maker</h1>
    <input multiple type="file" onChange={e=>setFiles([...e.target.files])}/>
    <button disabled={files.length<2} onClick={go}>Stitch</button>
    {out && <img src={out} style={{width:"100%"}}/>}
  </div>;
}
