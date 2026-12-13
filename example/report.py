"""Build a self-contained report from the two fixture pages."""
from pathlib import Path
from html import escape
from compare import compare

rows = compare()
cards = []
for item in rows:
    name = "Arc Supply" if item["store"] == "arc" else "Elm Market"
    amount = item["price"]
    total = item["total"]
    warranty = escape(item["warranty"] or "Not listed")
    cards.append(f"""
    <section data-price="{amount}" data-total="{total}">
    <div class="head"><h2>{name}</h2><strong>Lower cost</strong></div>
    <b>PKR {total:,}</b>
    <dl><dt>Item</dt><dd>{amount:,}</dd><dt>Delivery</dt><dd>{item['delivery']:,}</dd>
    <dt>Warranty</dt><dd>{warranty}</dd></dl>
    <small>{escape(item['raw_code'])} &nbsp; → &nbsp; {escape(item['model'])}</small>
    </section>""")
page = """<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Pricegram · Beam Mini</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#f1f2ec;font:17px "Segoe UI",sans-serif;color:#112b30}
main{max-width:950px;margin:auto;padding:34px}header,.head,nav,footer{display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap}
header{font-weight:700;color:#105750;font-size:21px}header span,small{font:14px Consolas,monospace;letter-spacing:.05em}
h1{font-size:clamp(28px,5vw,42px);letter-spacing:-.04em;margin:0}h2{font-size:21px;margin:0}
nav{margin:35px 0 22px}button{font:600 15px "Segoe UI",sans-serif;padding:9px 16px;background:white;border:none;cursor:pointer;color:inherit;border-radius:6px}
button[aria-pressed=true]{background:#124d4a;color:white}#offers{display:grid;grid-template-columns:1fr 1fr;gap:16px}
section{background:white;border:2px solid transparent;border-radius:14px;padding:24px}
section.low{border-color:#127467}strong{font-size:13px;background:#d5f4df;padding:5px 9px;border-radius:16px;color:#125843;visibility:hidden}
.low strong{visibility:visible}b{display:block;font-size:34px;margin-top:20px;font-variant-numeric:tabular-nums}
dl{border-top:1px solid #dadfd8;padding-top:15px;display:grid;grid-template-columns:auto auto;gap:9px}dd{text-align:right;font-weight:600;margin:0}small{color:#4b656a}footer{margin-top:20px;font-size:16px}
#result{font-weight:650} @media(max-width:650px){main{padding:18px}#offers{grid-template-columns:1fr}section{padding:15px}}
</style>
<main><header>Pricegram <span>FICTIONAL OFFERS / BM20</span></header>
<nav><h1>Beam Mini desk lamp</h1><div><button data-mode="price">Item only</button>
<button data-mode="total">With delivery</button></div></nav>
<div id="offers">""" + "".join(cards) + """</div>
<footer><div id="result" role="status"></div><span>Missing warranty details stay unknown.</span></footer>
</main>
<script>
const cards=[...document.querySelectorAll('section')],buttons=[...document.querySelectorAll('button')];
function update(key){
 const values=cards.map(x=>Number(x.dataset[key]));
 const low=Math.min(...values);
 cards.forEach((card,i)=>{
 card.classList.toggle('low',values[i]===low);
 card.querySelector('b').textContent='PKR '+values[i].toLocaleString('en-US');
 });
 buttons.forEach(b=>b.setAttribute('aria-pressed',b.dataset.mode===key));
 document.querySelector('#result').textContent=cards[values.indexOf(low)].querySelector('h2').textContent+' costs PKR '+(Math.max(...values)-low)+' less'+(key==='price'?' before delivery.':' delivered.');
}
buttons.forEach(b=>b.onclick=()=>update(b.dataset.mode));update('total');
</script></html>"""
Path(__file__).with_name("comparison.html").write_text(page, encoding="utf8")
