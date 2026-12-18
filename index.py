with open('index_3.html', 'r', encoding='utf-8') as f:
    html = f.read()

replacements = [
    # 1. Update Now banner & swInit():
    # In swInit(), ensure reg.waiting is checked on registration, updatefound, and visibilitychange,
    # and also check if a new worker is already installed/waiting when page loads.
    (
        '''function swInit(){if(!('serviceWorker'in navigator))return;
 navigator.serviceWorker.addEventListener('controllerchange',()=>{if(SW_UPD)location.reload()});
 navigator.serviceWorker.register('sw.js').then(reg=>{const chk=()=>{if(reg.waiting&&navigator.serviceWorker.controller)updBanner(reg)};chk();
  reg.addEventListener('updatefound',()=>{const w=reg.installing;if(w)w.addEventListener('statechange',()=>{if(w.state==='installed')chk()})});
  document.addEventListener('visibilitychange',()=>{if(!document.hidden)reg.update().catch(()=>{})})}).catch(()=>{})}''',
        '''function swInit(){if(!('serviceWorker'in navigator))return;
 navigator.serviceWorker.addEventListener('controllerchange',()=>{if(SW_UPD)location.reload()});
 navigator.serviceWorker.register('sw.js',{updateViaCache:'none'}).then(reg=>{const chk=()=>{if(reg.waiting&&navigator.serviceWorker.controller)updBanner(reg)};
  const watch=w=>{if(!w)return;w.addEventListener('statechange',()=>{if(w.state==='installed')chk()})};
  chk();watch(reg.installing);watch(reg.waiting);
  reg.addEventListener('updatefound',()=>{watch(reg.installing);chk()});
  document.addEventListener('visibilitychange',()=>{if(!document.hidden)reg.update().catch(()=>{})});
  reg.update().catch(()=>{})}).catch(()=>{})}'''
    ),

    # 2. Bartender tab button: "Ask AI Bartender" -> "Ask Bartender"
    (
        '''<button class="btn" onclick="askSheet()">Ask AI Bartender</button>''',
        '''<button class="btn" onclick="askSheet()">Ask Bartender</button>'''
    ),

    # 3. Reverse 100-75-50-25-10% shortcut buttons to 10-25-50-75-100%
    (
        '''[[100,'Full 100%'],[75,'3/4 75%'],[50,'Half 50%'],[25,'1/4 25%'],[10,'Low 10%']]''',
        '''[[10,'Low 10%'],[25,'1/4 25%'],[50,'Half 50%'],[75,'3/4 75%'],[100,'Full 100%']]'''
    ),

    # 4. Mobile low-memory camera fix:
    # Remove forced capture="environment" on camera inputs so mobile OS doesn't always force a heavy external camera handoff,
    # and compress slightly lighter (max 480px wide, 0.65 JPEG quality) to reduce RAM & localStorage pressure.
    (
        '''const compress=f=>new Promise((ok,no)=>{const r=new FileReader();r.onerror=no;r.onload=()=>{const im=new Image();im.onerror=no;im.onload=()=>{const w=Math.min(600,im.width),h=Math.round(im.height*w/im.width),c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,w,h);x.drawImage(im,0,0,w,h);ok(c.toDataURL('image/jpeg',.7))};im.src=r.result};r.readAsDataURL(f)});''',
        '''const compress=f=>new Promise((ok,no)=>{const r=new FileReader();r.onerror=no;r.onload=()=>{const im=new Image();im.onerror=no;im.onload=()=>{const w=Math.min(480,im.width),h=Math.round(im.height*w/im.width),c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,w,h);x.drawImage(im,0,0,w,h);ok(c.toDataURL('image/jpeg',.65))};im.src=r.result};r.readAsDataURL(f)});'''
    ),
    (
        '''const photoField=()=>`<div class="ph"><div id="pv">${tmp?`<img src="${tmp}" alt="">`:''}</div><label class="btn s g2">Camera<input type="file" accept="image/*" capture="environment" hidden onchange="pick(this)"></label><label class="btn s g2">Gallery<input type="file" accept="image/*" hidden onchange="pick(this)"></label><button type="button" id="rm_ph_btn" class="btn s g2" ${tmp?'':'hidden'} onclick="clearFormPhoto()">Remove Photo</button></div>`;''',
        '''const photoField=()=>`<div class="ph"><div id="pv">${tmp?`<img src="${tmp}" alt="">`:''}</div><label class="btn s g2">Camera / Photo<input type="file" accept="image/*" hidden onchange="pick(this)"></label><label class="btn s g2">Gallery<input type="file" accept="image/*" hidden onchange="pick(this)"></label><button type="button" id="rm_ph_btn" class="btn s g2" ${tmp?'':'hidden'} onclick="clearFormPhoto()">Remove Photo</button></div>`;'''
    ),
    (
        '''<div class="ph"><label class="btn s">Take Label Photo<input type="file" accept="image/*" capture="environment" hidden onchange="aiLabel(this)"></label><label class="btn s g2">Gallery<input type="file" accept="image/*" hidden onchange="aiLabel(this)"></label></div>''',
        '''<div class="ph"><label class="btn s">Take Label Photo<input type="file" accept="image/*" hidden onchange="aiLabel(this)"></label><label class="btn s g2">Gallery<input type="file" accept="image/*" hidden onchange="aiLabel(this)"></label></div>'''
    ),

    # 5. Ledger Low Stock (10% or 0 qty) + Shopping List (checkbox to shift to shopping list, or ignore/remove from low stock)
    (
        '''['stock','recipes','log','hist'].forEach(k=>db[k]=db[k]||[]);db.upcMap=db.upcMap||{};fixU();''',
        '''['stock','recipes','log','hist','shop','ignoredLow'].forEach(k=>db[k]=db[k]||[]);db.upcMap=db.upcMap||{};fixU();'''
    ),
    (
        '''db={stock:[],recipes:[],log:[],hist:[],upcMap:{}};SV={};commit();toast('All data cleared')''',
        '''db={stock:[],recipes:[],log:[],hist:[],shop:[],ignoredLow:[],upcMap:{}};SV={};commit();toast('All data cleared')'''
    ),
    (
        '''db={stock:d.data.stock||[],recipes:d.data.recipes||[],log:d.data.log||[],hist:d.data.hist||[],upcMap:d.data.upcMap||{}};fixU();commit();toast('Backup imported')''',
        '''db={stock:d.data.stock||[],recipes:d.data.recipes||[],log:d.data.log||[],hist:d.data.hist||[],shop:d.data.shop||[],ignoredLow:d.data.ignoredLow||[],upcMap:d.data.upcMap||{}};fixU();commit();toast('Backup imported')'''
    ),
    (
        '''function fill(id,v){const i=db.stock.find(x=>x.id===id);if(!i)return;i.fillLevel=Math.min(100,Math.max(0,Math.round(+v||0)));commit()}''',
        '''function fill(id,v){const i=db.stock.find(x=>x.id===id);if(!i)return;i.fillLevel=Math.min(100,Math.max(0,Math.round(+v||0)));if(i.fillLevel>10&&db.ignoredLow)db.ignoredLow=db.ignoredLow.filter(x=>x!==id);commit()}'''
    ),
    (
        '''function restock(id){const i=db.stock.find(x=>x.id===id);i.inStock=true;if(qtyOf(i)<1)i.qty=pkOf(i);i.fillLevel=100;hist(i,'Restocked');commit();toast(i.name+' restocked')}''',
        '''function restock(id){const i=db.stock.find(x=>x.id===id);i.inStock=true;if(qtyOf(i)<1)i.qty=pkOf(i);i.fillLevel=100;if(db.ignoredLow)db.ignoredLow=db.ignoredLow.filter(x=>x!==id);if(db.shop)db.shop=db.shop.filter(x=>x.stockId!==id);hist(i,'Restocked');commit();toast(i.name+' restocked')}'''
    ),
    (
        '''function vLedger(){return`<div class="bar"><input type="search" placeholder="Search ledger" value="${esc(F.lq)}" oninput="F.lq=this.value;upd()"><button class="btn" onclick="logForm()">+ Log drink</button></div><div class="bar"><select onchange="F.lt=this.value;upd()">${['',...FTYPES].map(t=>`<option value="${t}" ${t===F.lt?'selected':''}>${t||'All types'}</option>`).join('')}</select>${ddHTML()}<select onchange="F.lr=this.value;upd()">${[['','Any rating'],['5','5 stars'],['4','4+ stars'],['3','3+ stars']].map(([v,l])=>`<option value="${v}" ${v===F.lr?'selected':''}>${l}</option>`).join('')}</select></div><div id="list">${logList()}</div>`}''',
        '''const isLowItem=i=>{if((db.ignoredLow||[]).includes(i.id))return false;if((db.shop||[]).some(s=>s.stockId===i.id))return false;const q=qtyOf(i),f=flOf(i);return q<=0||!i.inStock||(q===1&&f<=10)};
function moveToShop(id){const i=db.stock.find(x=>x.id===id);if(!i)return;db.shop=db.shop||[];if(!db.shop.some(s=>s.stockId===id))db.shop.push({id:uid(),stockId:i.id,name:i.name,brand:i.brand||'',size:i.size||'',checked:false,addedAt:Date.now()});commit();toast(i.name+' shifted to Shopping List')}
function ignoreLow(id){db.ignoredLow=db.ignoredLow||[];if(!db.ignoredLow.includes(id))db.ignoredLow.push(id);commit()}
function addShopManual(){const el=$('#sh_in'),n=el?el.value.trim():'';if(!n)return toast('Enter an item name');db.shop=db.shop||[];db.shop.push({id:uid(),stockId:'',name:n,brand:'',size:'',checked:false,addedAt:Date.now()});el.value='';commit()}
function toggleShopChk(id){const s=(db.shop||[]).find(x=>x.id===id);if(!s)return;s.checked=!s.checked;save();render()}
function removeShopItem(id){db.shop=(db.shop||[]).filter(x=>x.id!==id);commit()}
function clearCheckedShop(){db.shop=(db.shop||[]).filter(x=>!x.checked);commit()}
function restockCheckedShop(){const done=(db.shop||[]).filter(x=>x.checked);if(!done.length)return toast('Check items first');done.forEach(s=>{if(s.stockId){const i=db.stock.find(x=>x.id===s.stockId);if(i){i.inStock=true;if(qtyOf(i)<1)i.qty=pkOf(i);i.fillLevel=100;if(db.ignoredLow)db.ignoredLow=db.ignoredLow.filter(x=>x!==i.id);hist(i,'Restocked')}}});db.shop=(db.shop||[]).filter(x=>!x.checked);commit();toast(done.length+' item'+(done.length>1?'s':'')+' restocked')}
function lowStockHTML(){const L=db.stock.filter(isLowItem);return`<h2>Low Stock (≤10% or 0 Qty) (${L.length})</h2><div class="card">${L.length?L.map(i=>`<div class="mrow" style="grid-template-columns:1fr auto auto"><span><b>${esc(i.name)}</b><br><small class="mut">${qtyOf(i)<=0||!i.inStock?'Out of stock (0 qty)':`Low fill (${flOf(i)}%)`}${i.size?' · '+esc(i.size):''}</small></span><label class="chk" style="margin:0"><input type="checkbox" aria-label="Shift ${esc(i.name)} to shopping list" onchange="moveToShop('${i.id}')"> Shop</label><button type="button" class="btn s g2" onclick="ignoreLow('${i.id}')">Ignore</button></div>`).join(''):empty('No low stock items at 10% or 0 quantity.')}</div>`}
function shopListHTML(){const S=db.shop||[];return`<h2>Shopping List (${S.length})</h2><div class="card"><div class="bar"><input id="sh_in" type="text" placeholder="Add item to shopping list" onkeydown="if(event.key==='Enter')addShopManual()"><button type="button" class="btn s" onclick="addShopManual()">+ Add</button></div>${S.length?S.map(s=>`<div class="mrow" style="grid-template-columns:auto 1fr auto"><input type="checkbox" style="width:22px;height:22px;accent-color:#D4A037" ${s.checked?'checked':''} onchange="toggleShopChk('${s.id}')" aria-label="Mark ${esc(s.name)} done"><span style="${s.checked?'text-decoration:line-through;opacity:.6':''}">${esc(s.name)}${s.brand?' <small class="mut">· '+esc(s.brand)+'</small>':''}${s.size?' <small class="mut">('+esc(s.size)+')</small>':''}</span><button type="button" class="btn s g2" onclick="removeShopItem('${s.id}')">×</button></div>`).join('')+`<div class="row"><button type="button" class="btn s" onclick="restockCheckedShop()">Restock Checked</button><button type="button" class="btn s g2" onclick="clearCheckedShop()">Clear Checked</button></div>`:empty('Shopping list is empty. Check items from Low Stock or add one above.')}</div>`}
function vLedger(){return`${lowStockHTML()}${shopListHTML()}<h2>Tasting Log</h2><div class="bar"><input type="search" placeholder="Search ledger" value="${esc(F.lq)}" oninput="F.lq=this.value;upd()"><button class="btn" onclick="logForm()">+ Log drink</button></div><div class="bar"><select onchange="F.lt=this.value;upd()">${['',...FTYPES].map(t=>`<option value="${t}" ${t===F.lt?'selected':''}>${t||'All types'}</option>`).join('')}</select>${ddHTML()}<select onchange="F.lr=this.value;upd()">${[['','Any rating'],['5','5 stars'],['4','4+ stars'],['3','3+ stars']].map(([v,l])=>`<option value="${v}" ${v===F.lr?'selected':''}>${l}</option>`).join('')}</select></div><div id="list">${logList()}</div>`}`'''
    )
]

applied = 0
for old, new in replacements:
    assert old in html, f"Could not find block starting with: {old[:80]}"
    html = html.replace(old, new, 1)
    applied += 1

with open('index_updated.html', 'w', encoding='utf-8') as f:
    f.write(html)

print(f"Successfully applied {applied}/{len(replacements)} patches to index_updated.html")