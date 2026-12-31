(()=>{const C=window.LANDMARK||{},$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
/* tracking: nothing loads until an ID is added in config.js */
window.dataLayer=window.dataLayer||[];const add=src=>{const s=document.createElement('script');s.async=true;s.src=src;document.head.append(s)};
window.gtag=function(){dataLayer.push(arguments)};
if(C.gtm){dataLayer.push({'gtm.start':Date.now(),event:'gtm.js'});add('https://www.googletagmanager.com/gtm.js?id='+C.gtm)}
const aw=(C.googleAdsConversion||'').split('/')[0];if(C.ga4||aw){add('https://www.googletagmanager.com/gtag/js?id='+(C.ga4||aw));gtag('js',new Date());if(C.ga4)gtag('config',C.ga4);if(aw)gtag('config',aw)}
if(C.metaPixel){const f=window.fbq=function(){f.callMethod?f.callMethod.apply(f,arguments):f.queue.push(arguments)};f.push=f;f.loaded=true;f.version='2.0';f.queue=[];add('https://connect.facebook.net/en_US/fbevents.js');fbq('init',C.metaPixel);fbq('track','PageView')}
const ev=(n,d={})=>{dataLayer.push({event:n,...d});if(C.ga4)gtag('event',n,d);if(window.fbq){n=='generate_lead'?fbq('track','Lead',d):/whatsapp|call/.test(n)?fbq('track','Contact'):fbq('trackCustom',n)}if(n=='generate_lead'&&C.googleAdsConversion)gtag('event','conversion',{send_to:C.googleAdsConversion})};
document.addEventListener('click',e=>{const a=e.target.closest('[data-ev]');if(a)ev(a.dataset.ev)});
/* contact details from config */
const utm=Object.fromEntries([...new URLSearchParams(location.search)].filter(([k])=>/^utm_|gclid|fbclid/.test(k)));let src={};try{src=JSON.parse(sessionStorage.getItem('src')||'{}');if(Object.keys(utm).length){src=utm;sessionStorage.setItem('src',JSON.stringify(utm))}}catch(e){src=utm}
const wa=t=>`https://wa.me/${C.whatsapp}?text=${encodeURIComponent(t)}`;$$('[data-wa]').forEach(a=>a.href=wa(a.dataset.wa));
$$('[data-tel]').forEach(a=>{a.href='tel:'+C.phone.replace(/\s/g,'');a.textContent=C.phone});$$('[data-mail]').forEach(a=>{a.href='mailto:'+C.email;a.textContent=C.email});$$('[data-cfg]').forEach(a=>{if(C[a.dataset.cfg])a.textContent=C[a.dataset.cfg]});
if(!C.mapEmbed&&$('[data-map]'))$('[data-map]').hidden=true;if(C.mapEmbed&&$('[data-map]')){const f=document.createElement('iframe');f.src=C.mapEmbed;f.loading='lazy';f.title='Map to our office';f.style='border:0;width:100%;height:100%';$('[data-map]').replaceChildren(f);$('[data-map]').style.padding=0}
/* header */
const T=$('.top'),m=$('.menu');const sc=()=>T.classList.toggle('on',scrollY>innerHeight*.72);sc();addEventListener('scroll',sc,{passive:true});
const shut=()=>{T.classList.remove('open');m.setAttribute('aria-expanded','false');document.body.style.overflow=''};m.onclick=()=>{const o=T.classList.toggle('open');m.setAttribute('aria-expanded',o);document.body.style.overflow=o?'hidden':''};$$('.top nav a').forEach(a=>a.addEventListener('click',shut));addEventListener('keydown',e=>{if(e.key=='Escape')shut()});
/* plan to 3D */
$$('[data-cmp]').forEach(c=>{const i=$('input',c);let used;const set=v=>c.style.setProperty('--p',v+'%');i.oninput=()=>{set(i.value);if(!used){used=1;ev('plan_slider')}};set(i.value)});
const on=(g,b)=>g.forEach(x=>x.setAttribute('aria-pressed',x==b));
/* day and night */
const d=$('[data-dn]');if(d){let t='day',k='sitview';const show=()=>$$('img',d).forEach(i=>i.classList.toggle('on',i.classList.contains(t)&&i.classList.contains(k)));const T_=$$('.dn [data-t]'),K=$$('.dn [data-k]');T_.forEach(b=>b.onclick=()=>{t=b.dataset.t;on(T_,b);show();ev('day_night',{view:t})});K.forEach(b=>b.onclick=()=>{k=b.dataset.k;on(K,b);show()})}
/* finishes */
const f=$('[data-fin]');if(f){let r='living',s='walnut';const R=$$('.fin [data-r]'),W=$$('.fin [data-s]');const show=()=>{const has=x=>$(`img.${r}.${x}`,f);W.forEach(b=>b.parentNode.hidden=!has(b.dataset.s));if(!has(s)){s='walnut'}on(W,W.find(b=>b.dataset.s==s));$$('img',f).forEach(i=>i.classList.toggle('on',i.classList.contains(r)&&i.classList.contains(s)))};R.forEach(b=>b.onclick=()=>{r=b.dataset.r;on(R,b);show()});W.forEach(b=>b.onclick=()=>{s=b.dataset.s;show();ev('finish_'+s)})}
/* enquiry form */
const F=$('#lead');if(F){const file=$('#file'),res=$('#res'),bad=(el,b)=>{const w=el.closest('[data-f],#upl');w.classList.toggle('bad',b);el.setAttribute('aria-invalid',b);return b};const ph=()=>F.phone.value.replace(/\D/g,'').replace(/^(91|0)(?=\d{10}$)/,'');
const ok={name:()=>F.name.value.trim().length>1,phone:()=>/^[6-9]\d{9}$/.test(ph())||(/^\s*\+(?!91)/.test(F.phone.value)&&F.phone.value.replace(/\D/g,'').length>7),type:()=>F.type.value,location:()=>F.location.value.trim().length>1};
const fileOk=()=>!file.files[0]||(file.files[0].size<=4*1024*1024&&/\.(pdf|jpe?g|png)$/i.test(file.files[0].name));
for(const k in ok)F.elements[k].addEventListener('blur',e=>{if(e.target.value)bad(e.target,!ok[k]())});F.addEventListener('change',()=>{$('#upl').hidden=F.plan.value!='Yes'});file.onchange=()=>bad(file,!fileOk());let st;F.addEventListener('focusin',()=>{if(!st){st=1;ev('form_start')}});
F.onsubmit=async e=>{e.preventDefault();let first;for(const k in ok)if(bad(F.elements[k],!ok[k]()))first=first||F.elements[k];if(bad(file,!fileOk()))first=first||file;if(first)return first.focus();if(F.website.value)return;
const D={name:F.name.value.trim(),phone:F.phone.value.trim(),type:F.type.value,service:F.service.value,location:F.location.value.trim(),area:F.area.value.trim(),plan:F.plan.value,via:F.via.value};const msg=`Hello Landmark, I would like a consultation.\n\nName: ${D.name}\nPhone: ${D.phone}\nProject: ${D.type}\nService: ${D.service}\nLocation: ${D.location}${D.area?`\nArea: ${D.area} sq ft`:''}\nFloor plan ready: ${D.plan}\nPrefer: ${D.via}`;const b=$('#send');b.disabled=true;
const show=(h,p,btn)=>{res.hidden=false;res.replaceChildren();const H=document.createElement('h3'),P=document.createElement('p');H.textContent=h;P.textContent=p;P.style.margin='8px 0 18px';res.append(H,P);if(btn){const a=document.createElement('a');a.className='btn';a.target='_blank';a.rel='noopener';a.href=wa(msg);a.textContent=btn;a.onclick=()=>ev('generate_lead',{project_type:D.type,via:'whatsapp'});res.append(a)}res.scrollIntoView({block:'center'});b.disabled=false};
if(C.formEndpoint){b.textContent='Sending';try{const q=new FormData;for(const k in D)q.append(k,D[k]);q.append('source',JSON.stringify(src));if(D.plan=='Yes'&&file.files[0])q.append('file',file.files[0]);const r=await fetch(C.formEndpoint,{method:'POST',body:q});if(!r.ok)throw 0;ev('generate_lead',{project_type:D.type});F.reset();show('Thank you. We have your enquiry.','We will contact you on '+D.phone+'.')}catch(_){show('That did not go through.','Your details are still here. Send them on WhatsApp instead and we will reply there.','Send on WhatsApp')}b.textContent='Request my consultation'}
else{ev('form_complete',{project_type:D.type});show('One last step','Tap below to send these details on WhatsApp.'+(file.files[0]?' Then attach your floor plan in the chat.':''),'Send on WhatsApp')}}}
})();
