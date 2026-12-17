{
const NEWSLETTER='';
for(const f of document.querySelectorAll('form.signup')){
  const ok=f.querySelector('.ok'),em=f.querySelector('input[type=email]');
  f.addEventListener('submit',e=>{e.preventDefault();const v=em.value.trim();
    if(!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v)){ok.textContent='Please enter a valid email address.';em.focus();return}
    if(NEWSLETTER){location.href=NEWSLETTER+(NEWSLETTER.includes('?')?'&':'?')+'email='+encodeURIComponent(v);return}
    ok.textContent='Thank you. Newsletter sign-up opens soon.';f.reset()});
}
const cur=document.querySelector('.links [aria-current]');if(cur)cur.scrollIntoView({block:'nearest',inline:'center'});
}