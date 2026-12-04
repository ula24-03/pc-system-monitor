const history = [];
let paused = false;
let pending = false;
let timer;
const el = id => document.getElementById(id);

function drawGraph(){
    const canvas = el("graph");
    const ctx = canvas.getContext("2d");
    const w = canvas.width, h = canvas.height;

    ctx.clearRect(0,0,w,h);
    ctx.strokeStyle = "#25354b";
    ctx.lineWidth = 1;

    for(let i=0;i<=4;i++){
        const y=i*h/4;
        ctx.beginPath();
        ctx.moveTo(0,y);
        ctx.lineTo(w,y);
        ctx.stroke();
    }

    ctx.beginPath();
    ctx.strokeStyle="#38bdf8";
    ctx.lineWidth=3;

    history.forEach((value,i)=>{
        const x=i*w/59;
        const y=h-value*h/100;
        if(i===0) ctx.moveTo(x,y);
        else ctx.lineTo(x,y);
    });

    ctx.stroke();
}

async function update(){
    if (paused || pending) return;
    pending = true;
    try{
        const response = await fetch("/api/stats");
        if(!response.ok) throw new Error("API error");
        const d = await response.json();
        if (paused) return;

        ["cpu","ram","disk"].forEach(key=>{
            el(key).textContent=d[key]+"%";
            el(key+"-bar").style.width=d[key]+"%";
        });

        el("cores").textContent=d.cores+" logical processors";
        el("memory").textContent=d.ram_used+" / "+d.ram_total+" GiB";
        el("storage").textContent=d.disk_free+" GiB available";
        el("system").textContent=
            d.os+" | "+d.architecture+" | Python "+d.python;
        el("status").textContent="LIVE";

        history.push(d.cpu);
        if(history.length>60) history.shift();
        el("sample-count").textContent = `${history.length} / 60 samples · 2 s interval`;
        drawGraph();
    } catch {
        if (!paused) el("status").textContent = "OFFLINE";
    } finally {
        pending = false;
        if (!paused) timer = setTimeout(update, 2000);
    }
}
el("toggle").addEventListener("click", () => {
    paused = !paused;
    clearTimeout(timer);
    el("toggle").setAttribute("aria-pressed", String(paused));
    el("toggle").textContent = paused ? "Resume sampling" : "Pause sampling";
    el("status").textContent = paused ? "PAUSED" : "CONNECTING";
    if (!paused) update();
});
update();
