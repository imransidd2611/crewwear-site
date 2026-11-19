(function(){
var go=document.getElementById("pl-go");if(!go)return;
function n(id,def){var v=parseInt(document.getElementById(id).value,10);return isNaN(v)||v<0?def:v}
go.addEventListener("click",function(){
var trade=document.getElementById("pl-trade").value,climate=document.getElementById("pl-climate").value;
var count=Math.max(1,Math.min(500,n("pl-count",1))),leads=Math.min(count,n("pl-leads",0));
var crew=count-leads,spares=Math.max(1,Math.ceil(count/7));
var items=[];
var hot=(climate==="hot"||climate==="mixed"||climate==="mild"),cold=(climate==="cold"||climate==="mixed");
var outdoor=/Roofing|Solar|Landscaping|Tree|Pressure|Pool|Construction|Moving|Towing|Painting|Pest|Other/.test(trade);
if(crew>0){
 if(hot&&outdoor)items.push([crew+spares,"Lightweight long sleeve work shirts (sun and heat)"]);
 else items.push([crew+spares,"Work tees or long sleeves"]);
 if(hot&&outdoor)items.push([crew,"Extra tees for the hottest days"]);
}
if(leads>0)items.push([leads+1,"Polos for people who meet customers"]);
if(cold)items.push([count,"Hoodies for cold mornings and winter jobs"]);
items.push([count,"Caps with the company name"]);
var total=items.reduce(function(a,b){return a+b[0]},0);
var out=document.getElementById("plan-out");
var html="<h3>Suggested starter kit for "+count+" "+(count===1?"person":"people")+"</h3><ul>";
items.forEach(function(i){html+="<li><b>"+i[0]+"</b> × "+i[1]+"</li>"});
html+="</ul><p>About "+total+" pieces in total, including "+spares+" spare"+(spares>1?"s":"")+" for new hires. Put your logo on the chest, and your phone number and services on the back.</p><a class=\"btn btn-p\" href=\"#design\" id=\"pl-send\">Get a free design for this plan</a>";
out.innerHTML=html;out.hidden=false;
var summary="Crew plan ("+trade+", "+count+" people, "+climate+" climate): "+items.map(function(i){return i[0]+" "+i[1]}).join("; ");
var f=document.getElementById("bundleField"),s=document.getElementById("bsum");
if(f)f.value=summary;
if(s){s.textContent=summary;s.hidden=false}
if(window.gtag)gtag("event","planner_built",{trade:trade,crew_size:count});
});
})();
