import re, json, os, html, random, math
SRC='/home/andres/Helios/titration/docs/design/mockups/conversation-first/project/Library.dc.html'
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(HERE,'project'); STAGE=os.path.join(HERE,'stage')
s=open(SRC).read()
s=re.sub(r'<img class="brand__logo"[^>]*>','<span class="brand__logo" style="display:block;border-radius:50%;background:linear-gradient(135deg,var(--accent),var(--series-4))"></span>',s)
s=s.replace('<a class="nav-item nav-item--on" aria-current="page" href="#">','<a class="nav-item" href="#">')
TR_IC='<svg class="icon" viewBox="0 0 16 16" aria-hidden="true"><path d="M2.5 4h6M6 8h7.5M4 12h5"/></svg>'
s=s.replace('<nav class="nav" aria-label="Setup">','<nav class="nav" aria-label="Setup">\n        <a class="nav-item nav-item--on" aria-current="page" href="Main.dc.html">'+TR_IC+'<span class="nav-item__label">Study</span></a>')
i=s.find('<div class="cv-content">'); j=s.find('</main>'); k=s.find('<script type="text/x-dc"')
PRE,MID=s[:i],s[j:k]

CSS='''
.tr-top{display:flex;align-items:flex-start;justify-content:space-between;gap:24px;margin-bottom:22px}
.tr-top__tools{display:flex;align-items:center;gap:14px;flex:none;white-space:nowrap}
.tr-figs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0 32px;margin:0 0 22px}
.tr-figs dt{font-size:12px;color:var(--muted)}
.tr-figs dd{margin:2px 0 0;font-size:34px;font-weight:600;line-height:40px;letter-spacing:-.6px;color:var(--text-strong);font-variant-numeric:tabular-nums}
.tr-figs dd small{margin-left:8px;font-size:12px;font-weight:500;letter-spacing:0;color:var(--muted)}
.tr-sky{margin:0}
.tr-sky svg{display:block;width:100%;height:auto}
.tr-sky text{font-family:var(--font-sans);font-size:11px;fill:var(--muted);font-variant-numeric:tabular-nums}
.tr-sky .day{font-size:12px;font-weight:600;fill:var(--text-strong)}
.tr-sky{margin-top:6px}
.tr-sky .gl{stroke:var(--muted);stroke-width:1;stroke-dasharray:1 6;stroke-linecap:round;opacity:.55}
.tr-sky .md{stroke:var(--text-strong);stroke-width:1;stroke-dasharray:3 4}
.tr-sky .mdt{fill:var(--text-strong);font-weight:600}
.tr-cols{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.2fr);gap:0 48px;align-items:start}
.tr-h{display:flex;align-items:baseline;gap:10px;margin:0 0 4px;font-size:15px;font-weight:600;color:var(--text-strong)}
.tr-h span{font-size:12px;font-weight:500;color:var(--muted)}
.tr-h button{margin-left:auto;border:0;background:none;padding:0;font:inherit;font-size:12px;font-weight:500;color:var(--accent-text);cursor:pointer}
.tr-th,.tr-tool{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr) 90px;gap:0 18px;align-items:center}
.tr-th{padding:8px 0;font-size:11px;color:var(--muted);border-bottom:1px solid var(--surface-border)}
.tr-tool{width:100%;height:40px;padding:0;border:0;border-bottom:1px solid var(--surface-border);background:none;font:inherit;font-size:12px;color:var(--text);text-align:left;cursor:pointer;font-variant-numeric:tabular-nums}
.tr-tool code{font-family:var(--font-mono);font-size:12px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.tr-tool .c{display:grid;grid-template-columns:74px minmax(0,1fr);gap:8px;align-items:center}
.tr-tool b{font-weight:500;text-align:right;color:var(--text)}
.tr-tool .c span small{color:var(--muted);font-size:11px}
.tr-tool .c i{display:block;height:6px;border-radius:1px}
.tr-tool .r{position:relative;height:14px}
.tr-tool .r u{position:absolute;top:6px;height:2px;background:var(--series-2);opacity:.35}
.tr-tool .r i{position:absolute;top:2px;width:10px;height:10px;margin-left:-5px;border-radius:50%;background:var(--series-2)}
.tr-tool .r span{position:absolute;top:-1px;font-size:11px;color:var(--muted);padding-left:10px;white-space:nowrap}
.tr-tool.is-on{background:color-mix(in srgb,var(--series-5) 13%,var(--bg-content))}
.tr-tool.is-on code{color:var(--text-strong);font-weight:700;padding-left:10px}
.tr-tool.is-on b{padding-right:10px}
.tr-turn{display:grid;grid-template-columns:minmax(0,1fr) 200px 40px;gap:0 18px;align-items:center;min-height:54px;padding:8px 0;border-bottom:1px solid var(--surface-border);text-decoration:none;color:var(--text)}
.tr-turn:hover{background:var(--bg)}
.tr-turn b{display:block;font-size:13px;font-weight:500;color:var(--text-strong);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.tr-turn small{display:block;margin-top:2px;font-size:12px;color:var(--muted)}
.tr-turn .tk{display:flex;gap:1px;height:16px}
.tr-turn .tk i{display:block;height:16px;min-width:2px}
.tr-turn .s{font-size:12px;text-align:right;color:var(--muted);font-variant-numeric:tabular-nums}
.cv-content{--tr-model:var(--series-1);--tr-think:color-mix(in srgb,var(--series-1) 42%,var(--bg-content));--tr-tool:var(--series-2);--tr-check:var(--series-6);--tr-bad:var(--series-5);--tr-done:var(--series-3)}
.m{background:var(--tr-model)}.th{background:var(--tr-think)}.tl{background:var(--tr-tool)}.ck{background:var(--tr-check)}.f{background:var(--tr-bad)}.an{background:var(--tr-done)}
@keyframes tr-grow{0%{transform:scaleY(0)}7%{transform:scaleY(1)}100%{transform:scaleY(1)}}
@keyframes tr-wipe{from{clip-path:inset(0 100% 0 0)}to{clip-path:inset(0 0 0 0)}}
@keyframes tr-pulse{0%{box-shadow:0 0 0 0 color-mix(in srgb,var(--tr-bad) 55%,transparent)}70%{box-shadow:0 0 0 9px transparent}100%{box-shadow:0 0 0 0 transparent}}
@keyframes tr-live{0%,100%{opacity:1}50%{opacity:.25}}
@keyframes tr-play{0%{left:0}78%{left:100%}100%{left:100%}}
@keyframes tr-veil{0%{left:0;opacity:1}78%{left:100%;opacity:1}90%{left:100%;opacity:0}100%{left:100%;opacity:0}}
.tr-bar{transform-box:fill-box;transform-origin:50% 50%;animation:tr-pop1 .55s cubic-bezier(.2,1.4,.4,1) backwards;transition:transform .16s cubic-bezier(.2,1.4,.4,1),opacity .45s ease;cursor:pointer}
@keyframes tr-pop1{from{transform:scale(0)}to{transform:scale(1)}}
@keyframes tr-ping{0%{transform:scale(1)}40%{transform:scale(1.75)}100%{transform:scale(1)}}
.tr-bar.hot{animation:tr-ping .6s cubic-bezier(.2,1.4,.4,1) backwards}
.tr-bar:hover{transform:scale(1.7)}
.tr-read{display:flex;flex-wrap:wrap;gap:0 8px;align-items:baseline;min-height:44px;margin:14px 0 0;padding:11px 0 0;border-top:1px solid var(--surface-border);font-size:13px;color:var(--muted)}
.tr-read b{font-weight:600;color:var(--text-strong)}
.tr-read span{color:var(--text)}
.tr-spark rect{transform-box:fill-box;transform-origin:50% 100%;transition:opacity .25s ease,transform .25s cubic-bezier(.2,1.4,.4,1);animation:tr-rise .7s cubic-bezier(.2,.9,.2,1) backwards}
.tr-figs div:hover .tr-spark rect{opacity:1;transform:scaleY(1.18)}
.tr-figs dd{transition:transform .2s ease}.tr-figs div:hover dd{transform:translateX(3px)}
.tr-rr>u{transition:width .35s cubic-bezier(.2,.9,.2,1),opacity .2s ease}
.tr-rr:hover>u,.tr-rr.is-on>u{width:100% !important;opacity:1}
.tr-rr .tr-flag{transition:transform .2s cubic-bezier(.2,1.4,.4,1)}.tr-rr:hover .tr-flag{transform:scale(1.25) rotate(-8deg)}
@keyframes tr-rise2{from{transform:scaleY(.2)}to{transform:scaleY(1)}}
@keyframes tr-wipe2{from{clip-path:inset(0 100% 0 0)}to{clip-path:inset(0 0 0 0)}}
.tr-crow .cx i{transform-origin:50% 100%}
.tr-crow:hover .cx i{animation:tr-rise2 .5s cubic-bezier(.2,1.2,.4,1) both}
.tr-crow:hover .cx i:nth-child(3n){animation-delay:.06s}.tr-crow:hover .cx i:nth-child(3n+1){animation-delay:.12s}
.tr-crow:hover .tr-flag{transform:scale(1.2)}.tr-crow .tr-flag{transition:transform .2s ease}
.tr-q:hover .tk,.tr-turn:hover .tk{animation:tr-wipe2 .6s cubic-bezier(.2,.9,.2,1) both}
.tr-seg{transition:transform .16s cubic-bezier(.2,1.4,.4,1),filter .16s ease}.tr-seg:hover{transform:translateY(-3px)}
.tr-step{transition:background .15s ease,padding-left .15s ease}.tr-step:hover{background:var(--bg);padding-left:4px}
.tr-hit i,.tr-hit b{transition:opacity .15s ease}
.tr-at__keys div{transition:transform .2s ease}.tr-at__keys div:hover{transform:translateY(-2px)}
@keyframes tr-pop{0%{transform:scale(0)}4%{transform:scale(1)}100%{transform:scale(1)}}

.tr-cell{transition:opacity .4s ease}
.tr-sky .cn{font-size:11px;font-weight:600;fill:var(--text-strong)}
.tr-dot{transform-box:fill-box;transform-origin:50% 50%;animation:tr-pop 20s cubic-bezier(.2,.9,.2,1) infinite both;transition:opacity .4s ease}
.tr-dot:hover{stroke:var(--text-strong);stroke-width:1.5}
.tr-live{display:inline-flex;align-items:center;gap:7px;font-size:12px;color:var(--muted)}
.tr-live i{width:8px;height:8px;border-radius:50%;background:var(--tr-done);animation:tr-live 1.8s ease-in-out infinite}
.tr-band{margin:0 -32px 34px;padding:22px 32px 18px;background:linear-gradient(180deg,color-mix(in srgb,var(--series-1) 7%,var(--bg-content)),var(--bg-content))}
.tr-spark{display:block;margin-top:8px;width:120px;height:26px}
.tr-figs dt i{display:inline-block;width:8px;height:8px;margin-right:7px;border-radius:1px}
.tr-head2{position:absolute;top:0;bottom:0;width:2px;margin-left:-1px;background:var(--text-strong);animation:tr-play 9s linear infinite;pointer-events:none;z-index:2}
.tr-veil{position:absolute;top:0;bottom:0;width:100%;background:color-mix(in srgb,var(--bg-content) 72%,transparent);animation:tr-veil 9s linear infinite;pointer-events:none;z-index:1}
.tr-thk{position:absolute;top:13px;height:32px;background:repeating-linear-gradient(135deg,color-mix(in srgb,var(--bg-content) 55%,transparent) 0 4px,transparent 4px 8px);pointer-events:none}
.tr-cx{position:relative;display:grid;grid-template-columns:44px repeat(9,minmax(0,1fr));gap:0 14px;align-items:end;height:230px;padding:0 0 0 0;background-image:repeating-linear-gradient(to top,transparent 0 57px,var(--grid-line) 57px 58px)}
.tr-cx__y{position:relative;height:100%;font-size:11px;color:var(--muted);font-variant-numeric:tabular-nums}
.tr-cx__y span{position:absolute;left:0;transform:translateY(50%)}
.tr-col{display:flex;flex-direction:column-reverse;justify-content:flex-start;gap:2px;height:100%;padding:0;border:0;background:none;cursor:pointer;position:relative}
.tr-col i{display:block;width:100%;border-radius:1px;transform-origin:50% 100%;animation:tr-rise .9s cubic-bezier(.2,.9,.2,1) both}
.tr-col b{position:absolute;left:0;right:0;font-size:11px;font-weight:600;color:var(--text-strong);text-align:center;font-variant-numeric:tabular-nums}
.tr-col.is-on::after{content:"";position:absolute;left:-6px;right:-6px;top:0;bottom:-6px;background:color-mix(in srgb,var(--series-1) 12%,transparent);z-index:0}
.tr-col i,.tr-col b{position:relative;z-index:1}
.tr-col b{position:absolute}
@keyframes tr-rise{from{transform:scaleY(0)}to{transform:scaleY(1)}}
.tr-cxq{display:grid;grid-template-columns:44px repeat(9,minmax(0,1fr));gap:0 14px;margin-top:10px}
.tr-cxq span{padding-top:7px;border-top:2px solid var(--text-strong);font-size:12px;color:var(--text);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.tr-cxq span b{font-weight:600;color:var(--text-strong);margin-right:6px}
.ci{background:var(--series-6)}.cd{background:color-mix(in srgb,var(--series-2) 45%,var(--bg-content))}.cc{background:var(--series-1)}.cr{background:var(--series-2)}.cf{background:var(--series-3)}
.tr-find{display:grid;grid-template-columns:10px minmax(0,1fr) auto;gap:0 12px;align-items:start;width:100%;padding:13px 0;border:0;border-bottom:1px solid var(--surface-border);background:none;font:inherit;text-align:left;cursor:pointer;color:var(--text)}
.tr-find i{width:10px;height:10px;margin-top:5px;border-radius:1px}
.tr-find b{display:block;font-size:14px;font-weight:600;color:var(--text-strong)}
.tr-find small{display:block;margin-top:3px;font-size:12px;line-height:18px;color:var(--muted)}
.tr-find u{text-decoration:none;font-size:13px;font-weight:600;color:var(--text-strong);white-space:nowrap;font-variant-numeric:tabular-nums}
.tr-part{display:grid;grid-template-columns:150px minmax(0,1fr) 110px;gap:0 14px;align-items:center;height:34px;font-size:13px;color:var(--text);font-variant-numeric:tabular-nums}
.tr-part span.t{display:block;height:10px;background:var(--bg)}
.tr-part span.t i{display:block;height:10px;border-radius:1px;transition:width .5s cubic-bezier(.2,.9,.2,1)}
.tr-part b{font-weight:600;color:var(--text-strong);text-align:right}
.tr-part b small{font-weight:500;color:var(--muted);margin-left:6px}
.tr-paid{display:flex;height:16px;gap:2px;margin:8px 0 6px}
.tr-paid i{display:block;height:16px;border-radius:1px;transition:width .5s cubic-bezier(.2,.9,.2,1)}
@media (prefers-reduced-motion:reduce){.tr-col i{animation:none}}

.tr-river{position:relative;margin-top:18px}
.tr-river svg{display:block;width:100%;height:auto}
.tr-river text{font-family:var(--font-sans);font-size:11px;fill:var(--muted);font-variant-numeric:tabular-nums}
.tr-river .qn{font-size:12px;font-weight:600;fill:var(--text-strong)}
.tr-river .qt{font-size:12px;fill:var(--text)}
.tr-river .gl{stroke:var(--muted);stroke-width:1;stroke-dasharray:1 6;stroke-linecap:round;opacity:.5}
.tr-river .flag{font-size:11px;font-weight:600;fill:var(--text-strong)}
.tr-river .lay{animation:tr-flow 18s cubic-bezier(.3,.8,.2,1) infinite both}
@keyframes tr-flow{0%{clip-path:inset(0 100% 0 0)}9%{clip-path:inset(0 0 0 0)}100%{clip-path:inset(0 0 0 0)}}
.tr-hits{position:absolute;inset:0}
.tr-hit{position:absolute;top:0;bottom:0;padding:0;border:0;background:none;cursor:pointer}
.tr-hit i{display:none;position:absolute;left:50%;top:9%;bottom:14.5%;width:2px;margin-left:-1px;background:var(--text-strong)}
.tr-hit b{display:none;position:absolute;left:50%;top:17%;transform:translateX(10px);padding:3px 8px;background:var(--text-strong);color:var(--bg-content);font-size:12px;font-weight:600;white-space:nowrap;font-variant-numeric:tabular-nums}
.tr-hit.lft b{transform:translateX(calc(-100% - 10px))}
.tr-hit.is-on i,.tr-hit.is-on b,.tr-hit:hover i{display:block}
.tr-hit:hover i{opacity:.35}.tr-hit.is-on:hover i{opacity:1}
@media (prefers-reduced-motion:reduce){.tr-river .lay{animation:none}}

.sl{background:var(--series-6)}
.tr-ins{display:grid;grid-template-columns:12px minmax(0,1fr) 128px;gap:0 14px;align-items:start;width:100%;padding:16px 14px 16px 12px;border:0;border-bottom:1px solid var(--surface-border);background:none;font:inherit;text-align:left;cursor:pointer;color:var(--text)}
.tr-ins>i{width:12px;height:12px;margin-top:4px;border-radius:1px}
.tr-ins b{display:block;font-size:15px;font-weight:600;line-height:20px;color:var(--text-strong)}
.tr-ins small{display:block;margin-top:4px;font-size:13px;line-height:19px;color:var(--text)}
.tr-ins em{display:none;margin-top:10px;font-style:normal;font-size:12px;line-height:18px;color:var(--muted)}
.tr-ins em u{text-decoration:none;font-weight:600;color:var(--text-strong)}
.tr-ins .r{text-align:right;font-variant-numeric:tabular-nums}
.tr-ins .r strong{display:block;font-size:22px;font-weight:600;line-height:24px;color:var(--text-strong)}
.tr-ins .r span{display:block;font-size:11px;color:var(--muted)}
.tr-ins .r svg{display:block;margin:8px 0 0 auto;width:84px;height:20px}
.tr-ins.is-on{background:color-mix(in srgb,var(--series-1) 10%,var(--bg-content))}
.tr-ins.is-on em{display:block}
.tr-ins.is-off{opacity:.5}
.tr-chips{display:flex;flex-wrap:wrap;gap:5px 10px;margin-top:6px}
.tr-chips span{display:inline-flex;align-items:center;gap:5px;font-size:11px;color:var(--text);white-space:nowrap}
.tr-chips span i{width:8px;height:8px;border-radius:1px}
.tr-note{display:grid;grid-template-columns:12px minmax(0,1fr) auto;gap:0 12px;align-items:center;margin:0 0 4px;padding:12px 14px;background:color-mix(in srgb,var(--series-4) 14%,var(--bg-content));font-size:13px;color:var(--text)}
.tr-note i{width:12px;height:12px;border-radius:1px}
.tr-note b{font-weight:600;color:var(--text-strong)}

.cv-content{--tr-alert:var(--series-4)}
.al{background:var(--tr-alert)}
.tr-flag{width:13px;height:13px;flex:none;color:var(--tr-alert);stroke-width:2.2}
.tr-lens{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:0;margin:14px 0 0;border-bottom:1px solid var(--surface-border)}
.tr-len{display:block;padding:12px 12px 13px;border:0;border-bottom:3px solid transparent;margin-bottom:-1px;background:none;font:inherit;text-align:left;cursor:pointer;color:var(--text)}
.tr-len strong{display:flex;align-items:center;gap:7px;font-size:24px;font-weight:600;line-height:28px;color:var(--text-strong);font-variant-numeric:tabular-nums}
.tr-len span{display:block;margin-top:2px;font-size:12px;line-height:16px;color:var(--muted)}
.tr-len:hover{background:color-mix(in srgb,var(--tr-alert) 7%,transparent)}
.tr-len.is-on{border-bottom-color:var(--tr-alert);background:color-mix(in srgb,var(--tr-alert) 13%,transparent)}
.tr-len.is-on span{color:var(--text-strong);font-weight:600}
.tr-say{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:4px 32px;align-items:baseline;min-height:62px;margin:16px 0 6px}
.tr-say b{font-size:17px;font-weight:600;line-height:24px;color:var(--text-strong)}
.tr-say p{grid-column:1;margin:0;font-size:13px;line-height:19px;color:var(--text)}
.tr-say p u{text-decoration:none;color:var(--muted)}
.tr-say em{grid-row:1;grid-column:2;font-style:normal;font-size:13px;font-weight:600;color:var(--text-strong);white-space:nowrap}
.tr-bar{transition:opacity .45s ease}
.tr-crow{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1.3fr) 90px 150px 84px;gap:0 22px;align-items:center;min-height:50px;padding:7px 0;border-bottom:1px solid var(--surface-border);text-decoration:none;color:var(--text)}
.tr-crow:hover{background:var(--bg)}
.tr-crow b{display:block;font-size:13px;font-weight:500;color:var(--text-strong);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.tr-crow small{display:block;margin-top:2px;font-size:12px;color:var(--muted)}
.tr-crow .n,.tr-crow .e{font-size:12px;font-variant-numeric:tabular-nums}
.tr-crow .e{text-align:right;color:var(--muted)}
.tr-crow .cx{display:flex;align-items:flex-end;gap:2px;height:24px}
.tr-crow .cx i{display:block;flex:1;background:var(--series-2);border-radius:1px}
.tr-chips{display:flex;flex-wrap:wrap;gap:4px 14px;margin:0}
.tr-chips span{display:inline-flex;align-items:center;gap:5px;font-size:12px;color:var(--text);white-space:nowrap}

.tr-stats{display:flex;flex-wrap:wrap;gap:0;margin:0 0 26px;border-top:1px solid var(--surface-border);border-bottom:1px solid var(--surface-border)}
.tr-stats div{display:flex;align-items:baseline;gap:9px;padding:13px 28px 13px 0;margin-right:28px;border-right:1px solid var(--surface-border)}
.tr-stats div:last-child{border-right:0}
.tr-stats dd{margin:0;font-size:20px;font-weight:600;color:var(--text-strong);font-variant-numeric:tabular-nums}
.tr-stats dt{order:2;font-size:13px;color:var(--muted)}
.tr-dash{display:grid;grid-template-columns:300px minmax(0,1fr);gap:0 44px;align-items:stretch;margin-bottom:34px}
.tr-rr{display:grid;grid-template-columns:16px minmax(0,1fr) auto;gap:0 10px;align-items:center;width:100%;min-height:46px;padding:9px 12px 9px 10px;border:0;border-bottom:1px solid var(--surface-border);background:none;font:inherit;font-size:14px;color:var(--text);text-align:left;cursor:pointer;position:relative}
.tr-rr>span{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.tr-rr>b{font-size:15px;font-weight:600;color:var(--text-strong);font-variant-numeric:tabular-nums}
.tr-rr>u{position:absolute;left:0;bottom:-1px;height:3px;background:var(--tr-alert);opacity:.55}
.tr-rr:hover{background:color-mix(in srgb,var(--tr-alert) 7%,transparent)}
.tr-rr.is-on{background:color-mix(in srgb,var(--tr-alert) 15%,transparent)}
.tr-rr.is-on>span{font-weight:600;color:var(--text-strong)}
.tr-rr.all.is-on,.tr-rr.all:hover{background:var(--bg)}
.tr-rr.is-on>u{opacity:1}
.tr-rr.wrap{align-items:start}.tr-rr.wrap>span{white-space:normal;line-height:19px}.tr-rr.wrap>b{font-size:12px;font-weight:600;white-space:nowrap}
.tr-rail small{display:block;margin:10px 0 0;font-size:12px;line-height:17px;color:var(--muted)}
.tr-main{padding:20px 24px 18px;background:linear-gradient(180deg,color-mix(in srgb,var(--series-1) 7%,var(--bg-content)),color-mix(in srgb,var(--series-1) 2%,var(--bg-content)))}
.tr-main .tr-say{margin:0 0 12px;min-height:66px}
.tr-q{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:6px 10px;padding:11px 0;border-bottom:1px solid var(--surface-border);text-decoration:none;color:var(--text)}
.tr-q:hover{background:var(--bg)}
.tr-q b{font-size:13px;font-weight:500;color:var(--text-strong);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.tr-q em{font-style:normal;font-size:12px;color:var(--muted);font-variant-numeric:tabular-nums}
.tr-q .tk{grid-column:1/-1;display:flex;gap:1px;height:12px;animation:tr-wipe .8s cubic-bezier(.2,.9,.2,1) both}
.tr-q .tk i{display:block;height:12px;min-width:2px}
.tr-at{margin-top:22px;padding-top:18px;border-top:1px solid var(--surface-border)}
.tr-at__bar{display:flex;gap:2px;height:22px;margin:12px 0 10px}
.tr-at__bar i{display:block;height:22px;border-radius:1px;transition:width .5s cubic-bezier(.2,.9,.2,1)}
.tr-at__keys{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:0 16px}
.tr-at__keys div{font-size:12px;color:var(--muted)}
.tr-at__keys div i{display:inline-block;width:9px;height:9px;margin-right:6px;border-radius:1px}
.tr-at__keys div b{display:block;margin-top:3px;font-size:16px;font-weight:600;color:var(--text-strong);font-variant-numeric:tabular-nums}
.tr-at__keys div b small{margin-left:6px;font-size:12px;font-weight:500;color:var(--muted)}
.tr-at__paid{display:grid;grid-template-columns:auto minmax(0,1fr);gap:0 14px;align-items:center;margin-top:18px;font-size:12px;color:var(--muted)}
.tr-at__paid .tr-paid{margin:0;height:8px}.tr-at__paid .tr-paid i{height:8px}
.tr-tip{display:none;position:absolute;bottom:calc(100% + 12px);left:0;width:290px;padding:11px 13px;background:var(--text-strong);color:var(--bg-content);font-size:12px;font-weight:400;line-height:17px;text-align:left;white-space:normal;z-index:6;pointer-events:none}
.tr-tip b{display:block;font-size:13px;font-weight:600}
.tr-tip em{display:block;margin:1px 0 7px;font-style:normal;opacity:.7;font-variant-numeric:tabular-nums}
.tr-seg.tipr .tr-tip{left:auto;right:0}
.tr-seg:hover .tr-tip{display:block}
.tr-seg:hover{filter:brightness(1.08)}
.tr-hit:hover b{display:block;opacity:.75}.tr-hit.is-on:hover b{opacity:1}

.sv-u{--sv:var(--series-5)}.sv-w{--sv:var(--series-4)}.sv-n{--sv:var(--series-6)}
.tr-flag.sv-u,.tr-flag.sv-w,.tr-flag.sv-n{color:var(--sv);fill:var(--sv)}
.tr-grp{display:flex;align-items:baseline;gap:8px;margin:16px 0 0;padding:0 0 6px;border-bottom:2px solid var(--sv);font-size:12px;font-weight:700;color:var(--text-strong)}
.tr-grp:first-of-type{margin-top:4px}
.tr-grp span{font-weight:500;color:var(--muted)}
.tr-rr>u{background:var(--sv,var(--tr-alert))}
.tr-rr:hover{background:color-mix(in srgb,var(--sv,var(--tr-alert)) 8%,transparent)}
.tr-rr.is-on{background:color-mix(in srgb,var(--sv,var(--tr-alert)) 16%,transparent)}
.tr-sev{display:inline-block;margin-right:10px;padding:1px 7px;font-size:11px;font-weight:700;color:var(--text-strong);background:color-mix(in srgb,var(--sv) 26%,var(--bg-content));vertical-align:2px}
.tr-stats i{align-self:center;width:9px;height:9px;border-radius:1px;margin-right:-2px}
.tr-note.sv-u{background:color-mix(in srgb,var(--sv) 13%,var(--bg-content))}

.tr-seg.f{animation:tr-pulse 1.8s ease-out infinite}
.tr-turn .tk{animation:tr-wipe .8s cubic-bezier(.2,.9,.2,1) both}
@media (prefers-reduced-motion:reduce){.tr-spark rect,.tr-dot,.tr-bar,.tr-live i,.tr-head2,.tr-veil,.tr-seg.f,.tr-turn .tk{animation:none}.tr-veil,.tr-head2{display:none}}
.tr-legend{display:flex;flex-wrap:wrap;gap:16px;margin:12px 0 0;font-size:12px;color:var(--muted)}
.tr-legend i{display:inline-block;width:10px;height:10px;margin-right:6px;border-radius:1px;vertical-align:-1px}
.tr-crumb{display:flex;align-items:center;gap:8px;margin:0 0 12px;font-size:13px;color:var(--muted)}
.tr-crumb a{text-decoration:none}
.tr-crumb .icon{width:12px;height:12px}
.tr-crumb b{font-weight:600;color:var(--text-strong)}
.tr-conv{display:grid;grid-template-columns:minmax(0,1fr) 76px 110px 78px;gap:0 14px;align-items:center;min-height:54px;padding:8px 0;border-bottom:1px solid var(--surface-border);text-decoration:none;color:var(--text)}
.tr-conv:hover{background:var(--bg)}
.tr-conv b{display:block;font-size:13px;font-weight:500;color:var(--text-strong);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.tr-conv small{display:block;margin-top:2px;font-size:12px;color:var(--muted)}
.tr-conv .n{font-size:12px;color:var(--text);font-variant-numeric:tabular-nums}
.tr-conv .cx{display:flex;align-items:flex-end;gap:2px;height:26px}
.tr-conv .cx i{display:block;flex:1;background:var(--series-2);border-radius:1px;animation:tr-rise .8s cubic-bezier(.2,.9,.2,1) both;transform-origin:50% 100%}
.tr-conv .e{font-size:12px;text-align:right;color:var(--muted);font-variant-numeric:tabular-nums}
.tr-conv .e u{display:block;text-decoration:none;color:var(--text-strong);font-weight:600}
.tr-lanes{margin:26px 0 30px}
.tr-axis{position:relative;height:20px;margin-left:92px;font-size:11px;color:var(--muted);font-variant-numeric:tabular-nums}
.tr-axis span{position:absolute;top:0;transform:translateX(-50%)}
.tr-lane{display:grid;grid-template-columns:80px minmax(0,1fr);gap:0 12px;align-items:center;height:58px;border-top:1px solid var(--surface-border)}
.tr-lane:last-of-type{border-bottom:1px solid var(--surface-border)}
.tr-lane>span{font-size:12px;font-weight:600;color:var(--text-strong)}
.tr-lane>div{position:relative;height:100%;overflow-x:clip;overflow-y:visible;background-image:linear-gradient(to right,var(--grid-line) 1px,transparent 1px);background-size:calc(100% / 5.4) 100%}
.tr-seg{position:absolute;top:13px;height:32px;min-width:6px;padding:0;border:0;border-radius:1px;font:inherit;font-size:11px;font-weight:700;color:var(--text-strong);cursor:pointer;box-shadow:0 0 0 1.5px var(--bg-content)}
.tr-seg.f{color:var(--text-strong)}
.tr-seg.is-on{outline:2px solid var(--text-strong);outline-offset:2px}
.tr-steps{display:grid;grid-template-columns:320px minmax(0,1fr);gap:0 56px;align-items:start}
.tr-step{display:grid;grid-template-columns:22px 12px minmax(0,1fr) auto;gap:0 10px;align-items:center;width:100%;height:36px;padding:0 10px 0 0;border:0;border-bottom:1px solid var(--surface-border);background:none;font:inherit;font-size:13px;color:var(--text);text-align:left;cursor:pointer}
.tr-step em{font-style:normal;font-size:11px;color:var(--muted);text-align:right;font-variant-numeric:tabular-nums}
.tr-step i{display:block;width:10px;height:10px;border-radius:1px}
.tr-step span{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.tr-step.mono span{font-family:var(--font-mono);font-size:12px}
.tr-step u{text-decoration:none;font-size:12px;color:var(--muted);font-variant-numeric:tabular-nums}
.tr-step.bad u{color:var(--danger);font-weight:600}
.tr-step.is-on{background:color-mix(in srgb,var(--series-1) 13%,var(--bg-content))}
.tr-step.is-on span{font-weight:700;color:var(--text-strong)}
.tr-det h2{display:flex;align-items:center;gap:10px;margin:0;font-size:20px;font-weight:600;color:var(--text-strong)}
.tr-det .meta{margin:4px 0 18px;font-size:12px;color:var(--muted)}
.tr-story{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px 28px}
.tr-cap{margin:0 0 6px;font-size:11px;font-weight:600;color:var(--muted)}
.tr-tx{margin:0;font-size:14px;line-height:22px;color:var(--text)}
.tr-code{margin:0;padding:12px 14px;border-radius:2px;background:var(--bg);font-family:var(--font-mono);font-size:12px;line-height:18px;color:var(--text);white-space:pre-wrap;overflow-wrap:anywhere}
.tr-code{background:color-mix(in srgb,var(--series-2) 7%,var(--bg-content))}
.tr-code.bad{background:color-mix(in srgb,var(--series-5) 14%,var(--bg-content));color:var(--text-strong)}
.tr-nav{display:flex;gap:8px;margin:22px 0 0}
'''
PLUG='<svg class="icon" viewBox="0 0 16 16" aria-hidden="true"><path d="M6 2.5v3M10 2.5v3M4 5.5h8v2.5a4 4 0 0 1-8 0zM8 12v1.5"/></svg>'
FLAG='<svg class="icon tr-flag" viewBox="0 0 16 16" aria-hidden="true"><path d="M4 14V2.5M4 3h8l-2 2.75L12 8.5H4"/></svg>'
DL='<svg class="icon" viewBox="0 0 16 16" aria-hidden="true"><path d="M8 2.5v8M4.5 7.5 8 11l3.5-3.5M3 13.5h10"/></svg>'
BACK='<svg class="icon" viewBox="0 0 16 16" aria-hidden="true"><path d="M10 3.5 5.5 8l4.5 4.5"/></svg>'
FWD='<svg class="icon" viewBox="0 0 16 16" aria-hidden="true"><path d="M6 3.5 10.5 8 6 12.5"/></svg>'

