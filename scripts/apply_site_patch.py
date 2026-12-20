from pathlib import Path
p = Path("index.html")
s = p.read_text(encoding="utf-8")
def replace_once(old, new, label):
    global s
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"Expected exactly one {label}; found {n}. No page changes made.")
    s = s.replace(old, new, 1)

old_bar = """.bar{position:absolute;left:4%;right:4%;top:9px;height:7px;border-radius:4px;background:linear-gradient(#f4f3f0,#b9b7b1 38%,#77756f 70%,#a3a19b);box-shadow:0 5px 8px -3px rgba(20,16,8,.28)}
.bar:before,.bar:after{content:"";position:absolute;top:-6px;width:9px;height:19px;border-radius:3px;background:linear-gradient(90deg,#8d8b85,#e4e3df 45%,#7d7b75)}
.bar:before{left:-4px}.bar:after{right:-4px}"""
new_bar = """.bar{position:absolute;left:18px;right:18px;top:9px;height:11px;border:1px solid rgba(64,64,59,.65);border-radius:9px;background:linear-gradient(180deg,#fff 0%,#deded8 14%,#a7a7a0 31%,#5f605a 53%,#92938c 70%,#f7f6f1 100%);box-shadow:0 2px 2px rgba(255,255,255,.9) inset,0 4px 5px rgba(0,0,0,.28),0 8px 12px -7px rgba(0,0,0,.4);z-index:1}
.bar:before,.bar:after{content:"";position:absolute;top:-7px;width:12px;height:38px;border:1px solid #777870;border-radius:5px;background:linear-gradient(90deg,#4f504a 0%,#999a92 22%,#f4f4ee 48%,#85867e 74%,#484943 100%);box-shadow:0 2px 5px rgba(0,0,0,.3);z-index:-1}
.bar:before{left:-12px}.bar:after{right:-12px}"""
replace_once(old_bar, new_bar, "metal rail CSS")

old_css = """.tryon-modal{position:fixed;inset:0;z-index:1000;display:none;align-items:center;justify-content:center;padding:18px;background:rgba(15,14,12,.72)}
.tryon-modal.open{display:flex}
.tryon-panel{position:relative;width:min(100%,440px);max-height:90vh;overflow:auto;background:var(--bg);color:var(--ink);padding:26px;border-radius:18px;text-align:center;box-shadow:0 20px 70px #0005}
.tryon-panel h2{font:italic 30px var(--serif);font-weight:400;margin:4px 0 8px}
.tryon-panel p{font-size:13px;color:var(--mute);line-height:1.55;margin:0 0 16px}
.tryon-close{position:absolute;right:14px;top:12px;border:0;background:none;font-size:26px;cursor:pointer;color:var(--ink)}
.tryon-pick{display:inline-flex;align-items:center;justify-content:center;min-height:44px;padding:0 22px;border-radius:999px;background:var(--ink);color:var(--bg);font-size:11px;letter-spacing:.12em;text-transform:uppercase;cursor:pointer}
.tryon-preview{display:none;width:100%;max-height:48vh;object-fit:contain;margin:18px auto 0;border:1px solid var(--line);border-radius:12px;background:#fff}
.tryon-remove{display:none;margin:12px auto 0;border:0;background:none;text-decoration:underline;color:var(--mute);cursor:pointer;font:inherit;font-size:12px}
.tryon-note{font-size:11px!important;margin-top:14px!important}
@media(max-width:480px){.tryon-panel{padding:24px 18px}}"""
new_css = """.tryon-modal{position:fixed;inset:0;z-index:1000;display:none;align-items:center;justify-content:center;padding:16px;background:rgba(13,13,12,.78);backdrop-filter:blur(5px)}
.tryon-modal.open{display:flex}
.tryon-panel{position:relative;width:min(100%,460px);max-height:92vh;overflow:auto;background:#f5f2ec;color:#17160f;padding:34px 28px 26px;border:1px solid rgba(255,255,255,.65);border-radius:3px;text-align:center;box-shadow:0 24px 80px #0007}
.tryon-panel h2{font:italic 36px var(--serif);font-weight:400;margin:5px 0 9px}
.tryon-eyebrow{font-size:9px!important;letter-spacing:.24em;text-transform:uppercase;color:#827d72!important;margin:0 0 8px!important}
.tryon-intro{font-size:13px;color:#777267;line-height:1.6;margin:0 0 24px}
.tryon-close{position:absolute;right:15px;top:10px;border:0;background:none;font-size:28px;cursor:pointer;color:#777267}
.tryon-upload,.tryon-generate{display:flex;align-items:center;justify-content:center;gap:10px;width:100%;min-height:54px;padding:0 20px;border:1px solid #17160f;background:#17160f;color:#f5f2ec;font-size:11px;font-weight:650;letter-spacing:.14em;text-transform:uppercase;cursor:pointer}
.tryon-upload span{font-size:20px;font-weight:300}
.tryon-upload:active,.tryon-generate:active{transform:translateY(1px)}
.tryon-generate{margin-top:13px;background:transparent;color:#17160f}
.tryon-generate:disabled{opacity:.38;cursor:not-allowed}
.tryon-guidance{font-size:11px!important;color:#898477!important;line-height:1.5;margin:13px 0 0!important}
.tryon-preview,.tryon-result{display:none;width:100%;max-height:40vh;object-fit:contain;margin:18px auto 0;border:1px solid #ded9cf;background:#fff}
.tryon-note{font-size:11px!important;color:#777267!important;line-height:1.5;margin:14px 0 0!important}
.tryon-result{max-height:58vh}
@media(max-width:480px){.tryon-panel{padding:32px 18px 22px}.tryon-panel h2{font-size:32px}}"""
replace_once(old_css, new_css, "try-on CSS")

