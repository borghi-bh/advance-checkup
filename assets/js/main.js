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
        var details=curLines.join('\n');
        if(curTotal>0){details+='\nTotal: '+(curQuote?'from ':'')+'$'+curTotal;}
        if(window.AC_openRequest){
          window.AC_openRequest('Tuning File Service',details);
        }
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

  /* ---------- native request modal ---------- */
  var overlay=document.getElementById('ac-request');
  if(overlay&&window.AC_REQ){
    var form=overlay.querySelector('.req-form');
    var success=overlay.querySelector('.req-success');
    var errBox=overlay.querySelector('.req-error');
    var submitBtn=overlay.querySelector('.req-submit');
    var serviceInput=overlay.querySelector('input[name="service"]');
    var msgInput=overlay.querySelector('textarea[name="message"]');
    var lastFocus=null;
    function showError(msg){
      if(errBox){errBox.textContent=msg;errBox.hidden=false;errBox.style.display='block';}
    }
    function hideError(){if(errBox){errBox.hidden=true;errBox.style.display='none';}}
    window.AC_openRequest=function(service,details){
      lastFocus=document.activeElement;
      if(form){form.hidden=false;}
      if(success){success.hidden=true;}
      hideError();
      if(serviceInput&&service){serviceInput.value=service;}
      if(msgInput&&details){msgInput.value=details;}
      overlay.hidden=false;
      document.body.style.overflow='hidden';
      var first=overlay.querySelector('input[name="name"]');
      if(first){first.focus();}
    };
    function closeModal(){
      overlay.hidden=true;
      document.body.style.overflow='';
      if(lastFocus&&lastFocus.focus){lastFocus.focus();}
    }
    var closers=overlay.querySelectorAll('[data-close]');
    for(var c=0;c<closers.length;c++){closers[c].addEventListener('click',closeModal);}
    overlay.addEventListener('click',function(ev){if(ev.target===overlay){closeModal();}});
    document.addEventListener('keydown',function(ev){
      if(ev.key==='Escape'&&!overlay.hidden){closeModal();}
    });
    document.addEventListener('click',function(ev){
      var btn=ev.target.closest?ev.target.closest('.js-request'):null;
      if(!btn||overlay.contains(btn)){return;}
      var svc=btn.getAttribute('data-service')||'';
      if(!svc){
        var card=btn.closest('article, .card, section');
        var h=card?card.querySelector('h1, h2, h3'):null;
        svc=h?h.textContent.replace(/\s+/g,' ').trim():'';
      }
      if(!svc){var h1=document.querySelector('h1');svc=h1?h1.textContent.replace(/\s+/g,' ').trim():'';}
      window.AC_openRequest(svc,'');
    });
    if(form){
      form.addEventListener('submit',function(ev){
        ev.preventDefault();
        hideError();
        var cfg=window.AC_REQ;
        var data={};
        var fd=new FormData(form);
        fd.forEach(function(v,k){data[k]=String(v).trim();});
        if(!data.name||!data.email||!data.vehicle||!data.service){
          showError(cfg.req);return;
        }
        if(!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(data.email)){
          showError(cfg.badEmail);return;
        }
        data.lang=cfg.lang;
        var original=submitBtn.innerHTML;
        submitBtn.disabled=true;
        submitBtn.textContent=cfg.sending;
        fetch(cfg.url,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(data)})
          .then(function(r){return r.json().then(function(j){return {ok:r.ok,j:j};});})
          .then(function(res){
            submitBtn.disabled=false;submitBtn.innerHTML=original;
            if(res.ok&&res.j&&res.j.reference){
              var ref=overlay.querySelector('.req-ref');
              if(ref){ref.textContent=res.j.reference;}
              form.hidden=true;
              if(success){success.hidden=false;}
            }else{
              showError(cfg.err);
            }
          })
          .catch(function(){
            submitBtn.disabled=false;submitBtn.innerHTML=original;
            showError(cfg.err+' '+cfg.email);
          });
      });
    }
  }

  /* ---------- language menu ---------- */
  var langMenus=document.querySelectorAll('.lang-menu');
  for(var lm=0;lm<langMenus.length;lm++){
    (function(menu){
      var btn=menu.querySelector('.lang-btn');
      var pop=menu.querySelector('.lang-pop');
      if(!btn||!pop){return;}
      btn.addEventListener('click',function(ev){
        ev.stopPropagation();
        var open=pop.hidden;
        pop.hidden=!open;
        btn.setAttribute('aria-expanded',open?'true':'false');
      });
      document.addEventListener('click',function(ev){
        if(!menu.contains(ev.target)){pop.hidden=true;btn.setAttribute('aria-expanded','false');}
      });
    })(langMenus[lm]);
  }

  /* ---------- homepage "More" sections panel ---------- */
  var moreBtn=document.querySelector('.tile-more');
  var morePanel=document.getElementById('ac-more-panel');
  if(moreBtn&&morePanel){
    function closeMore(){
      morePanel.hidden=true;
      moreBtn.setAttribute('aria-expanded','false');
      moreBtn.classList.remove('open');
    }
    moreBtn.addEventListener('click',function(){
      var open=morePanel.hidden;
      if(open){
        morePanel.hidden=false;
        moreBtn.setAttribute('aria-expanded','true');
        moreBtn.classList.add('open');
      }else{ closeMore(); }
    });
    document.addEventListener('keydown',function(ev){
      if(ev.key==='Escape'&&!morePanel.hidden) closeMore();
    });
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
             '<button class="btn btn-sm js-request" type="button">اطلبه — أرسل طلبًا</button></div>';
    }
    return '<div class="search-fallback"><p>Can’t find it? Send a request — we confirm availability by part number.</p>'+
           '<button class="btn btn-sm js-request" type="button">Request it — send a request</button></div>';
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