# ================= data, board 1 =================
TOOLS=[('hfs_run_sql',388,21,3.4,9.8),('titration_run_calculation',240,9,2.9,7.1),('titration_edit_page',176,5,1.3,2.6),('titration_create_view',31,4,1.9,4.4),('delegate_document_reader',58,0,11.2,24.0),('hfs_get_view_definition',142,0,0.4,0.9)]
DAYS=[('Mon 14',48,4),('Tue 15',62,5),('Wed 16',71,9),('Thu 17',58,4),('Fri 18',66,6),('Sat 19',44,3),('Sun 20',63,6)]
FAILTURNS=[0]*20+[1]*8+[2]*5+[3]*4   # which tool failed, 37 turns
rnd=random.Random(7); rnd.shuffle(FAILTURNS)
W,H,BASE,TOP,LEFT=720,270,225,10,34
def sky():
    bars=[]; labels=[]; fi=0; n=sum(d[1] for d in DAYS); gapday=14
    bw=(W-LEFT-6*gapday)/n
    x=LEFT
    for name,t,f in DAYS:
        x0=x; fails=set(rnd.sample(range(t),f))
        for q in range(t):
            sec=min(150,max(6,rnd.lognormvariate(math.log(38),.55)))
            bad=q in fails
            if bad: sec=min(150,sec*1.5+10)
            h=(BASE-TOP)*sec/150
            tool=-1
            if bad: tool=FAILTURNS[fi]; fi+=1
            bars.append({'tip':f'{name} · the person waited {sec:.0f} s'+(' · something failed' if bad else ''),'s':f'animation-delay:{len(bars)*5}ms','x':round(x,2),'y':round(BASE-h,1),'w':round(bw-.7,2),'h':round(h,1),'bad':bad,'t':tool})
            x+=bw
        labels.append({'x':round((x0+x)/2,1),'name':name,'n':f'{t} questions'})
        x+=gapday
    return bars,labels
