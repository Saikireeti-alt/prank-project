from flask import Flask, render_template_string
import os

app = Flask(__name__)

html_code = """
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>System Security</title>

<style>
body {
    margin:0;
    background:black;
    color:red;
    font-family:monospace;
    text-align:center;
    overflow:hidden;
}

.screen {
    position:fixed;
    width:100%;
    height:100%;
    display:flex;
    justify-content:center;
    align-items:center;
    flex-direction:column;
}

.hidden { display:none; }

.glitch {
    animation: glitch 0.2s infinite;
}

@keyframes glitch {
    0% { transform: translate(2px,-2px); }
    50% { transform: translate(-2px,2px); }
    100% { transform: translate(2px,2px); }
}

#count { font-size:40px; }

#fingerprint {
    font-size:60px;
    margin-top:20px;
}
</style>
</head>

<body>

<div id="lock" class="screen glitch">
    <h2>⚠ DEVICE LOCKED</h2>
    <p id="msg"></p>
    <div id="count">15</div>
</div>

<div id="camera" class="screen hidden">
    <h2>📸 Camera Recording...</h2>
    <p>Uploading facial data...</p>
</div>

<div id="location" class="screen hidden">
    <h2>📍 Tracking Location...</h2>
    <p>Latitude: 16.5062</p>
    <p>Longitude: 80.6480</p>
</div>

<div id="finger" class="screen hidden">
    <h2>🔐 Fingerprint Required</h2>
    <div id="fingerprint">🖐️</div>
    <p>Touch to unlock</p>
</div>

<audio id="alarm" loop>
<source src="https://www.soundjay.com/button/beep-07.wav">
</audio>

<script>

// 🔊 alarm
let alarm = document.getElementById("alarm");

// start everything on first tap (browser rule)
document.body.addEventListener("click", function(){
    alarm.play().catch(()=>{});
    startVibration();
    goFullScreen();
});

// 📳 vibration loop
function startVibration(){
    if(navigator.vibrate){
        setInterval(()=>{
            navigator.vibrate([400,200,400]);
        },1000);
    }
}

// 🔥 fullscreen
function goFullScreen(){
    document.documentElement.requestFullscreen().catch(()=>{});
}
setInterval(goFullScreen,1000);

// 🔁 block back
history.pushState(null,null,location.href);
setInterval(()=>{history.pushState(null,null,location.href);},500);
window.onpopstate=()=>history.go(1);

// ❌ disable touch scroll
document.addEventListener("touchmove", e=>e.preventDefault(), {passive:false});

// 🔐 typing effect
let text="Tracking device...\\nSending data...\\nDecrypting files...";
let i=0;

let typing=setInterval(()=>{
    document.getElementById("msg").innerHTML+=text.charAt(i);
    i++;
    if(i>=text.length){clearInterval(typing);}
},50);

// ⏳ countdown
let time=15;
let cd=setInterval(()=>{
    document.getElementById("count").innerText=time;
    time--;

    if(time==12){show("camera");}
    if(time==9){show("location");}
    if(time==6){show("finger");}

    if(time<0){
        clearInterval(cd);
        showFinal();
    }
},1000);

// switch screens
function show(id){
    document.querySelectorAll(".screen").forEach(s=>s.classList.add("hidden"));
    document.getElementById(id).classList.remove("hidden");
}

// fake fingerprint
document.addEventListener("click", ()=>{
    if(!document.getElementById("finger").classList.contains("hidden")){
        document.getElementById("fingerprint").innerText="✔";
    }
});

// final screen
function showFinal(){
    document.body.innerHTML=`
    <div style="color:lime;">
        <h1>✔ Security Scan Complete</h1>
        <p style="color:white;">No threats detected</p>
        <p style="color:gray;">System is now safe</p>
        <br>
        <p style="color:white;">😄 Happy April Fools!</p>
    </div>
    `;
}

</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(html_code)

# ✅ Production-safe run
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)