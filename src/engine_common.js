/* 공통 도우미 — 주차 엔진 앞에 붙습니다 */
function h(tag,attrs,kids){var e=document.createElement(tag);if(attrs)for(var k in attrs){if(k==="html")e.innerHTML=attrs[k];else if(k==="text")e.textContent=attrs[k];else if(k.slice(0,2)==="on")e.addEventListener(k.slice(2),attrs[k]);else e.setAttribute(k,attrs[k]);}
 (kids||[]).forEach(function(c){if(c!=null)e.appendChild(typeof c==="string"?document.createTextNode(c):c)});return e}
function fmt(x,d){d=d==null?2:d;var v=(Math.round(x*Math.pow(10,d))/Math.pow(10,d)).toFixed(d);return /^-0\.?0*$/.test(v)?v.slice(1):v}
function slider(label,min,max,step,val,show,cb){var out=h("output",{}),inp=h("input",{type:"range",min:min,max:max,step:step,value:val,"aria-label":label});
 var w=h("label",{class:"ctl"},[h("span",{class:"ctl-l",text:label}),inp,out]);function upd(){out.textContent=show(+inp.value);cb&&cb()}inp.addEventListener("input",upd);
 return {el:w,get:function(){return +inp.value},set:function(v){inp.value=v;upd()},init:function(){out.textContent=show(+inp.value)}}}
function btn(label,cb,cls){return h("button",{type:"button",class:"btn"+(cls?" "+cls:""),onclick:cb,text:label})}
function bars(rows,max){var box=h("div",{class:"bars"});max=max||1;rows.forEach(function(r){var w=Math.max(0,Math.min(100,r[1]/max*100));
 box.appendChild(h("div",{class:"bar-row"},[h("span",{class:"bar-l",html:r[0]}),h("span",{class:"bar-t"},[h("span",{class:"bar-f "+(r[2]||""),style:"width:"+w+"%"})]),h("span",{class:"bar-v",text:r[3]})]))});return box}
function verdict(txt,ok){return h("p",{class:"verdict "+(ok?"ok":"warn"),html:txt,"aria-live":"polite"})}
function kv(pairs){return h("div",{class:"kv"},pairs.map(function(p){return h("div",{},[h("span",{text:p[0]}),h("b",{text:p[1]})])}))}
function E(n,a,inner){var s="<"+n;for(var k in a)s+=" "+k+'="'+a[k]+'"';return s+(inner==null?"/>":">"+inner+"</"+n+">")}
function svg(W,H,inner,label){return '<svg class="plot" viewBox="0 0 '+W+" "+H+'" role="img" aria-label="'+label+'">'+inner+"</svg>"}
var SP={Bream:"도미",Roach:"로치",Whitefish:"화이트피시",Parkki:"파르키",Perch:"농어",Pike:"강꼬치",Smelt:"빙어"};
var SPORDER=["Bream","Parkki","Perch","Pike","Roach","Smelt","Whitefish"],SPCOL=["#0f766e","#ea580c","#0891b2","#ca8a04","#7c3aed","#db2777","#16a34a"];
function acc(p,t){var ok=0;for(var i=0;i<t.length;i++)if(p[i]===t[i])ok++;return ok/t.length}
function mapPlot(pts,grid,xr,yr,cols,lab,extra){var W=420,H=330,x0=40,y0=10,w=360,hh=290,X=function(v){return x0+w*(v-xr[0])/(xr[1]-xr[0])},Y=function(v){return y0+hh-hh*(v-yr[0])/(yr[1]-yr[0])},g="";
 if(grid){var n=grid.length,m=grid[0].length,cw=w/m,ch=hh/n;for(var i=0;i<n;i++)for(var j=0;j<m;j++){var c=typeof grid[i]==="string"?grid[i].charCodeAt(j)-48:grid[i][j];g+=E("rect",{x:(x0+j*cw).toFixed(1),y:(y0+(n-1-i)*ch).toFixed(1),width:(cw+.5).toFixed(1),height:(ch+.5).toFixed(1),fill:cols[c],opacity:.18})}}
 g+=E("rect",{x:x0,y:y0,width:w,height:hh,fill:"none",stroke:"#cbd5e1"});
 pts.forEach(function(q){g+=E("circle",{cx:X(q[0]).toFixed(1),cy:Y(q[1]).toFixed(1),r:3.6,fill:cols[q[2]],stroke:"#fff","stroke-width":.8})});
 g+=E("text",{x:x0+w,y:y0+hh+18,"text-anchor":"end","font-size":11,fill:"#475569"},"길이(표준화)")+E("text",{x:x0+4,y:y0+12,"font-size":11,fill:"#475569"},"높이(표준화)");
 return '<div style="max-width:500px;margin:0 auto">'+svg(W,H,g+(extra||""),lab).replace("<svg ",'<svg shape-rendering="crispEdges" ')+"</div>"}
function legend(names,cols){return h("p",{class:"note",html:names.map(function(n,i){return '<span style="display:inline-block;width:10px;height:10px;border-radius:50%;background:'+cols[i]+';margin:0 4px 0 10px"></span>'+n}).join("")})}
