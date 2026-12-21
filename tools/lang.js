(function(){try{
var K="lang",d=document,L=location,s=null;
try{s=localStorage.getItem(K)}catch(e){}
d.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest(".langs a,.lang-menu a");
if(a)try{localStorage.setItem(K,a.hreflang)}catch(x){}});
if(d.documentElement.lang!=="en"||L.hash)return;
if(!s&&d.referrer&&new URL(d.referrer).origin===L.origin)return;
var w=s?[s]:(navigator.languages||[navigator.language]);
for(var i=0;i<w.length;i++){var c=String(w[i]).toLowerCase().split("-")[0];
if(c==="no"||c==="nn")c="nb";
if(c==="en")return;
var l=d.querySelector('link[rel="alternate"][hreflang="'+c+'"]');
if(l){L.replace(new URL(l.href).pathname+L.search);return}}
}catch(e){}})();
