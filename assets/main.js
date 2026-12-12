// Keep clean URLs while preserving old page links and anchors.
if(location.pathname.endsWith('/index.html')){
  history.replaceState(null,'',location.pathname.slice(0,-10)+location.search+location.hash);
}else if(/\/(?:about|team-1|leadership|investment-fund|placement|prospective-members)\.html$/.test(location.pathname)){
  location.replace(location.pathname.replace(/\.html$/,'/')+location.search+location.hash);
}
const toggle=document.querySelector('.menu-toggle');const nav=document.querySelector('#main-nav');
toggle?.addEventListener('click',()=>{const expanded=toggle.getAttribute('aria-expanded')==='true';toggle.setAttribute('aria-expanded',String(!expanded));nav.classList.toggle('open',!expanded)});
document.addEventListener('keydown',event=>{if(event.key==='Escape'&&nav?.classList.contains('open')){nav.classList.remove('open');toggle.setAttribute('aria-expanded','false');toggle.focus()}});
nav?.querySelectorAll('a').forEach(link=>link.addEventListener('click',()=>{nav.classList.remove('open');toggle?.setAttribute('aria-expanded','false')}));

// Show one class at a time, starting with the selected graduating class.
const tabs=[...document.querySelectorAll('[data-year]')];
function selectYear(tab,focus=false){tabs.forEach(t=>t.setAttribute('aria-pressed',String(t===tab)));document.querySelectorAll('.placement-panel').forEach(panel=>{panel.hidden=panel.id!==`class-${tab.dataset.year}`});if(focus)tab.focus()}
tabs.forEach((tab,index)=>{tab.addEventListener('click',()=>selectYear(tab));tab.addEventListener('keydown',event=>{let next;if(event.key==='ArrowRight')next=(index+1)%tabs.length;if(event.key==='ArrowLeft')next=(index+tabs.length-1)%tabs.length;if(event.key==='Home')next=0;if(event.key==='End')next=tabs.length-1;if(next!==undefined){event.preventDefault();selectYear(tabs[next],true)}})});
if(tabs.length)selectYear(tabs.find(tab=>tab.getAttribute('aria-pressed')==='true')||tabs[0]);

const reducedMotion=window.matchMedia('(prefers-reduced-motion: reduce)');
const gallery=document.querySelector('.gallery-track');
function scrollGallery(direction){gallery?.scrollBy({left:direction*(gallery.querySelector('button').getBoundingClientRect().width+24),behavior:reducedMotion.matches?'instant':'smooth'})}
document.querySelector('[data-gallery-prev]')?.addEventListener('click',()=>scrollGallery(-1));
document.querySelector('[data-gallery-next]')?.addEventListener('click',()=>scrollGallery(1));
gallery?.addEventListener('keydown',event=>{if(event.target===gallery&&['ArrowLeft','ArrowRight'].includes(event.key)){event.preventDefault();scrollGallery(event.key==='ArrowLeft'?-1:1)}});

const photos=[...document.querySelectorAll('[data-photo]')];const lightbox=document.querySelector('.lightbox');let currentPhoto=0;
function showPhoto(index){currentPhoto=(index+photos.length)%photos.length;const photo=photos[currentPhoto];lightbox.querySelector('img').src=photo.dataset.photo;lightbox.querySelector('img').alt=photo.querySelector('img').alt;lightbox.querySelector('p').textContent=photo.dataset.caption}
photos.forEach((photo,index)=>photo.addEventListener('click',()=>{showPhoto(index);lightbox.showModal();document.body.style.overflow='hidden'}));
document.querySelector('.lightbox-close')?.addEventListener('click',()=>lightbox.close());
lightbox?.addEventListener('close',()=>{document.body.style.overflow='';photos[currentPhoto]?.focus()});
lightbox?.addEventListener('click',event=>{if(event.target===lightbox){const rect=lightbox.getBoundingClientRect();if(event.clientX<rect.left||event.clientX>rect.right||event.clientY<rect.top||event.clientY>rect.bottom)lightbox.close()}});
lightbox?.addEventListener('keydown',event=>{if(event.key==='ArrowRight'){event.preventDefault();showPhoto(currentPhoto+1)}if(event.key==='ArrowLeft'){event.preventDefault();showPhoto(currentPhoto-1)}});
document.querySelector('[data-lightbox-prev]')?.addEventListener('click',()=>showPhoto(currentPhoto-1));
document.querySelector('[data-lightbox-next]')?.addEventListener('click',()=>showPhoto(currentPhoto+1));

