/* dot. landing pages: counts visits and leads (GA4 and the dot. dashboard), and shows the phone call button. */
(function(){
  var page=(document.body.getAttribute("data-page")||location.pathname).slice(0,80);
  function ev(n,p){try{window.gtag&&gtag("event",n,Object.assign({page:page,transport_type:"beacon"},p||{}))}catch(e){}}
  // Leads: a sent form (counted in the form's own script), a click on the booking link, a click on the email.
  document.addEventListener("click",function(e){
    var a=e.target.closest&&e.target.closest("a[href]");if(!a)return;
    if(a.href.indexOf("https://calendar.app.google/")===0){ev("book_call_click",{place:a.getAttribute("data-place")||"text"});add("book")}
    else if(a.href.indexOf("mailto:")===0){ev("email_click");add("email")}
  });
  document.querySelectorAll("form[action*='formsubmit.co']").forEach(function(f){f.addEventListener("submit",function(){add("form")})});
  // Phone: show the fixed call button once the first screen is gone, hide it at the form.
  var s=document.querySelector(".stick"),h=document.querySelector(".hero"),end=document.querySelector(".end");
  if(s&&h&&"IntersectionObserver" in window){
    var top=true,bottom=false,set=function(){s.classList.toggle("on",!top&&!bottom)};
    new IntersectionObserver(function(x){top=x[0].isIntersecting;set()}).observe(h);
    if(end)new IntersectionObserver(function(x){bottom=x[0].isIntersecting;set()}).observe(end);
  }
  // dot. dashboard: no cookies, no names; the same visit id the interactive site uses.
  var off=false,sid="";
  try{off=localStorage.getItem("dot_notrack")==="1";sid=sessionStorage.getItem("dsid")||""}catch(e){}
  if(!sid){sid=Math.random().toString(36).slice(2,12)+Date.now().toString(36);try{sessionStorage.setItem("dsid",sid)}catch(e){}}
  var ref="";try{if(document.referrer){var r=new URL(document.referrer).hostname.replace(/^www\./,"");if(r!==location.hostname.replace(/^www\./,""))ref=r}}catch(e){}
  var q={pages:{},ms:{},acts:{}},first=true,last=Date.now(),dirty=true;
  q.pages[page]=1;
  function add(k){q.acts[k]=(q.acts[k]||0)+1;dirty=true;flush()}
  function flush(){
    if(off||!dirty)return;
    var p={sid:sid,d:q};if(first){p.ref=ref;p.dev=matchMedia("(max-width:760px)").matches?"mobile":"desktop";first=false}
    q={pages:{},ms:{},acts:{}};dirty=false;
    var b=JSON.stringify(p);
    try{if(navigator.sendBeacon&&navigator.sendBeacon("/api/track",new Blob([b],{type:"text/plain"})))return}catch(e){}
    try{fetch("/api/track",{method:"POST",body:b,keepalive:true})}catch(e){}
  }
  ["pointermove","scroll","keydown","touchstart"].forEach(function(t){addEventListener(t,function(){last=Date.now()},{passive:true})});
  setInterval(function(){if(!document.hidden&&Date.now()-last<60000){q.ms.pages=(q.ms.pages||0)+1000;dirty=true}},1000);
  setTimeout(flush,1500);setInterval(flush,10000);
  document.addEventListener("visibilitychange",function(){if(document.hidden)flush()});addEventListener("pagehide",flush);
})();
// AI agents in the browser (WebMCP): four read-only tools, loaded only where the browser supports them.
if(document.modelContext||navigator.modelContext)import("/assets/agent-tools.js").catch(function(){});
