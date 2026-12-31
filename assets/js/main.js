/* Advance Checkup — site JS: mobile nav + tuning price calculator.
   Calculator logic/prices verified against the approved price list (2026-12-30). */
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
    }
    form.addEventListener('change',calc);
    var sendBtn=form.querySelector('.tune-send');
    if(sendBtn){
      sendBtn.addEventListener('click',function(){
        calc();
        var del=form.querySelectorAll('input.topt-del:checked');
        var conf=form.querySelector('input.tdel-confirm');
        if(del.length&&conf&&!conf.checked){
          alert(form.getAttribute('data-msg-del'));
          conf.focus();
          return;
        }
        var immo=form.querySelector('input.topt-immo');
        var uc=form.querySelector('.timmo-case');
        if(immo&&immo.checked&&uc&&!uc.value.replace(/\s/g,'')){
          alert(form.getAttribute('data-msg-immo'));
          uc.focus();
          return;
        }
        window.open(form.getAttribute('data-form-url'),'_blank','noopener');
      });
    }
    calc();
  }
  var forms=document.querySelectorAll('form.tune-form');
  for(var i=0;i<forms.length;i++){setupTuning(forms[i]);}
})();