// Reveal only below-the-fold content; everything remains visible without JavaScript.
if('IntersectionObserver' in window&&!reducedMotion.matches){const observer=new IntersectionObserver(entries=>entries.forEach(entry=>{if(entry.isIntersecting){entry.target.classList.add('visible');observer.unobserve(entry.target)}}),{threshold:.08});document.querySelectorAll('.reveal').forEach(item=>{if(item.getBoundingClientRect().top>window.innerHeight){item.classList.add('will-reveal');observer.observe(item)}})}

// Navigate between the site's main pages with the left and right arrow keys.
document.addEventListener('keydown',event=>{
  if(event.defaultPrevented || event.altKey || event.ctrlKey || event.metaKey || event.shiftKey || !['ArrowLeft','ArrowRight'].includes(event.key)) return;
  if(event.target instanceof Element && event.target.closest('input,textarea,select,button,summary,[contenteditable="true"],.gallery-track,dialog')) return;
  const pages=[...document.querySelectorAll('#main-nav a')].filter(link=>link.hasAttribute('aria-current') || ['Home','Membership Experience','Investment Fund','Leadership','Alumni & Placements'].includes(link.textContent.trim()));
  const current=pages.findIndex(link=>link.hasAttribute('aria-current'));
  if(current<0 || pages.length!==5) return;
  const next=(current+(event.key==='ArrowRight'?1:-1)+pages.length)%pages.length;
  event.preventDefault();location.assign(pages[next].href);
});

// Public contact buttons reveal the address without launching an email app.
(()=>{const links=[...document.querySelectorAll('a[href^="mailto:"],a[href*="mail.google.com/mail/"]')];if(!links.length)return;let opener=null;const dialog=document.createElement('dialog');dialog.className='public-email-dialog';dialog.setAttribute('aria-labelledby','public-email-title');const heading=document.createElement('div');heading.className='public-email-heading';const copy=document.createElement('div'),eyebrow=document.createElement('p'),title=document.createElement('h2'),close=document.createElement('button');eyebrow.className='eyebrow';eyebrow.textContent='Get in touch';title.id='public-email-title';close.type='button';close.className='public-email-close';close.setAttribute('aria-label','Close email');close.textContent='×';copy.append(eyebrow,title);heading.append(copy,close);const label=document.createElement('label');label.htmlFor='public-email-address';label.textContent='Email address';const address=document.createElement('input');address.id='public-email-address';address.readOnly=true;address.setAttribute('spellcheck','false');const actions=document.createElement('div');actions.className='public-email-actions';const copyButton=document.createElement('button');copyButton.type='button';copyButton.textContent='Copy email';const status=document.createElement('p');status.className='public-email-status';status.setAttribute('role','status');actions.append(copyButton);dialog.append(heading,label,address,actions,status);document.body.append(dialog);close.onclick=()=>dialog.close();dialog.addEventListener('close',()=>opener?.focus());dialog.addEventListener('click',event=>{if(event.target!==dialog)return;const r=dialog.getBoundingClientRect();if(event.clientX<r.left||event.clientX>r.right||event.clientY<r.top||event.clientY>r.bottom)dialog.close()});address.onclick=()=>address.select();copyButton.onclick=async()=>{try{await navigator.clipboard.writeText(address.value);status.textContent='Email copied.';copyButton.textContent='Copied ✓';setTimeout(()=>copyButton.textContent='Copy email',1600)}catch(_){address.focus();address.select();status.textContent='Select and copy the address above.'}};for(const link of links){let email='';try{email=link.href.startsWith('mailto:')?decodeURIComponent(link.href.slice(7).split('?')[0]):new URL(link.href).searchParams.get('to')||''}catch(_){continue}if(!email||!email.includes('@'))continue;link.setAttribute('role','button');link.setAttribute('aria-haspopup','dialog');link.removeAttribute('target');link.addEventListener('click',event=>{event.preventDefault();opener=link;const name=link.closest('.person')?.querySelector('h3')?.textContent||link.getAttribute('aria-label')?.replace(/^Email /,'')||'Apex Trading Group';title.textContent=name;address.value=email;status.textContent='';copyButton.textContent='Copy email';dialog.showModal()});link.addEventListener('keydown',event=>{if(event.key===' '){event.preventDefault();link.click()}})}})();
