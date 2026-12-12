import json,re,os,zipfile
p='/mnt/data/nutri_v6/catalogo-alimentos-v1.json'; d=json.load(open(p))
# Estimated edible piece measures for commonly portioned foods; retain existing definitions.
units={
'Queso port salut light':('feta',25,'g'),'Queso cremoso':('feta',30,'g'),'Queso untable descremado':('cucharada',20,'g'),
'Yogur griego natural entero':('pote',190,'g'),'Ricota magra':('cucharada',30,'g'),'Queso mozzarella':('feta',25,'g'),'Queso parmesano rallado':('cucharada',10,'g'),'Queso azul':('trozo',30,'g'),
'Pan integral':('rodaja',30,'g'),'Galletas de arroz sin sal':('galleta',9,'g'),'Papa, cruda':('papa mediana',150,'g'),'Papa, hervida':('papa mediana',150,'g'),'Papa al horno':('papa mediana',150,'g'),'Batata, cruda':('batata mediana',180,'g'),'Batata, hervida':('batata mediana',180,'g'),
'Choclo en granos hervido':('taza',160,'g'),'Arvejas hervidas':('taza',160,'g'),
'Pomelo':('pomelo mediano',230,'g'),'Ciruela fresca':('ciruela',65,'g'),'Mango':('mango mediano',200,'g'),'Papaya':('taza en cubos',140,'g'),'Arándanos frescos':('taza',145,'g'),
'Pasas de uva negras':('cucharada',10,'g'),'Pasas de uva rubias':('cucharada',10,'g'),'Ciruelas pasas':('ciruela pasa',9.5,'g'),'Dátiles secos':('dátil',24,'g'),'Damascos secos':('damasco seco',8,'g'),'Higos secos':('higo seco',20,'g'),'Arándanos deshidratados azucarados':('cucharada',10,'g'),'Pasas de Corinto':('cucharada',10,'g'),
'Almendras':('almendra',1.2,'g'),'Nueces':('nuez',5,'g'),'Maní tostado sin sal':('puñado',30,'g'),'Castañas de cajú':('castaña',1.6,'g'),'Pistachos':('pistacho',0.6,'g'),
'Miel':('cucharada',21,'g'),'Dulce de leche':('cucharada',20,'g'),'Mermelada común':('cucharada',20,'g'),'Chocolate amargo 70-85% cacao':('cuadrado',10,'g'),'Chocolate amargo 70-85%':('cuadrado',10,'g'),'Azúcar':('cucharadita',4,'g'),'Azúcar mascabo':('cucharadita',4,'g'),'Cacao amargo en polvo':('cucharada',5,'g'),
'Puré de tomate':('taza',245,'g'),'Champiñones':('champiñón mediano',18,'g'),'Pepino':('pepino mediano',300,'g'),'Remolacha hervida':('remolacha mediana',100,'g'),'Acelga hervida':('taza',175,'g'),'Espárragos hervidos':('espárrago',16,'g'),'Zapallo anco al horno':('taza',205,'g'),
'Leche semidescremada':('vaso',200,'ml'),'Leche chocolatada':('vaso',200,'ml'),'Yogur bebible descremado':('botella individual',190,'ml'),
'Galletitas integrales':('unidad',10,'g'),'Tortilla de trigo tipo rapidita':('unidad',40,'g'),'Aceitunas verdes':('aceituna',4,'g'),
'Pan de salvado':('rodaja',30,'g'),'Pan francés tipo miñón':('miñón',50,'g'),'Harina de trigo común':('taza',120,'g'),'Harina integral de trigo':('taza',120,'g'),'Harina de avena':('taza',90,'g'),
}
for f in d['foods']:
    if not f.get('pieceQty') and f['name'] in units:
        label,qty,base=units[f['name']]; f.update(pieceLabel=label,pieceQty=qty,pieceBaseUnit=base,pieceUnit='unidad',pieceWeightG=qty if base=='g' else None)
# write clean JSON
json.dump(d,open(p,'w'),ensure_ascii=False,indent=2)