BARS,DLAB=sky()
SQ,SG,ROWS,DAYGAP=13,2,14,18
CVNAMES=['Tests pending at discharge, Q3 2026','Repeat HbA1c inside 90 days','Oncology send-out tests','Draft of the Q3 executive briefing','Blood cultures still pending at discharge','Is the Riverside feed complete?','Cancelled orders by unit','Pending tests, September only','Length of stay against the policy']
def grid():
    x0=0; i=0; labs=[]
    for name,t,f in DAYS:
        cols=-(-t//ROWS)
        for q in range(t):
            b=BARS[i]; i+=1
            b['gx']=x0+(q//ROWS)*(SQ+SG); b['gy']=(q%ROWS)*(SQ+SG)
            sec=b['h']/(BASE-TOP)*150
            b['sh']=.28 if sec<25 else (.5 if sec<45 else (.75 if sec<80 else 1))
            b['s']=f'animation-delay:{(b["gx"]+b["gy"])*2.2:.0f}ms'; b['cv']=CVNAMES[(i*7+q)%len(CVNAMES)]
        w=cols*(SQ+SG)-SG
        labs.append({'x':x0+w/2,'name':name,'n':f'{t} questions'})
        x0+=w+DAYGAP
    return x0-DAYGAP,labs
GW,GLAB=grid()
HW=[2,5,9,10,8,4,5,8,9,6,3,1]   # how a day's questions spread from 07:00 to 19:00
def hours():
    i=0; cells=[]
    for d,(name,t,f) in enumerate(DAYS):
        cum=[sum(HW[:k+1])/sum(HW) for k in range(12)]
        byh=[[] for _ in range(12)]
        for q in range(t):
            b=BARS[i]; i+=1
            h=next(k for k in range(12) if (q+.5)/t<=cum[k]); b['hr']=h; byh[h].append(b)
            sec=b['h']/(BASE-TOP)*150
            jr=random.Random(i*7); b['dx']=round(64+min(sec,150)/150*640,1); b['dy']=round(d*30+15+jr.uniform(-9,9),1)
        for h in range(12):
            bs=byh[h]; cells.append({'x':64+h*54,'y':d*26,'n':len(bs),'bad':sum(1 for b in bs if b['bad']),'f':[sum(1 for b in bs if k in b['ins']) for k in range(6)]})
    return cells

GH=ROWS*(SQ+SG)-SG
_r=random.Random(11)
for b in BARS: b['ins']=[]
_hfs=[b for b in BARS if b['t']==0]; _bad=[b for b in BARS if b['bad']]
for b in _r.sample(_hfs,14): b['ins'].append(0)
for b in sorted(BARS,key=lambda b:-b['h'])[:17]: b['ins'].append(1)
for k,n in ((2,22),(3,23),(4,9)):
    for b in _r.sample(BARS,n): b['ins'].append(k)
for b in _r.sample(_bad,3): b['ins'].append(5)
CELLS=hours(); CMAXN=max(c['n'] for c in CELLS)
assert sum(1 for b in BARS if b['bad'])==37 and len(BARS)==412
def segs(code):
    out=[]
    for part in code.split():
        k,v=part.split(':'); out.append((k,float(v)))
    return out
TURNS=[
 ('Break it down by the service that ordered them','Maya Okafor · today 10:47',[0],'th:3.1 m:6.1 tl:.3 f:2.4 th:1.2 m:6.6 tl:.4 m:11.5 tl:3.9 tl:1.2 ck:3.3 m:14'),
 ('What does the attached policy say about follow-up?','Maya Okafor · today 10:52',[],'m:5.4 tl:11.9 m:8.2 ck:2.5 m:10'),
 ('Which units had the most repeat HbA1c inside 90 days?','Daniel Reyes · today 09:58',[0,1],'th:4 m:7 tl:2 f:3.1 m:8 tl:3.4 f:2.5 m:9 tl:4 tl:3 ck:4 m:21'),
 ('Show only the oncology send-outs since July','Maya Okafor · today 09:12',[0],'m:6 f:2.2 m:7 tl:3.1 tl:1.2 ck:3.5 m:10'),
 ('Add a chart of the trend by month','Priya Raman · today 08:40',[2],'th:2 m:8 f:1.4 m:6 tl:1.3 ck:3.3 m:9'),
 ('Compare blood cultures pending at discharge against last quarter','Priya Raman · yesterday 16:40',[0],'th:5 m:9 tl:3 tl:4 f:2.6 m:10 tl:3.8 m:12 tl:4 tl:1.6 ck:4 ck:4 m:25'),
 ('Is the Riverside feed complete for September?','Daniel Reyes · yesterday 11:05',[0],'m:5 f:2 m:6 tl:3 m:10'),
 ('Make a view of the cancelled orders','Daniel Reyes · yesterday 10:31',[3],'th:3 m:7 f:1.9 m:6 tl:2.1 m:9'),
 ('Run the pending tests calculation for September only','Maya Okafor · 18 Dec 15:20',[1],'m:6 f:2.9 m:7 tl:3 ck:3 m:11'),
]
MAXSEC=max(sum(v for _,v in segs(c)) for *_,c in TURNS)
def turnrow(t):
    q,who,ft,code=t; sg=segs(code); tot=sum(v for _,v in sg)
    sg=sg[:-1]+[('an',sg[-1][1])]
    return {'q':q,'who':who,'ft':ft,'sec':f'{tot:.0f} s','segs':[{'cls':k,'style':f'width:{v/MAXSEC*100:.2f}%'} for k,v in sg]}
TROWS=[turnrow(t) for t in TURNS]

CONVS=[('Tests pending at discharge, Q3 2026','Maya Okafor · today 10:42',3,[14.9,16.2,17.1,20.9,23.3,25.2,27.0,27.6,28.4],[0],1),
 ('Repeat HbA1c inside 90 days','Daniel Reyes · today 09:51',5,None,[0,1],3),('Oncology send-out tests','Maya Okafor · today 09:05',4,None,[0],1),
 ('Draft of the Q3 executive briefing','Priya Raman · today 08:33',7,None,[2],1),('Blood cultures still pending at discharge','Priya Raman · yesterday 16:31',6,None,[0],2),
 ('Is the Riverside feed complete?','Daniel Reyes · yesterday 11:02',2,None,[0],1),('Cancelled orders by unit','Daniel Reyes · yesterday 10:28',3,None,[3],1),
 ('Pending tests, September only','Maya Okafor · 18 Dec 15:14',2,None,[1],1),('Length of stay against the policy','Priya Raman · 18 Dec 11:40',4,None,[],0)]
ENDS=[28.4,61.2,44.0,92.3,78.1,19.4,31.0,22.6,38.5]
def convrow(i,c):
    t,who,nq,ctx,ft,nf=c
    if ctx is None:
        n=nq*3; ctx=[14.9+(ENDS[i]-14.9)*((k+1)/n)**.8 for k in range(n)]
    return {'t':t,'who':who,'ft':ft,'nq':f'{nq} questions','end':f'{ctx[-1]:.0f}k tokens','fail':(f'{nf} failed' if nf else ''),
            'cx':[{'style':f'height:{v/92.3*100:.0f}%'} for v in ctx]}
CROWS=[convrow(i,c) for i,c in enumerate(CONVS)]
def toolrow(ix,t):
    n,calls,failed,med,p95=t
    return {'ix':ix,'name':n,'calls':calls,'failed':failed if failed else '','callsStyle':f'width:{calls/388*100:.0f}%;background:var(--series-6)','failStyle':f'width:{failed/21*100:.0f}%;background:linear-gradient(90deg,var(--series-5),var(--series-4))','failText':(f'{failed} of {calls}' if failed else f'none of {calls}'),
            'lineStyle':f'left:{med/32*100:.1f}%;width:{(p95-med)/32*100:.1f}%','dotStyle':f'left:{med/32*100:.1f}%','labStyle':f'left:{p95/32*100:.1f}%','time':f'{med} s'}
TOOLROWS=[toolrow(ix,t) for ix,t in enumerate(TOOLS)]

INS=[('Guessed a column','The Assistant guesses column names','hfs_run_sql failed 14 times on a column that does not exist, then went through once it had read the view.','12','14 questions · about 9 s lost each time','a query fails on a missing column and the next query to the same view goes through'),
 ('Slow','Slower than usual','17 questions took more than 3 times the usual wait. The longest made the person wait 4 min 12 s.','11','17 questions · over 114 s each','a question takes more than 3 times the usual wait of the period, 38 s'),
 ('Context wasted','Context spent on results nobody used again','One tool result is over a third of the context and nothing after it refers to it.','9','22 questions · 412,000 tokens carried','a single result is more than a third of the context at the end and no later step reads it'),
 ('Cache lost','The cache is thrown away when tools are added','23 times a tool was added mid Conversation and everything after the instructions was paid in full again.','19','23 questions · 391,000 tokens paid again','the tokens reused from the cache drop to the instructions alone between two requests'),
 ('Asked again','The person asked the same thing again','The next question repeats the one before, a sign that the answer did not serve.','8','9 questions','a question has nearly the same words as the question before it'),
 ('No answer','A question ended with no answer','The Assistant stopped without writing anything to the person.','3','3 questions','a question ends and no text was sent to the person')]
CINS=[[0,3,2],[0,1,3],[0,4],[1,2,3],[0,1,2],[0,5],[3],[1,4],[2]]
SEV={0:'u',5:'u',1:'w',4:'w',2:'n',3:'n'}
SEVNAME={'u':'Urgent','w':'Watch','n':'Note'}
SEVCOL={'u':'var(--series-5)','w':'var(--series-4)','n':'var(--series-6)'}
IROWS=[{'ix':i,'sev':'sv-'+SEV[i],'sevName':SEVNAME[SEV[i]],'col':SEVCOL[SEV[i]],'chip':chip,'t':t,'d':d,'n':n,'cost':cost,'rule':'Flagged when '+rule+'.'} for i,(chip,t,d,n,cost,rule) in enumerate(INS)]
for r,cv in zip(CROWS,CINS):
    cv=sorted(cv,key=lambda k:'uwn'.index(SEV[k])); r['ins']=cv; r['chips']=[{'t':INS[k][0],'sev':'sv-'+SEV[k]} for k in cv]
CSORT=sorted(CROWS,key=lambda r:(-sum(1 for k in r['ins'] if SEV[k]=='u'),-sum(1 for k in r['ins'] if SEV[k]=='w'),-len(r['ins'])))
D1={'bars':BARS,'insights':IROWS,'turns':CSORT,'cells':CELLS,'cmax':CMAXN}
def view1(sel):
    """What renderVals answers for a picked insight; the JS below does the same."""
    v={}
    v['bars']=[dict(b,fill=('var(--series-5)' if b['bad'] else 'var(--series-1)') if sel is None else (IROWS[sel]['col'] if sel in b['ins'] else 'var(--series-1)'),o=(1 if b['bad'] else b['sh']) if sel is None else (1 if sel in b['ins'] else .13),dfill=('var(--series-5)' if b['bad'] else 'var(--series-1)') if sel is None else (IROWS[sel]['col'] if sel in b['ins'] else 'var(--series-1)'),dop=(.95 if b['bad'] else .5) if sel is None else (1 if sel in b['ins'] else .1),k='hot' if (sel is not None and sel in b['ins']) else '') for b in BARS]
    v['hovTip']='Point at a square'; v['hovCv']='to see the question behind it'
    v['cells']=[dict(c,fill='var(--series-1)' if sel is None else (IROWS[sel]['col'] if c['f'][sel] else 'var(--series-1)'),o=round(.12+.88*c['n']/CMAXN,2) if sel is None else (round(.45+.55*c['f'][sel]/max(1,max(x['f'][sel] for x in CELLS)),2) if c['f'][sel] else .07),label=(c['n'] if c['n'] else '') if sel is None else (c['f'][sel] if c['f'][sel] else ''),tx=c['x']+26,ty=c['y']+16) for c in CELLS]
    for t in IROWS: v['i%d'%t['ix']]={'on':'is-on' if t['ix']==sel else ''}
    v['all']={'on':'is-on' if sel is None else ''}
    v['turns']=[t for t in CSORT if sel is None or sel in t['ins']]
    v['picked']=sel is not None; v['none']=sel is None
    c=IROWS[sel] if sel is not None else {'t':'','d':'','cost':'','rule':'','sev':'','sevName':''}
    v.update({'curT':c['t'],'curD':c['d'],'curCost':c['cost'],'curRule':c['rule'],'curSev':c['sev'],'curSevName':c['sevName']})
    v['turnsNote']='96 this week, the most urgent first' if sel is None else f"{IROWS[sel]['n']} flagged: {IROWS[sel]['chip'].lower()}"
    return v
JS1='''class Component extends DCLogic {
  data() { return %s; }
  renderVals() {
    const d = this._d || (this._d = this.data());
    const sel = this.state && this.state.sel !== undefined ? this.state.sel : null;
    const set = (v) => this.setState({ sel: v });
    const hov = this.state && this.state.hov !== undefined ? this.state.hov : null;
    const has = (b) => b.ins.indexOf(sel) >= 0;
    const out = {
      bars: d.bars.map((b, i) => ({ ...b, fill: sel === null ? (b.bad ? 'var(--series-5)' : 'var(--series-1)') : (has(b) ? d.insights[sel].col : 'var(--series-1)'), o: sel === null ? (b.bad ? 1 : b.sh) : (has(b) ? 1 : 0.13), dfill: sel === null ? (b.bad ? 'var(--series-5)' : 'var(--series-1)') : (has(b) ? d.insights[sel].col : 'var(--series-1)'), dop: sel === null ? (b.bad ? 0.95 : 0.5) : (has(b) ? 1 : 0.1), k: sel !== null && has(b) ? 'hot' : '', enter: () => this.setState({ hov: i }) })),
      hovTip: hov === null ? 'Point at a square' : d.bars[hov].tip, hovCv: hov === null ? 'to see the question behind it' : 'in ' + d.bars[hov].cv, leave: () => this.setState({ hov: null }),
      cells: (() => { const mx = sel === null ? 1 : Math.max(1, ...d.cells.map((c) => c.f[sel])); return d.cells.map((c) => ({ ...c, fill: sel === null ? 'var(--series-1)' : (c.f[sel] ? d.insights[sel].col : 'var(--series-1)'), o: sel === null ? Math.round((0.12 + 0.88 * c.n / d.cmax) * 100) / 100 : (c.f[sel] ? Math.round((0.45 + 0.55 * c.f[sel] / mx) * 100) / 100 : 0.07), label: sel === null ? (c.n || '') : (c.f[sel] || ''), tx: c.x + 26, ty: c.y + 16 })); })(),
      all: { on: sel === null ? 'is-on' : '', pick: () => set(null) },
      turns: d.turns.filter((t) => sel === null || t.ins.indexOf(sel) >= 0),
      picked: sel !== null, none: sel === null,
      turnsNote: sel === null ? '96 this week, the most urgent first' : d.insights[sel].n + ' flagged: ' + d.insights[sel].chip.toLowerCase()
    };
    d.insights.forEach((t) => { out['i' + t.ix] = { on: t.ix === sel ? 'is-on' : '', pick: () => set(sel === t.ix ? null : t.ix) }; });
    const c = sel === null ? { t: '', d: '', cost: '', rule: '', sev: '', sevName: '' } : d.insights[sel];
    out.curT = c.t; out.curD = c.d; out.curCost = c.cost; out.curRule = c.rule; out.curSev = c.sev; out.curSevName = c.sevName;
    return out;
  }
}''' % json.dumps(D1,separators=(',',':'))

def skysvg():
    o=f'<svg viewBox="-14 0 {GW+28} {GH+40}" role="img" aria-label="Every question of the last 7 days as a square, a block per day; the darker the square, the longer the person waited">'
    o+='<sc-for list="{{ bars }}" as="b" hint-placeholder-count="0"><rect class="tr-bar {{ b.k }}" style="{{ b.s }}" onMouseEnter="{{ b.enter }}" x="{{ b.gx }}" y="{{ b.gy }}" width="'+str(SQ)+'" height="'+str(SQ)+'" rx="1.5" fill="{{ b.fill }}" opacity="{{ b.o }}"><title>{{ b.tip }}</title></rect></sc-for>'
    for l in GLAB: o+=f'<text class="day" x="{l["x"]:.1f}" y="{GH+20}" text-anchor="middle">{l["name"]}</text><text x="{l["x"]:.1f}" y="{GH+35}" text-anchor="middle">{l["n"]}</text>'
    return o+'</svg>'
def spark(vals,color):
    mx=max(vals); o='<svg class="tr-spark" viewBox="0 0 120 26" aria-hidden="true">'
    for i,v in enumerate(vals):
        h=max(2,22*v/mx); o+=f'<rect x="{i*17}" y="{26-h:.1f}" width="13" height="{h:.1f}" rx="1" fill="{color}" opacity="{.45 if i<6 else 1}"/>'
    return o+'</svg>'

def hoursvg():
    o='<svg viewBox="0 0 716 222" role="img" aria-label="Questions by day and hour of the day">'
    for d,(name,t,f) in enumerate(DAYS): o+=f'<text class="day" x="0" y="{d*26+16}">{name}</text>'
    for h in range(12): o+=f'<text x="{64+h*54+26}" y="200" text-anchor="middle">{7+h:02d}:00</text>'
    o+='<sc-for list="{{ cells }}" as="c" hint-placeholder-count="0"><rect class="tr-cell" x="{{ c.x }}" y="{{ c.y }}" width="52" height="24" rx="1.5" fill="{{ c.fill }}" opacity="{{ c.o }}"></rect><text class="cn" x="{{ c.tx }}" y="{{ c.ty }}" text-anchor="middle">{{ c.label }}</text></sc-for>'
    return o+'</svg>'
def stripsvg():
    o='<svg viewBox="0 0 716 246" role="img" aria-label="Every question as a dot, a row per day, placed by how long the person waited">'
    for d,(name,t,f) in enumerate(DAYS): o+=f'<text class="day" x="0" y="{d*30+19}">{name}</text><line class="gl" x1="64" x2="704" y1="{d*30+30}" y2="{d*30+30}"/>'
    for sec in (0,30,60,90,120,150): o+=f'<text x="{64+sec/150*640:.0f}" y="230" text-anchor="{"end" if sec==150 else "middle"}">{sec} s</text>'
    xm=64+38/150*640
    o+=f'<line class="md" x1="{xm:.1f}" x2="{xm:.1f}" y1="0" y2="212"/><text class="mdt" x="{xm+6:.1f}" y="244">usual wait 38 s</text>'
    o+='<sc-for list="{{ bars }}" as="b" hint-placeholder-count="0"><circle class="tr-dot" style="{{ b.s }}" cx="{{ b.dx }}" cy="{{ b.dy }}" r="3.4" fill="{{ b.dfill }}" opacity="{{ b.dop }}"><title>{{ b.tip }}</title></circle></sc-for>'
    return o+'</svg>'
VARIANTS={
 'a':(lambda:skysvg(),'One square is one question, in the order they were asked. The darker it is, the longer the person waited.','<span>The wait:</span><span><i class="m" style="opacity:.28"></i>under 25 s</span><span><i class="m" style="opacity:.5"></i>to 45 s</span><span><i class="m" style="opacity:.75"></i>to 80 s</span><span><i class="m"></i>longer</span><span><i class="f"></i>Something failed</span>'),
 'b':(lambda:hoursvg(),'Each cell is an hour of a day; the number is how many questions were asked in it. The darker, the busier.','<span><i class="m" style="opacity:.2"></i>few questions</span><span><i class="m"></i>many</span>'),
 'c':(lambda:stripsvg(),'One dot is one question, placed by how long the person waited. Further right, a longer wait.','<span><i class="m" style="border-radius:50%"></i>Went well</span><span><i class="f" style="border-radius:50%"></i>Something failed</span>'),
}
def flag(sev): return FLAG.replace('class="icon tr-flag"',f'class="icon tr-flag {sev}"')
def railhtml():
    o='<button class="tr-rr all {{ all.on }}" onClick="{{ all.pick }}"><i></i><span>Everything</span><b>412</b></button>'
    for sv,why in (('u','the person got an error, or nothing'),('w','the person had a worse time'),('n','it costs us, the person did not notice')):
        o+=f'<p class="tr-grp sv-{sv}">{SEVNAME[sv]}<span>{why}</span></p>'
        for r in IROWS:
            if r['sev']!='sv-'+sv: continue
            o+=f'<button class="tr-rr {r["sev"]} {{{{ i{r["ix"]}.on }}}}" onClick="{{{{ i{r["ix"]}.pick }}}}">'+flag(r['sev'])+f'<span>{r["chip"]}</span><b>{r["n"]}</b><u style="width:{int(r["n"])/19*100:.0f}%"></u></button>'
    return o
def b1(variant='a'):
    RAIL=railhtml(); CH,INTRO,LEGEND=VARIANTS[variant]; CHART=CH()
    return f'''<div class="cv-content">
      <div class="tr-top"><div><h1 class="page-head__title">Study</h1><p class="page-head__lede">What the Assistant did in every Conversation, and what deserves a look.</p></div>
        <div class="tr-top__tools"><span class="tr-live"><i></i>Live · last question 12 s ago</span><div class="tn-segmented" role="group" aria-label="Period"><button class="tn-segmented__opt" aria-pressed="false">Today</button><button class="tn-segmented__opt" aria-pressed="true">7 days</button><button class="tn-segmented__opt" aria-pressed="false">30 days</button></div><button class="cv-pill-btn">{PLUG} Connect an agent</button></div></div>
      <dl class="tr-figs">
        <div><dt><i class="an"></i>Conversations</dt><dd>96</dd>{spark([12,15,17,13,15,10,14],"var(--series-3)")}</div>
        <div><dt><i class="m"></i>Questions asked in them</dt><dd>412</dd>{spark([48,62,71,58,66,44,63],"var(--series-1)")}</div>
        <div><dt><i class="f"></i>Something failed on the way</dt><dd>37<small>9%</small></dd>{spark([4,5,9,4,6,3,6],"var(--series-5)")}</div>
        <div><dt><i class="tl"></i>Usual wait for an answer</dt><dd>38 s</dd>{spark([36,41,44,35,38,33,39],"var(--series-2)")}</div>
      </dl>
      <div class="tr-dash">
        <nav class="tr-rail" aria-label="What to look for">
          <h2 class="tr-h">Needs attention</h2>
          {RAIL}
          <small>The number is how many Conversations it touches. Found by fixed rules, the same every time.</small>
        </nav>
        <section class="tr-main">
          <div class="tr-say"><sc-if value="{{{{ picked }}}}" hint-placeholder-val="{{{{ false }}}}"><b><span class="tr-sev {{{{ curSev }}}}">{{{{ curSevName }}}}</span>{{{{ curT }}}}</b><em>{{{{ curCost }}}}</em><p>{{{{ curD }}}} <u>{{{{ curRule }}}}</u></p></sc-if><sc-if value="{{{{ none }}}}" hint-placeholder-val="{{{{ true }}}}"><b>The week, question by question</b><em>412 questions</em><p>{INTRO} <u>Pick something on the left to see where it happened.</u></p></sc-if></div>
          <div class="tr-sky" onMouseLeave="{{{{ leave }}}}">{CHART}</div>
          <p class="tr-legend" style="margin-top:14px">{LEGEND}<span>In its own colour: what you picked on the left</span></p>
          <p class="tr-read"><b>{{{{ hovTip }}}}</b><span>{{{{ hovCv }}}}</span></p>
        </section>
      </div>
      <h2 class="tr-h">Conversations<span>{{{{ turnsNote }}}}</span></h2>
      <div class="tr-th" style="grid-template-columns:minmax(0,1.2fr) minmax(0,1.3fr) 90px 150px 84px;gap:0 22px"><span>Conversation</span><span>What was flagged in it</span><span>Questions</span><span>How its context grew</span><span style="text-align:right">At the end</span></div>
      <sc-for list="{{{{ turns }}}}" as="r" hint-placeholder-count="6"><a class="tr-crow" href="Study-Conversation.dc.html"><span><b>{{{{ r.t }}}}</b><small>{{{{ r.who }}}}</small></span><span class="tr-chips"><sc-for list="{{{{ r.chips }}}}" as="c" hint-placeholder-count="2"><span><svg class="icon tr-flag {{{{ c.sev }}}}" viewBox="0 0 16 16" aria-hidden="true"><path d="M4 14V2.5M4 3h8l-2 2.75L12 8.5H4"/></svg>{{{{ c.t }}}}</span></sc-for></span><span class="n">{{{{ r.nq }}}}</span><span class="cx"><sc-for list="{{{{ r.cx }}}}" as="g" hint-placeholder-count="8"><i style="{{{{ g.style }}}}"></i></sc-for></span><span class="e">{{{{ r.end }}}}</span></a></sc-for>
    </div>
  '''

# ================= data, board 2 =================
T=54.0
THINK='The person wants the pending tests split by the service that ordered them. The saved calculation groups by test only, so I need the ordering service from the orders view and a new query.'
SQL_BAD="select requester_service, count(*) as pending\nfrom service_request_flat\nwhere status = 'active'\n  and discharge_date between '2026-07-01' and '2026-09-30'\ngroup by requester_service"
SQL_OK=SQL_BAD.replace('requester_service','ordering_service')+'\norder by pending desc'
RES='[{"ordering_service":"Cardiology","pending":38},\n {"ordering_service":"General medicine","pending":31},\n {"ordering_service":"Oncology","pending":27},\n {"ordering_service":"Surgery","pending":22},\n {"ordering_service":"Nephrology","pending":14},\n {"ordering_service":"Other","pending":10}]'
ANSWER='Cardiology ordered the most tests that were still pending at discharge in Q3: 38 of 142. General medicine follows with 31 and Oncology with 27. I added the split by ordering service to the analysis.'
# name, kind, lane, start, end, thought, sentCap, sent(code?), backCap, back, bad
STEPS=[
 ('The Assistant thinks','m',0,0,9.2,THINK,'What it decided','Look for a tool that reads orders by service, then query the orders view.',False,'','',False),
 ('search_tools','tl',1,9.2,9.5,'','What it sent','{"query":"orders by ordering service"}',True,'What came back','3 tools: hfs_run_sql, hfs_get_view_definition, titration_get_view_sample_rows',False),
 ('hfs_run_sql','f',1,9.5,11.9,THINK,'What it sent',SQL_BAD,True,'What came back','column "requester_service" does not exist',True),
 ('The Assistant thinks again','m',0,11.9,19.7,'No such column. Read the columns of the view before writing the query again.','What it decided','Read the definition of service_request_flat.',False,'','',False),
 ('hfs_get_view_definition','tl',1,19.7,20.1,'','What it sent','{"view":"service_request_flat"}',True,'What came back','14 columns: id, patient_id, status, code, ordering_service, authored_on, discharge_date …',False),
 ('The Assistant thinks again','m',0,20.1,31.6,'','What it decided','Run the query again with ordering_service, then add the split to the page of the analysis.',False,'','',False),
 ('hfs_run_sql','tl',1,31.6,35.5,'','What it sent',SQL_OK,True,'What came back · 6 rows',RES,False),
 ('titration_edit_page','tl',1,35.5,36.7,'','What it sent','Tests pending at discharge · adds the section "By ordering service" · 1,240 characters',False,'What came back','Saved as revision 7',False),
 ('Checks the page it wrote','ck',1,36.7,40.0,'','','',False,'What came back','Passed on revision 7. The picture of the page is not kept.',False),
 ('The Assistant writes the answer','an',0,40.0,54.0,'','What it answered',ANSWER,False,'','',False),
]
def steprow(n,st):
    name,kind,lane,a,b,th,sc,sent,scode,bc,back,bad=st
    return {'n':n+1,'name':name,'kind':kind,'lane':lane,'mono':'' if kind in('m','ck','an') else 'mono','bad':'bad' if bad else '','dur':'failed' if bad else f'{b-a:.1f} s',
      'segStyle':f'left:{a/T*100:.2f}%;width:{(b-a)/T*100:.2f}%','thinkStyle':f'left:{a/T*100:.2f}%;width:{({0:3.1,3:1.2}.get(n,0))/T*100:.2f}%',
      'meta':f'Assistant · started at {a:.1f} s · took {b-a:.1f} s','tipMeta':f'at {a:.1f} s · took {b-a:.1f} s'+(' · failed' if bad else ''),'tip':((th or sent or back)[:150]+('…' if len(th or sent or back)>150 else '')),'tipr':'tipr' if a/T>.55 else '','thought':th,'hasThought':bool(th),'noThought':(kind in ('m','an') and not th and kind!='an'),
      'sentCap':sc,'sent':sent,'sentCode':bool(sent) and scode,'sentText':bool(sent) and not scode,
      'backCap':bc,'back':back,'hasBack':bool(back),'backCls':'tr-code bad' if bad else 'tr-code','isBad':bad}
SROWS=[steprow(n,st) for n,st in enumerate(STEPS)]
def view2(sel):
    st=[dict(r,cls='is-on' if r['n']-1==sel else '') for r in SROWS]
    v={'lane0':[r for r in st if r['lane']==0],'lane1':[r for r in st if r['lane']==1],'steps':st}
    v.update({'cur'+k[0].upper()+k[1:]:val for k,val in SROWS[sel].items()})
    v['think']=[r for r in st if r['n'] in (1,4)]
    return v
JS2='''class Component extends DCLogic {
  data() { return %s; }
  renderVals() {
    const d = this._d || (this._d = this.data());
    const sel = this.state && this.state.sel !== undefined ? this.state.sel : 2;
    const go = (v) => this.setState({ sel: Math.max(0, Math.min(d.length - 1, v)) });
    const st = d.map((r, i) => ({ ...r, cls: i === sel ? 'is-on' : '', pick: () => go(i) }));
    const out = { steps: st, lane0: st.filter((r) => r.lane === 0), lane1: st.filter((r) => r.lane === 1), think: st.filter((r) => r.n === 1 || r.n === 4), prev: () => go(sel - 1), next: () => go(sel + 1) };
    const c = d[sel];
    Object.keys(c).forEach((k) => { out['cur' + k.charAt(0).toUpperCase() + k.slice(1)] = c[k]; });
    return out;
  }
}''' % json.dumps(SROWS,separators=(',',':'))
def b2():
    ax=''.join(f'<span style="left:{t/T*100:.2f}%">{t} s</span>' for t in (0,10,20,30,40,50))
    return f'''<div class="cv-content">
      <p class="tr-crumb"><a href="Main.dc.html">Study</a>{FWD}<a href="Study-Conversation.dc.html">Tests pending at discharge, Q3 2026</a>{FWD}<b>Question 2 of 3</b></p>
      <div class="tr-top" style="margin-bottom:18px"><div><h1 class="page-head__title">Break it down by the service that ordered them</h1><p class="page-head__lede">Asked by Maya Okafor · Northgate Health · today 10:47</p></div><button class="cv-pill-btn">{DL} Export</button></div>
      <dl class="tr-stats"><div><i class="an"></i><dd>54 s</dd><dt>the person waited</dt></div><div><i class="m"></i><dd>4</dd><dt>times it stopped to think</dt></div><div><i class="tl"></i><dd>6</dd><dt>tools used, 1 failed</dt></div><div><i class="sl"></i><dd>96,480</dd><dt>tokens in · 3,412 out</dt></div></dl>
      <p class="tr-note sv-u">{flag("sv-u")}<span><b><span class="tr-sev sv-u">Urgent</span>The Assistant guessed a column name.</b> Step 3 failed on a column that does not exist, step 5 read the view and step 7 went through.</span><b>10.6 s lost</b></p>
      <div class="tr-lanes">
        <div class="tr-axis">{ax}</div>
        <div class="tr-lane"><span>Assistant</span><div><sc-for list="{{{{ lane0 }}}}" as="g" hint-placeholder-count="4"><button class="tr-seg {{{{ g.kind }}}} {{{{ g.tipr }}}} {{{{ g.cls }}}}" style="{{{{ g.segStyle }}}}" onClick="{{{{ g.pick }}}}" aria-label="{{{{ g.name }}}}">{{{{ g.n }}}}<span class="tr-tip"><b>{{{{ g.name }}}}</b><em>{{{{ g.tipMeta }}}}</em>{{{{ g.tip }}}}</span></button></sc-for><sc-for list="{{{{ think }}}}" as="k" hint-placeholder-count="2"><i class="tr-thk" style="{{{{ k.thinkStyle }}}}"></i></sc-for><i class="tr-veil"></i><i class="tr-head2"></i></div></div>
        <div class="tr-lane"><span>Tools</span><div><sc-for list="{{{{ lane1 }}}}" as="g" hint-placeholder-count="6"><button class="tr-seg {{{{ g.kind }}}} {{{{ g.tipr }}}} {{{{ g.cls }}}}" style="{{{{ g.segStyle }}}}" onClick="{{{{ g.pick }}}}" aria-label="{{{{ g.name }}}}">{{{{ g.n }}}}<span class="tr-tip"><b>{{{{ g.name }}}}</b><em>{{{{ g.tipMeta }}}}</em>{{{{ g.tip }}}}</span></button></sc-for><i class="tr-veil"></i><i class="tr-head2"></i></div></div>
        <p class="tr-legend"><span><i class="th"></i>Thinking</span><span><i class="m"></i>Deciding</span><span><i class="tl"></i>Using a tool</span><span><i class="ck"></i>Checking its page</span><span><i class="f"></i>A tool that failed</span><span><i class="an"></i>Writing the answer</span><span>Pick a bar to read that step</span></p>
      </div>
      <div class="tr-steps">
        <nav aria-label="Steps of the answer">
          <h2 class="tr-h">Steps<span>10, in order</span></h2>
          <sc-for list="{{{{ steps }}}}" as="p" hint-placeholder-count="10"><button class="tr-step {{{{ p.mono }}}} {{{{ p.bad }}}} {{{{ p.cls }}}}" onClick="{{{{ p.pick }}}}"><em>{{{{ p.n }}}}</em><i class="{{{{ p.kind }}}}"></i><span>{{{{ p.name }}}}</span><u>{{{{ p.dur }}}}</u></button></sc-for>
        </nav>
        <section class="tr-det" aria-label="The step picked">
          <h2>{{{{ curName }}}}<sc-if value="{{{{ curIsBad }}}}" hint-placeholder-val="{{{{ true }}}}"><span class="tag tag--danger">Failed</span></sc-if></h2>
          <p class="meta">{{{{ curMeta }}}}</p>
          <sc-if value="{{{{ curHasThought }}}}" hint-placeholder-val="{{{{ true }}}}"><p class="tr-cap">What it thought just before</p><p class="tr-tx" style="margin-bottom:20px">{{{{ curThought }}}}</p></sc-if>
          <sc-if value="{{{{ curNoThought }}}}" hint-placeholder-val="{{{{ false }}}}"><p class="tr-cap">What it thought</p><p class="tr-tx" style="margin-bottom:20px;color:var(--muted)">The model returned no thinking for this request.</p></sc-if>
          <div class="tr-story">
            <sc-if value="{{{{ curSentCode }}}}" hint-placeholder-val="{{{{ true }}}}"><div><p class="tr-cap">{{{{ curSentCap }}}}</p><pre class="tr-code">{{{{ curSent }}}}</pre></div></sc-if>
            <sc-if value="{{{{ curSentText }}}}" hint-placeholder-val="{{{{ false }}}}"><div><p class="tr-cap">{{{{ curSentCap }}}}</p><p class="tr-tx">{{{{ curSent }}}}</p></div></sc-if>
            <sc-if value="{{{{ curHasBack }}}}" hint-placeholder-val="{{{{ true }}}}"><div><p class="tr-cap">{{{{ curBackCap }}}}</p><pre class="{{{{ curBackCls }}}}">{{{{ curBack }}}}</pre></div></sc-if>
          </div>
          <div class="tr-nav"><button class="cv-pill-btn" onClick="{{{{ prev }}}}">{BACK} Earlier step</button><button class="cv-pill-btn" onClick="{{{{ next }}}}">Later step {FWD}</button></div>
        </section>
      </div>
    </div>
  '''

# ================= data, board 3: a Conversation =================
PARTS=[('ci','Instructions'),('cd','Tool definitions'),('cc','Questions and answers'),('cr','Tool results'),('cf','Documents')]
# instructions, tool definitions, conversation, tool results, documents, reused from cache
REQS=[(1,1,6200,5400,300,3000,0,0),(1,2,6200,5400,700,3880,0,14900),(1,3,6200,5400,900,4630,0,16180),
      (2,1,6200,5400,2300,7000,0,17130),(2,2,6200,7300,2700,7100,0,6200),(2,3,6200,7300,2900,8840,0,23300),(2,4,6200,7300,3100,10440,0,25240),
      (3,1,6200,7300,3700,10440,0,27040),(3,2,6200,7300,3900,10440,560,27640)]
QNAMES={1:'How many tests were still pending when patients were discharged in Q3?',2:'Break it down by the service that ordered them',3:'What does the attached policy say about follow-up?'}
ORD={1:'1st',2:'2nd',3:'3rd',4:'4th'}
CMAX=30000
def fmt(n): return f'{n:,}'
RW,RH,RL,RR,RT,RB=720,290,44,696,40,246
def rx(i): return RL+i*(RR-RL)/8
def ry(v): return RB-(RB-RT)*v/CMAX
def river():
    cols=['var(--series-6)','color-mix(in srgb,var(--series-2) 45%,var(--bg-content))','var(--series-1)','var(--series-2)','var(--series-3)']
    vals=[r[2:7] for r in REQS]; cum=[[sum(v[:k]) for k in range(6)] for v in vals]
    def line(k,rev=False):
        pts=[(rx(i),ry(c[k])) for i,c in enumerate(cum)]
        if rev: pts=pts[::-1]
        d=f'{pts[0][0]:.1f},{pts[0][1]:.1f}'
        for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
            m=(x0+x1)/2; d+=f' C{m:.1f},{y0:.1f} {m:.1f},{y1:.1f} {x1:.1f},{y1:.1f}'
        return d
    o=f'<svg viewBox="0 0 {RW} {RH}" role="img" aria-label="The context of the Conversation, growing from 14,900 to 28,400 tokens over its three questions, split by what fills it">'
    # the three questions as bands
    edges=[rx(0)-20,(rx(2)+rx(3))/2,(rx(6)+rx(7))/2,rx(8)+20]
    names=['','','']
    for q in range(3):
        if q==1: o+=f'<rect x="{edges[q]:.1f}" y="{RT-30}" width="{edges[q+1]-edges[q]:.1f}" height="{RB-RT+30}" fill="var(--series-1)" opacity=".06"/>'
        o+=f'<text class="qn" x="{edges[q]+10:.1f}" y="{RT-14}">Question {q+1}</text><text class="qt" x="{edges[q]+84:.1f}" y="{RT-14}">{names[q]}</text>'
    for v in (10000,20000,30000): o+=f'<line class="gl" x1="{RL-18}" x2="{RW}" y1="{ry(v):.1f}" y2="{ry(v):.1f}"/><text x="0" y="{ry(v)+4:.1f}">{v//1000}k</text>'
    o+='<g class="lay">'
    for k in range(5):
        o+=f'<path d="M{line(k)} L{line(k+1,True)} Z" fill="{cols[k]}" opacity=".92"/>'
    o+=f'<path d="M{line(5)}" fill="none" stroke="var(--text-strong)" stroke-width="1.5"/>'
    for i,c in enumerate(cum): o+=f'<circle cx="{rx(i):.1f}" cy="{ry(c[5]):.1f}" r="3.5" fill="var(--bg-content)" stroke="var(--text-strong)" stroke-width="1.5"/>'
    o+='</g>'
    # what happened where
    x,y=rx(4),ry(cum[4][5]); o+=f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{y-8:.1f}" y2="{y-34:.1f}" stroke="var(--series-6)" stroke-width="1.5"/><circle cx="{x:.1f}" cy="{y-38:.1f}" r="5" fill="var(--series-6)"/><text class="flag" x="{x-10:.1f}" y="{y-34:.1f}" text-anchor="end">Tools added: the cache is thrown away</text>'
    x,y=rx(8),ry(cum[8][5]); o+=f'<text class="flag" x="{x:.1f}" y="{RB+18}" text-anchor="end">28,400 at the end</text><text class="flag" x="{rx(0):.1f}" y="{RB+18}">14,900 at the start</text>'
    return o+'</svg>'
def hits():
    st=(RR-RL)/8
    return [{'style':f'left:{(rx(i)-st/2)/RW*100:.2f}%;width:{st/RW*100:.2f}%'} for i in range(9)]
def reqrow(ix,r):
    q,k,*vals,cached=r; tot=sum(vals)
    return {'ix':ix,'total':fmt(tot),'labStyle':f'bottom:calc({tot/CMAX*100:.2f}% + 6px)',
      'segs':[{'cls':c,'style':f'height:{v/CMAX*100:.2f}%;animation-delay:{ix*70}ms'} for (c,_),v in zip(PARTS,vals) if v],
      'hit':hits()[ix]['style'],'side':'lft' if ix>=5 else '','title':f'Question {q} · the {ORD[k]} time it stopped to think','sub':f'{fmt(tot)} tokens sent to the model',
      'parts':[{'cls':c,'name':n,'style':f'width:{v/11000*100:.1f}%','pw':f'width:{v/tot*100:.2f}%','tok':fmt(v),'pct':f'{v/tot*100:.0f}%'} for (c,n),v in zip(PARTS,vals)],
      'cachedStyle':f'width:{cached/tot*100:.1f}%','freshStyle':f'width:{(tot-cached)/tot*100:.1f}%',
      'paidNote':f'{fmt(cached)} reused from the cache · {fmt(tot-cached)} paid in full'}
RROWS=[reqrow(i,r) for i,r in enumerate(REQS)]
assert [sum(r[2:7]) for r in REQS]==[14900,16180,17130,20900,23300,25240,27040,27640,28400]
FINDS=[{'sev':'sv-u','cls':'al','go':4,'t':'Guessed a column name in question 2','d':'A query failed on a column that does not exist; it read the view and asked again. Open question 2 to see it.','n':'10.6 s lost'},
       {'sev':'sv-n','cls':'al','go':4,'t':'Adding tools threw the cache away','d':'search_tools added two tools, so everything after the instructions was paid in full again on the next request.','n':'17,100 tokens'},
       {'sev':'sv-n','cls':'al','go':8,'t':'Tool results are 37% of the context','d':'The largest, the shape of the data read in question 1 (3,000 tokens), has been sent with all 9 requests.','n':'10,440 tokens'},
       {'sev':'sv-n','cls':'al','go':8,'t':'21 tools are offered, 6 were used','d':'Their definitions go with every request of the Conversation.','n':'7,300 each time'}]
QSEG={1:'m:6 tl:2.5 m:7 tl:3.4 ck:3.1 m:19',2:'th:3.1 m:6.1 tl:.3 f:2.4 th:1.2 m:6.6 tl:.4 m:11.5 tl:3.9 tl:1.2 ck:3.3 m:14',3:'m:5.4 tl:11.9 m:8.2 ck:2.5 m:10'}
def qrow(n,m):
    sg=segs(QSEG[n]); tot=sum(v for _,v in sg); sg=sg[:-1]+[('an',sg[-1][1])]
    return {'n':f'Question {n}','q':QNAMES[n],'m':m,'sec':f'{tot:.0f} s','segs':[{'cls':k,'style':f'width:{v/54*100:.2f}%'} for k,v in sg]}
QROWS=[qrow(1,'3 times it stopped to think · 48,210 tokens'),qrow(2,'4 times it stopped to think · 96,480 tokens'),qrow(3,'2 times, plus 2 of the Document reader · 74,240 tokens')]
def view3(sel):
    v={'reqs':[dict(r,cls='is-on' if r['ix']==sel else '') for r in RROWS],'finds':FINDS,'qrows':QROWS}
    v.update({'cur'+k[0].upper()+k[1:]:val for k,val in RROWS[sel].items()})
    return v
JS3='''class Component extends DCLogic {
  data() { return %s; }
  renderVals() {
    const d = this._d || (this._d = this.data());
    const sel = this.state && this.state.sel !== undefined ? this.state.sel : 8;
    const go = (v) => this.setState({ sel: v });
    const out = { reqs: d.reqs.map((r) => ({ ...r, cls: r.ix === sel ? 'is-on' : '', pick: () => go(r.ix) })), finds: d.finds.map((f) => ({ ...f, pick: () => go(f.go) })), qrows: d.qrows };
    const c = d.reqs[sel];
    Object.keys(c).forEach((k) => { out['cur' + k.charAt(0).toUpperCase() + k.slice(1)] = c[k]; });
    return out;
  }
}''' % json.dumps({'reqs':RROWS,'finds':FINDS,'qrows':QROWS},separators=(',',':'))

def b3():
    return f'''<div class="cv-content">
      <p class="tr-crumb"><a href="Main.dc.html">Study</a>{FWD}<b>Tests pending at discharge, Q3 2026</b></p>
      <div class="tr-top" style="margin-bottom:18px"><div><h1 class="page-head__title">Tests pending at discharge, Q3 2026</h1><p class="page-head__lede">A Conversation of Maya Okafor · Northgate Health · today 10:42 to 10:53</p></div><button class="cv-pill-btn">{DL} Export</button></div>
      <dl class="tr-stats"><div><i class="m"></i><dd>3</dd><dt>questions</dt></div><div><i class="tl"></i><dd>28,400</dd><dt>tokens of context at the end, 14% full</dt></div><div><i class="an"></i><dd>79%</dd><dt>reused from the cache</dt></div><div><i class="sl"></i><dd>218,930</dd><dt>tokens in · 8,160 out</dt></div></dl>
      <div class="tr-dash">
        <nav class="tr-rail" aria-label="This Conversation">
          <h2 class="tr-h">Needs attention here</h2>
          <sc-for list="{{{{ finds }}}}" as="f" hint-placeholder-count="4"><button class="tr-rr wrap {{{{ f.sev }}}}" onClick="{{{{ f.pick }}}}"><svg class="icon tr-flag {{{{ f.sev }}}}" viewBox="0 0 16 16" aria-hidden="true"><path d="M4 14V2.5M4 3h8l-2 2.75L12 8.5H4"/></svg><span>{{{{ f.t }}}}</span><b>{{{{ f.n }}}}</b></button></sc-for>
          <small>Rose is urgent, grey is a note. Pick one and the chart goes to where it happened.</small>
          <h2 class="tr-h" style="margin-top:30px">Its questions<span>open one, step by step</span></h2>
          <sc-for list="{{{{ qrows }}}}" as="q" hint-placeholder-count="3"><a class="tr-q" href="Study-Question.dc.html"><b>{{{{ q.q }}}}</b><em>{{{{ q.sec }}}}</em><span class="tk"><sc-for list="{{{{ q.segs }}}}" as="g" hint-placeholder-count="6"><i class="{{{{ g.cls }}}}" style="{{{{ g.style }}}}"></i></sc-for></span></a></sc-for>
        </nav>
        <section class="tr-main">
          <h2 class="tr-h">How the context grew<span>what the Assistant carried each time it stopped to think · pick a point</span></h2>
          <div class="tr-river">{river()}<div class="tr-hits"><sc-for list="{{{{ reqs }}}}" as="r" hint-placeholder-count="9"><button class="tr-hit {{{{ r.side }}}} {{{{ r.cls }}}}" style="{{{{ r.hit }}}}" onClick="{{{{ r.pick }}}}" aria-label="{{{{ r.title }}}}"><i></i><b>{{{{ r.total }}}}</b></button></sc-for></div></div>
          <div class="tr-at">
            <h2 class="tr-h">{{{{ curTitle }}}}<span>{{{{ curSub }}}}</span></h2>
            <div class="tr-at__bar"><sc-for list="{{{{ curParts }}}}" as="p" hint-placeholder-count="5"><i class="{{{{ p.cls }}}}" style="{{{{ p.pw }}}}"></i></sc-for></div>
            <div class="tr-at__keys"><sc-for list="{{{{ curParts }}}}" as="p" hint-placeholder-count="5"><div><i class="{{{{ p.cls }}}}"></i>{{{{ p.name }}}}<b>{{{{ p.tok }}}}<small>{{{{ p.pct }}}}</small></b></div></sc-for></div>
            <div class="tr-at__paid"><span>{{{{ curPaidNote }}}}</span><div class="tr-paid"><i class="cf" style="{{{{ curCachedStyle }}}}"></i><i class="f" style="{{{{ curFreshStyle }}}}"></i></div></div>
          </div>
        </section>
      </div>
    </div>
  '''

# ================= a small stand-in for the canvas runtime, to look at a board =================
def look(scope,path):
    cur=None
    parts=path.split('.')
    for sc in reversed(scope):
        if parts[0] in sc: cur=sc[parts[0]]; break
    else:
        return {'true':True,'false':False}.get(path,'')
    for p in parts[1:]: cur=cur[p]
    return cur
def block(t,tag,pos):
    """end of the element opened at pos, with nesting"""
    depth=0
    for m in re.finditer(r'<(/?)%s\b'%tag,t[pos:]):
        depth+=-1 if m.group(1) else 1
        if depth==0: return pos+m.start()
def expand(t,scope):
    out=''
    while True:
        m=re.search(r'<(sc-for|sc-if)\b([^>]*)>',t)
        if not m: break
        out+=holes(t[:m.start()],scope)
        end=block(t,m.group(1),m.start()); inner=t[m.end():end]; rest=t[end+len(m.group(1))+3:]
        attrs=m.group(2)
        if m.group(1)=='sc-for':
            lst=look(scope,re.search(r'list="\{\{\s*([\w.]+)\s*\}\}"',attrs).group(1)); name=re.search(r'as="(\w+)"',attrs).group(1)
            for it in lst: out+=expand(inner,scope+[{name:it}])
        else:
            if look(scope,re.search(r'value="\{\{\s*([\w.]+)\s*\}\}"',attrs).group(1)): out+=expand(inner,scope)
        t=rest
    return out+holes(t,scope)
def holes(t,scope):
    t=re.sub(r'\son[A-Z]\w+="\{\{[^}]*\}\}"','',t)
    return re.sub(r'\{\{\s*([\w.]+)\s*\}\}',lambda m:html.escape(str(look(scope,m.group(1))),quote=True),t)

def board(title,body,js,h):
    p=PRE.replace('<title>Library</title>',f'<title>{title}</title>').replace('</style>\n</helmet>',CSS+'</style>\n</helmet>').replace('min-height:900px',f'min-height:{h}px')
    assert '.tr-figs' in p
    tail=f'''<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":{h}}}}}'>\n{js}\n</script>\n</body>\n</html>\n'''
    return p+body+MID+tail, p+body+MID+'</body></html>'
boards=[('Main.dc.html','1 · Study: the insights of the week and the Conversations they flag → open one',b1(),JS1,view1(None),1370),
        ('Study-Conversation.dc.html','2 · One Conversation: its context and its questions → open a question',b3(),JS3,view3(8),880),
        ('Study-Question.dc.html','3 · One question, step by step → open a step',b2(),JS2,view2(2),900)]
cj={"v":3,"createdOnFiles":{"v":1,"at":"2026-12-21T12:00:00Z"},"title":"Admin · proposal 2026-12-21","launch":{"view":"canvas"},"pages":[],"boards":{},"order":[],
 "notes":{"t1":{"x":0,"y":-300,"text":"Study the Assistant: one flow in three screens (press Play on the first and click through)","kind":"title1","maxW":2960}},
 "designSystems":[{"title":"Titration Design System","namespace":"titration","artifact":"https://claude.ai/artifact/19o4VfMviVLUmAhnMyovqj","version":"1791485698-1fc9","copiedAt":"2026-12-21T12:00:00Z"}]}
x=0; os.makedirs(STAGE,exist_ok=True)
OPTS=[('Option-Hours.dc.html','Option B · the week by day and hour: when people ask, and when it goes wrong',b1('b'),JS1,view1(None),1330),('Option-Waits.dc.html','Option C · the week by how long each question took: the slow ones stand apart',b1('c'),JS1,view1(None),1330)]
BOARD_Y={}
for f,t,b,js,view,h in boards:
    full,static=board(t,b,js,h)
    open(os.path.join(OUT,f),'w').write(full)
    open(os.path.join(STAGE,f.replace('.dc.html','.html')),'w').write(expand(static,[view]).replace('<x-dc>','<style>x-dc,helmet{display:block}</style><x-dc>',1))
    cj['boards'][f]={"x":x,"y":0,"w":1440,"h":h,"title":t,"expand":"fill","is_interactive":True}; cj['order'].append(f); x+=1520
json.dump(cj,open(os.path.join(OUT,'canvas.json'),'w'),indent=1)
# a second still of the first board, with an insight picked, to look at
_full,_static=board('Study, an insight picked',b1(),JS1,1290)
open(os.path.join(STAGE,'Main-Lens.html'),'w').write(expand(_static,[view1(1)]).replace('<x-dc>','<style>x-dc,helmet{display:block}</style><x-dc>',1))
