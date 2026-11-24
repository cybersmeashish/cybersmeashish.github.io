
(function(){
  'use strict';
  const form=document.getElementById('engagement-form');
  if(form)form.addEventListener('submit',function(event){
    event.preventDefault();
    if(!form.reportValidity())return;
    const text='# Engagement introduction for Ashish Srivastava\n\nBusiness decision: '+form.elements.decision.value.trim()+'\n\nAWS and connected systems: '+form.elements.environment.value.trim()+'\n\nDesired timing: '+form.elements.timing.value.trim()+'\n\nProposed starting scope: one AWS account or agreed slice; up to three SaaS integrations; one AI workflow; three priority access paths.\n\nNext: agree the sponsor, scope, evidence, private channel, acceptance criteria and commercial terms.\n';
    const blob=new Blob([text],{type:'text/markdown;charset=utf-8'});
    const url=URL.createObjectURL(blob);const a=document.createElement('a');a.href=url;a.download='engagement-introduction.md';document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),2000);
    document.getElementById('form-status').textContent='Draft downloaded. Nothing was sent or submitted.';
  });
  const rows=document.getElementById('evidence-rows');
  if(rows&&window.referenceEvidence){
    let state='baseline';
    const tabs=Array.from(document.querySelectorAll('[data-state]'));
    function render(){
      const report=window.referenceEvidence[state];const filter=document.getElementById('evidence-filter').value;
      document.getElementById('failed-count').textContent=report.summary.failed;
      document.getElementById('review-count').textContent=report.summary.needs_review;
      rows.replaceChildren();
      const checks=report.checks.filter(x=>filter==='all'||x.status===filter);
      checks.forEach(x=>{const tr=document.createElement('tr');[x.rule_id,x.identity_id,x.title,x.status].forEach((value,index)=>{const td=document.createElement('td');if(index===3){const badge=document.createElement('span');badge.className='status '+x.status;badge.textContent=value.replaceAll('_',' ');td.appendChild(badge);}else td.textContent=value;tr.appendChild(td);});rows.appendChild(tr);});
      if(!checks.length){const tr=document.createElement('tr');const td=document.createElement('td');td.colSpan=4;td.textContent='No checks match this filter.';tr.appendChild(td);rows.appendChild(tr);}
      document.getElementById('evidence-count').textContent=checks.length+' of '+report.checks.length+' checks shown in the '+state+' inventory.';
      tabs.forEach(x=>{const selected=x.dataset.state===state;x.setAttribute('aria-selected',String(selected));x.tabIndex=selected?0:-1;});
      document.getElementById('evidence-panel').setAttribute('aria-labelledby',state+'-tab');
    }
    tabs.forEach((x,index)=>{x.addEventListener('click',()=>{state=x.dataset.state;render();});x.addEventListener('keydown',event=>{let target=null;if(event.key==='ArrowRight'||event.key==='ArrowLeft')target=tabs[(index+1)%tabs.length];else if(event.key==='Home')target=tabs[0];else if(event.key==='End')target=tabs[tabs.length-1];if(target){event.preventDefault();state=target.dataset.state;render();target.focus();}});});
    document.getElementById('evidence-filter').addEventListener('change',render);render();
  }
})();