p='/mnt/data/nutri_v6/app.js'; s=open(p).read()
# event wire edit button
s=s.replace('document.querySelectorAll("[data-item-del]").forEach(b=>b.onclick=()=>dropItem(+b.dataset.meal,+b.dataset.item));','document.querySelectorAll("[data-item-del]").forEach(b=>b.onclick=()=>dropItem(+b.dataset.meal,+b.dataset.item));document.querySelectorAll("[data-item-edit]").forEach(b=>b.onclick=()=>editFoodItem(+b.dataset.meal,+b.dataset.item));')
# replace meal row button markup
old='''return `<div class="foodrow"><span>${esc(f.name)} · ${qtyLabel}</span><span>${(f.kcal*z).toFixed(0)} kcal <button class="tiny" data-item-del data-meal="${i}" data-item="${j}">×</button></span></div>`'''
new='''const baseQty=baseQuantity(it,f);const macro=`${(f.kcal*z).toFixed(0)} kcal · P ${(f.protein*z).toFixed(1)} · C ${(f.carbs*z).toFixed(1)} · G ${(f.fat*z).toFixed(1)}`;return `<div class="foodrow"><span><b>${esc(f.name)}</b><small>${qtyLabel}${it.qtyUnit==="unidad"?` · ${baseQty.toFixed(0)} ${esc(f.pieceBaseUnit||f.unit||"g")}`:""}</small><small>${macro}</small></span><span class="actions"><button class="tiny" data-item-edit data-meal="${i}" data-item="${j}" aria-label="Modificar cantidad">Editar</button><button class="tiny" data-item-del data-meal="${i}" data-item="${j}" aria-label="Quitar alimento">×</button></span></div>`'''
assert old in s
s=s.replace(old,new)
# replace addFood function up to moveMeal
start=s.index('async function addFood(i){'); end=s.index('async function moveMeal',start)
newfunc=r'''function baseQuantity(it,f){return it.qtyUnit==="unidad"&&f.pieceQty?it.qty*Number(f.pieceQty):it.qty}
function quantityEditorMarkup(f,it){const hasPiece=!!(f.pieceQty&&Number(f.pieceQty)>0);return `<div class="field"><label>Alimento</label><select name="food" id="editFoodSelect">${[f].map(x=>`<option value="${x.id}">${esc(x.name)}</option>`).join("")}</select></div><div class="field"><label>Unidad de medida</label><select name="qtyUnit" id="qtyUnit"><option value="base">${esc(f.unit||"g")}</option>${hasPiece?`<option value="unidad">${esc(f.pieceLabel||"unidad")}(es)</option>`:""}</select></div><div class="field"><label>Cantidad (<span id="qtyLabel">${esc(f.unit||"g")}</span>)</label><input name="qty" id="qtyInput" type="number" min="0.1" step="0.1" value="${it?it.qty:(hasPiece?1:(f.refQty??100))}" required></div><article class="panel" id="liveNutrition"></article><p class="muted" id="foodRef"></p>`}
function wireQuantityEditor(f,it){const form=$("#af"),unitSel=$("#qtyUnit"),qty=$("#qtyInput");if(it?.qtyUnit)unitSel.value=it.qtyUnit;else unitSel.value=f.pieceQty?"unidad":"base";const update=()=>{const u=unitSel.value,n=Math.max(0,Number(qty.value)||0),base=u==="unidad"&&f.pieceQty?n*Number(f.pieceQty):n,z=base/(f.refQty??100);$("#qtyLabel").textContent=u==="unidad"?(f.pieceLabel||"unidad"):(f.unit||"g");$("#foodRef").textContent=u==="unidad"?`Equivalencia: ${n} ${f.pieceLabel||"unidad"}(es) = ${base.toFixed(1)} ${f.pieceBaseUnit||f.unit||"g"}.`:`Peso/cantidad seleccionada: ${base.toFixed(1)} ${f.unit||"g"}.`;$("#liveNutrition").innerHTML=`<b>Macros calculados para esta cantidad</b><p>${(f.kcal*z).toFixed(1)} kcal</p><p>Proteínas ${(f.protein*z).toFixed(1)} g · Carbohidratos ${(f.carbs*z).toFixed(1)} g</p><p>Grasas ${(f.fat*z).toFixed(1)} g · Fibra ${(Number(f.fiber||0)*z).toFixed(1)} g</p>`};unitSel.onchange=update;qty.oninput=update;update()}
async function addFood(i){let f=await all("foods");if(!f.length){toast("Primero cargá alimentos");return}modal("Agregar alimento",`<form id="af">${quantityEditorMarkup(f[0],null)}<button class="primary">Agregar al plan</button></form>`);const sel=$("#editFoodSelect");sel.innerHTML=f.map(x=>`<option value="${x.id}">${esc(x.name)}</option>`).join("");const change=()=>{const food=f.find(x=>x.id===+sel.value);$("#af").innerHTML=quantityEditorMarkup(food,null)+`<button class="primary">Agregar al plan</button>`;wireQuantityEditor(food,null);$("#af").onsubmit=submit};sel.onchange=change;let selected=f[0];wireQuantityEditor(selected,null);async function submit(e){e.preventDefault();let d=Object.fromEntries(new FormData(e.target));plan.meals[i].items.push({foodId:+d.food,qty:+d.qty,qtyUnit:d.qtyUnit});await savePlan();editPlan()}$("#af").onsubmit=submit}
async function editFoodItem(i,j){const foods=await all("foods"),it=plan.meals[i].items[j],f=foods.find(x=>x.id===it.foodId);if(!f)return;modal("Modificar alimento",`<form id="af">${quantityEditorMarkup(f,it)}<button class="primary">Guardar cambios</button></form>`);wireQuantityEditor(f,it);$("#af").onsubmit=async e=>{e.preventDefault();const d=Object.fromEntries(new FormData(e.target));plan.meals[i].items[j]={...it,foodId:+d.food,qty:+d.qty,qtyUnit:d.qtyUnit};await savePlan();editPlan();toast("Cantidad actualizada")}}
'''
s=s[:start]+newfunc+s[end:]
open(p,'w').write(s)