m0 = s.find('<div class="tryon-modal" id="tryonModal"')
m1 = s.find('\n<script type="application/json" id="manifest">', m0)
if m0 < 0 or m1 < 0:
    raise SystemExit("Try-on modal boundaries not found; no page changes made.")
modal = """<div class="tryon-modal" id="tryonModal" role="dialog" aria-modal="true" aria-labelledby="tryonTitle">
<div class="tryon-panel">
<button class="tryon-close" id="tryonClose" type="button" aria-label="Close">×</button>
<p class="tryon-eyebrow">THE RAIL · VIRTUAL FITTING</p>
<h2 id="tryonTitle">See it on you.</h2>
<p class="tryon-intro">Upload a full-body photo. We'll put the selected shirt on you.</p>
<label class="tryon-upload" for="tryonPhoto"><span aria-hidden="true">↑</span> Upload my photo</label>
<input id="tryonPhoto" type="file" accept="image/jpeg,image/png,image/webp" hidden>
<p class="tryon-guidance">For the best result, stand alone and keep your full body visible.</p>
<img id="tryonUserPreview" class="tryon-preview" alt="Your uploaded photo">
<button class="tryon-generate" id="wearoGenerate" type="button" disabled>Generate my look</button>
<p class="tryon-note" id="wearoStatus" aria-live="polite">Your photo is processed to create the try-on.</p>
<img id="tryonResult" class="tryon-result" alt="Your virtual try-on result">
</div></div>"""
s = s[:m0] + modal + s[m1:]

script_start = s.rfind("<script>\n(function(){\n  'use strict';\n  const modal=")
script_end = s.find("\n</script>\n</body>", script_start)
if script_start < 0 or script_end < 0:
    raise SystemExit("Old Wearo widget script not found; no page changes made.")
