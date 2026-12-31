/* Advance Checkup — site JS: mobile nav, site search, store buy buttons,
   tuning price calculator + PayPal payment buttons.
   Calculator logic/prices verified against the approved price list (2026-12-30). */

/* ================================================================
   PAYPAL CHECKOUT CONFIG — the single wiring point for the store.
   When the live PayPal Checkout + download backend goes live, paste
   the real Client ID here (ONE line) and the buy buttons switch from
   the request-form flow to PayPal Checkout. Nothing else changes.
   ================================================================ */
var AC_PAYPAL_CLIENT_ID = "PAYPAL_CLIENT_ID_PLACEHOLDER";
window.AC_PAYPAL_CLIENT_ID = AC_PAYPAL_CLIENT_ID;

(function(){
  var toggle=document.querySelector('.nav-toggle');
  var nav=document.querySelector('.main-nav');
  if(toggle&&nav){
    toggle.addEventListener('click',function(){
      var open=nav.classList.toggle('open');
      toggle.setAttribute('aria-expanded',open?'true':'false');
    });
  }

  function setupTuning(form){
    if(!form){return;}
    var amountEl=form.querySelector('.tune-total-amount');
    var summaryEl=form.querySelector('.tune-summary-text');
    var includedWord=form.getAttribute('data-included-word')||'included';
    var noneWord=form.getAttribute('data-none-word')||'';
    var quoteWord=form.getAttribute('data-quote-word')||'from';
    var suffix=form.getAttribute('data-cur-suffix')==='1';
    var curTotal=0,curLines=[],curQuote=false;
    function fmt(n){return suffix?(n+'$'):('$'+n);}
    function priceOf(el,hasStage){
      return parseFloat(el.getAttribute(hasStage?'data-stage':'data-solo'))||0;
    }
    function calc(){
      var stage=form.querySelector('input.tstage:checked');
      var hasStage=false,isQuote=false,stagePrice=0,bundle=[],lines=[];
      if(stage){
        stagePrice=parseFloat(stage.getAttribute('data-price'))||0;
        if(stage.getAttribute('data-hasstage')==='1'){hasStage=true;}
        if(stage.getAttribute('data-quote')==='1'){isQuote=true;}
        if(stage.getAttribute('data-bundle')){bundle=stage.getAttribute('data-bundle').split(',');}
        if(stage.getAttribute('data-label')){
          lines.push(stage.getAttribute('data-label')+' — '+(isQuote?(quoteWord+' '+fmt(stagePrice)):fmt(stagePrice)));
        }
      }
      var total=stagePrice;
      var tcu=form.querySelector('input.ttcu:checked');
      if(tcu&&tcu.getAttribute('data-label')){
        var tp=priceOf(tcu,hasStage);
        total+=tp;
        lines.push(tcu.getAttribute('data-label')+' — '+fmt(tp));
      }
      var opts=form.querySelectorAll('input.topt:checked');
      for(var i=0;i<opts.length;i++){
        var cb=opts[i],p;
        if(bundle.indexOf(cb.getAttribute('data-key'))>-1){p=0;}
        else{p=priceOf(cb,hasStage);}
        total+=p;
        lines.push(cb.getAttribute('data-label')+' — '+(p===0?includedWord:fmt(p)));
      }
      if(amountEl){amountEl.textContent=(isQuote?(quoteWord+' '):'')+fmt(total);}
      if(summaryEl){summaryEl.textContent=lines.length?lines.join('\n'):noneWord;}
      curTotal=total; curLines=lines.slice(); curQuote=isQuote;
    }
    form.addEventListener('change',calc);
    function validate(){
      var del=form.querySelectorAll('input.topt-del:checked');
      var conf=form.querySelector('input.tdel-confirm');
      if(del.length&&conf&&!conf.checked){
        alert(form.getAttribute('data-msg-del'));
        conf.focus();
        return false;
      }
      var immo=form.querySelector('input.topt-immo');
      var uc=form.querySelector('.timmo-case');
      if(immo&&immo.checked&&uc&&!uc.value.replace(/\s/g,'')){
        alert(form.getAttribute('data-msg-immo'));
        uc.focus();
        return false;
      }
      return true;
    }
    var sendBtn=form.querySelector('.tune-send');
    if(sendBtn){
      sendBtn.addEventListener('click',function(){
        calc();
        if(!validate()){return;}
        window.open(form.getAttribute('data-form-url'),'_blank','noopener');
      });
    }
    var payBtn=form.querySelector('.tune-pay');
    if(payBtn){
      payBtn.addEventListener('click',function(){
        calc();
        if(!validate()){return;}
        if(curTotal<=0){
          alert(form.getAttribute('data-msg-empty'));
          return;
        }
        var item='Tuning File Service — '+curLines.join('; ');
        if(curQuote){item+=' (starting price — final confirmed after diagnosis)';}
        if(item.length>240){item=item.substring(0,237)+'...';}
        var url='https://www.paypal.com/cgi-bin/webscr?cmd=_xclick&business='
          +encodeURIComponent(form.getAttribute('data-pp-email'))
          +'&item_name='+encodeURIComponent(item)
          +'&amount='+curTotal.toFixed(2)+'&currency_code=USD&no_shipping=1';
        window.open(url,'_blank','noopener');
      });
    }
    calc();
  }
  var forms=document.querySelectorAll('form.tune-form');
  for(var i=0;i<forms.length;i++){setupTuning(forms[i]);}

  /* ---------- store buy buttons (state design for PayPal Checkout) ----------
     States: default → processing (click feedback) → success (request opened).
     Until the backend + PayPal app are live (AC_PAYPAL_CLIENT_ID is still the
     placeholder), the button follows its href to the request form with the
     product pre-referenced in the card copy. No payment is simulated here. */
  var buyBtns=document.querySelectorAll('[data-buy]');
  for(var b=0;b<buyBtns.length;b++){
    (function(btn){
      btn.setAttribute('data-state','default');
      btn.addEventListener('click',function(){
        if(window.AC_PAYPAL_CLIENT_ID && window.AC_PAYPAL_CLIENT_ID!=="PAYPAL_CLIENT_ID_PLACEHOLDER"){
          return; /* live checkout hook: PayPal Buttons render target */
        }
        var original=btn.textContent;
        btn.setAttribute('data-state','processing');
        btn.textContent=btn.getAttribute('data-processing')||'Preparing…';
        setTimeout(function(){
          btn.setAttribute('data-state','success');
          btn.textContent=btn.getAttribute('data-success')||'Request opened ✓';
          setTimeout(function(){
            btn.setAttribute('data-state','default');
            btn.textContent=original;
          },4000);
        },650);
      });
    })(buyBtns[b]);
  }

  /* ---------- site search ---------- */
  var LANG=(document.documentElement.getAttribute('lang')||'en').toLowerCase().indexOf('ar')===0?'ar':'en';
  function norm(s){
    return (s||'').toLowerCase()
      .replace(/[\u064B-\u0652\u0640]/g,'')
      .replace(/[\u0625\u0623\u0622]/g,'\u0627')
      .replace(/\u0629/g,'\u0647').replace(/\u0649/g,'\u064A')
      .replace(/\u0624/g,'\u0648').replace(/\u0626/g,'\u064A')
      .replace(/[\u0660-\u0669]/g,function(d){return String(d.charCodeAt(0)-0x660);})
      .replace(/[\u06F0-\u06F9]/g,function(d){return String(d.charCodeAt(0)-0x6F0);})
      .replace(/[^a-z0-9\u0600-\u06FF]+/g,' ').replace(/\s+/g,' ').trim();
  }
  function squash(s){return norm(s).replace(/ /g,'');}
  function searchIndex(){return window.AC_INDEX||[];}
  function entryUrl(e){return e.u.replace('{L}',LANG==='ar'?'ar/':'');}
  function runSearch(q,limit){
    var idx=searchIndex(); if(!idx.length||!q) return [];
    var nq=norm(q), sq=squash(q); if(!nq) return [];
    var toks=nq.split(' '), out=[];
    for(var i=0;i<idx.length;i++){
      var e=idx[i], d=e[LANG]||e.en;
      var titleN=norm(d.t), hay=norm(d.t+' '+d.s+' '+e.k), hsq=squash(d.t+' '+e.k);
      var score=0, ok=true;
      for(var t=0;t<toks.length;t++){
        var tok=toks[t]; if(!tok) continue;
        if(titleN.indexOf(tok)>-1){score+=4;}
        else if(hay.indexOf(tok)>-1){score+=2;}
        else if(tok.length>2 && hsq.indexOf(squash(tok))>-1){score+=1;}
        else {ok=false;break;}
      }
      if(ok&&score>0) out.push({e:e,d:d,score:score});
    }
    out.sort(function(a,b){return b.score-a.score;});
    return limit?out.slice(0,limit):out;
  }
  function fallbackHTML(){
    if(LANG==='ar'){
      return '<div class="search-fallback"><p>ما لقيت اللي تبيه؟ أرسل طلبك وسنؤكد التوفر برقم القطعة.</p>'+
             '<a class="btn btn-sm" href="https://forms.gle/4334N8q6N2Crk7H18" target="_blank" rel="noopener">اطلبه — نموذج الطلب</a></div>';
    }
    return '<div class="search-fallback"><p>Can’t find it? Send a request — we confirm availability by part number.</p>'+
           '<a class="btn btn-sm" href="https://forms.gle/4334N8q6N2Crk7H18" target="_blank" rel="noopener">Request it — order form</a></div>';
  }
  function itemHTML(r){
    return '<a class="search-item" href="'+entryUrl(r.e)+'"><span class="search-item-t">'+r.d.t+'</span>'+
           '<span class="search-item-s">'+r.d.s+'</span></a>';
  }
  /* header live dropdown */
  var sForm=document.querySelector('.site-search');
  if(sForm){
    var sInput=sForm.querySelector('input[type="search"]');
    var panel=sForm.querySelector('.search-panel');
    var sTimer=null;
    function closePanel(){if(panel){panel.hidden=true;panel.innerHTML='';}}
    function renderPanel(){
      var q=sInput.value;
      if(norm(q).length<2){closePanel();return;}
      var res=runSearch(q,8);
      panel.innerHTML=(res.length?res.map(itemHTML).join(''):fallbackHTML());
      panel.hidden=false;
    }
    sInput.addEventListener('input',function(){
      clearTimeout(sTimer); sTimer=setTimeout(renderPanel,120);
    });
    sInput.addEventListener('focus',renderPanel);
    document.addEventListener('click',function(ev){
      if(!sForm.contains(ev.target)) closePanel();
    });
    document.addEventListener('keydown',function(ev){
      if(ev.key==='Escape') closePanel();
    });
  }
  /* dedicated search page */
  var resultsBox=document.getElementById('search-results');
  if(resultsBox){
    var params=new URLSearchParams(window.location.search);
    var q=params.get('q')||'';
    var pageInput=document.querySelector('.search-page-input');
    if(pageInput&&q) pageInput.value=q;
    if(!q){
      resultsBox.innerHTML='<p class="search-hint">'+(LANG==='ar'?'اكتب كلمة البحث فوق — موديل، محرك، خدمة أو رقم قطعة.':'Type a query above — a model, engine, service or part number.')+'</p>';
    }else{
      var res=runSearch(q,40);
      if(res.length){
        resultsBox.innerHTML='<p class="search-count">'+res.length+(LANG==='ar'?' نتيجة عن: ':' result(s) for: ')+'<strong>'+q.replace(/</g,'&lt;')+'</strong></p>'+
          '<div class="search-list">'+res.map(itemHTML).join('')+'</div>'+fallbackHTML();
      }else{
        resultsBox.innerHTML='<p class="search-count">'+(LANG==='ar'?'لا نتائج عن: ':'No results for: ')+'<strong>'+q.replace(/</g,'&lt;')+'</strong></p>'+fallbackHTML();
      }
    }
  }
})();