js = r"""<script>
(function(){
'use strict';
const modal=document.getElementById('tryonModal'),open=document.getElementById('tryonOpen'),close=document.getElementById('tryonClose');
const photoInput=document.getElementById('tryonPhoto'),preview=document.getElementById('tryonUserPreview'),result=document.getElementById('tryonResult');
const generate=document.getElementById('wearoGenerate'),status=document.getElementById('wearoStatus'),productImage=document.getElementById('tryonProductImage');
let userPhotoData='',busy=false;
function hide(){modal.classList.remove('open');}
function syncProduct(){const active=document.querySelector('.g[aria-current="true"] img.rs')||document.querySelector('.g img.rs');if(active&&active.src)productImage.src=active.src;}
function resizePhoto(file){return new Promise(function(resolve,reject){const url=URL.createObjectURL(file),img=new Image();img.onload=function(){const max=1100,scale=Math.min(1,max/Math.max(img.naturalWidth,img.naturalHeight)),canvas=document.createElement('canvas');canvas.width=Math.max(1,Math.round(img.naturalWidth*scale));canvas.height=Math.max(1,Math.round(img.naturalHeight*scale));const ctx=canvas.getContext('2d');ctx.fillStyle='#fff';ctx.fillRect(0,0,canvas.width,canvas.height);ctx.drawImage(img,0,0,canvas.width,canvas.height);URL.revokeObjectURL(url);resolve(canvas.toDataURL('image/jpeg',0.74));};img.onerror=function(){URL.revokeObjectURL(url);reject(new Error('Could not open this photo. Please choose another image.'));};img.src=url;});}
syncProduct();
const stage=document.getElementById('stage');
if(stage&&window.MutationObserver)new MutationObserver(syncProduct).observe(stage,{subtree:true,attributes:true,attributeFilter:['aria-current']});
open.addEventListener('click',function(){syncProduct();modal.classList.add('open');});
close.addEventListener('click',hide);
modal.addEventListener('click',function(e){if(e.target===modal)hide();});
document.addEventListener('keydown',function(e){if(e.key==='Escape')hide();});
photoInput.addEventListener('change',async function(){const file=photoInput.files&&photoInput.files[0];if(!file)return;if(!/^image\/(jpeg|png|webp)$/.test(file.type)){status.textContent='Please choose a JPG, PNG or WEBP photo.';return;}if(file.size>15*1024*1024){status.textContent='Please choose a photo smaller than 15 MB.';return;}generate.disabled=true;status.textContent='Preparing your photo…';try{userPhotoData=await resizePhoto(file);preview.src=userPhotoData;preview.style.display='block';result.style.display='none';generate.disabled=false;status.textContent='Your photo is ready. Generate your look when you are ready.';}catch(err){userPhotoData='';status.textContent=err.message||'Could not read this photo.';}});
generate.addEventListener('click',async function(){if(busy||!userPhotoData)return;syncProduct();if(!productImage.src){status.textContent='Please select a shirt first.';return;}busy=true;generate.disabled=true;status.textContent='Creating your look… This may take a minute or two.';result.style.display='none';try{const response=await fetch('/api/tryon',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({userPhoto:userPhotoData,productImage:productImage.src,clothingType:'T-shirt'})});const data=await response.json().catch(function(){return {};});if(!response.ok||!data.success||!data.resultUrl)throw new Error(data.error||data.message||'Try-on failed. Please try again.');result.onload=function(){status.textContent='Your new look is ready.';};result.onerror=function(){status.textContent='The result was created, but its image could not be displayed.';};result.src=data.resultUrl;result.style.display='block';}catch(err){status.textContent=err.message||'Something went wrong. Please try again.';}finally{busy=false;generate.disabled=!userPhotoData;}});
})();
</script>"""
s = s[:script_start] + js + s[script_end+9:]

for marker in ("id=\"tryonPhoto\"", "fetch('/api/tryon'", ".bar{position:absolute;left:18px;right:18px", "requestAnimationFrame"):
    if marker not in s:
        raise SystemExit("Validation failed: " + marker)
if "TryOnWidget" in s or "wearoKey" in s:
    raise SystemExit("Old widget/API-key prompt remains; refusing to write.")
if len(__import__("re").findall(r'class="g[ "]', s)) != 8:
    raise SystemExit("Shirt count check failed; refusing to write.")

# Egyptian Arabic is the default site language. Preserve club names, products, images and animation.
translations = [
    ('<html lang="en">', '<html lang="ar-EG" dir="rtl">'),
    ('<title>The Rail — football shirts</title>', '<title>The Rail — تيشيرتات كورة</title>'),
    ('<meta name="description" content="Eight football shirts on a rail. Browse the rail and each shirt turns to face you.">', '<meta name="description" content="اختار تيشيرتك المفضل وجرّبه على صورتك مع The Rail.">'),
    ('<header><b>The Rail</b><span>8 shirts</span></header>', '<header><b>The Rail</b><span>٨ تيشيرتات</span></header>'),
    ('aria-label="Shirts on the rail. Use left and right arrow keys to browse."', 'aria-label="تيشيرتات على الحامل. استخدم الأسهم للتنقل."'),
    ('Shop the collection', 'تسوّق المجموعة'),
    ('Try your photo', 'جرّب التيشيرت على صورتك'),
    ('aria-label="Previous shirt"', 'aria-label="التيشيرت اللي قبله"'),
    ('aria-label="Next shirt"', 'aria-label="التيشيرت اللي بعده"'),
    ('Move across the rail to turn a shirt · click it to see the back', 'حرّك على الحامل عشان تلف التيشيرت · دوس عليه عشان تشوف ضهره'),
    ('Swipe to browse · tap the shirt to see the back', 'اسحب عشان تتصفح · دوس على التيشيرت عشان تشوف ضهره'),
    ('aria-label="Close"', 'aria-label="إغلاق"'),
    ('THE RAIL · VIRTUAL FITTING', 'THE RAIL · تجربة التيشيرت'),
    ('See it on you.', 'شوفه عليك'),
    ("Upload a full-body photo. We'll put the selected shirt on you.", 'ارفع صورة واضحة ليك، وهنجرّب عليها التيشيرت اللي اخترته.'),
    ('Upload my photo', 'ارفع صورتي'),
    ('For the best result, stand alone and keep your full body visible.', 'عشان النتيجة تطلع أحسن، خليك لوحدك وخلي جسمك كله ظاهر في الصورة.'),
    ('Your uploaded photo', 'صورتك اللي رفعتها'),
    ('Generate my look', 'ورّيني اللوك'),
    ('Your photo is processed to create the try-on.', 'هنستخدم صورتك عشان نعمل تجربة التيشيرت.'),
    ('Your virtual try-on result', 'نتيجة تجربة التيشيرت'),
    ('Please choose a JPG, PNG or WEBP photo.', 'اختار صورة بصيغة JPG أو PNG أو WEBP.'),
    ('Please choose a photo smaller than 15 MB.', 'اختار صورة حجمها أقل من 15 ميجابايت.'),
    ('Preparing your photo…', 'بنجهّز صورتك…'),
    ('Your photo is ready. Generate your look when you are ready.', 'صورتك جاهزة. دوس «ورّيني اللوك» لما تكون جاهز.'),
    ('Could not open this photo. Please choose another image.', 'مش قادرين نفتح الصورة دي. جرّب صورة تانية.'),
    ('Could not read this photo.', 'مش قادرين نقرأ الصورة دي. جرّب صورة تانية.'),
    ('Creating your look… This may take a minute or two.', 'بنجهّز اللوك بتاعك… الموضوع ممكن ياخد دقيقة أو دقيقتين.'),
    ('Please select a shirt first.', 'اختار تيشيرت الأول.'),
    ('Try-on failed. Please try again.', 'التجربة ماكملتش. جرّب تاني.'),
    ('Your new look is ready.', 'اللوك بتاعك جاهز!'),
    ('The result was created, but its image could not be displayed.', 'النتيجة اتعملت، بس الصورة مش ظاهرة.'),
    ('Something went wrong. Please try again.', 'حصلت مشكلة. جرّب تاني.')
]
for old, new in translations:
    if old not in s:
        raise SystemExit("Expected language text not found: " + old)
    s = s.replace(old, new, 1)

style_end = '</style>'
if style_end not in s:
    raise SystemExit("Style end marker not found")
s = s.replace(style_end, """
html[lang="ar-EG"] body{font-family:Tahoma,Arial,sans-serif}
html[lang="ar-EG"] header{letter-spacing:0;text-transform:none}
html[lang="ar-EG"] .league,html[lang="ar-EG"] .cta,html[lang="ar-EG"] .tryon-trigger,
html[lang="ar-EG"] .tryon-eyebrow,html[lang="ar-EG"] .tryon-upload,html[lang="ar-EG"] .tryon-generate{letter-spacing:0;text-transform:none}
html[lang="ar-EG"] .name{font-family:Tahoma,Arial,sans-serif;font-style:normal}
html[lang="ar-EG"] .tryon-panel{direction:rtl}
""" + style_end, 1)

p.write_text(s, encoding="utf-8")
print("Patched index.html safely; 8 shirt elements and animation retained.")
