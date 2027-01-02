# ゼヴの顔の絵を 描く(SVG → PNG)。場所は 手本の画素(正面のコマ)。まぶた・白目・瞳を 別々に出す(58章の作り)
import io,sys,os,numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
N=1536;Sx=72.;Y0=198.;K=N/Sx;SK='#fde5da'
def svg(body,bg=None):return f'<svg xmlns="http://www.w3.org/2000/svg" width="{N}" height="{N}" viewBox="{-Sx/2} {Y0} {Sx} {Sx}">'+DEF+(f'<rect x="{-Sx/2}" y="{Y0}" width="{Sx}" height="{Sx}" fill="{bg}"/>' if bg else '')+body+'</svg>'
# 目の形: 内 11 → 外 31.5, 上 220.5 → 下 234。 上は 平たく, 目じりが すこし 下がる
MEP='M11.6,226.6 C12.6,223.4 15.2,221.0 19,220.4 C23.6,220 28.4,221.4 31.4,225.2 C30.8,229.4 27.6,233.0 22.4,233.9 C17.4,234.2 13.2,231.6 11.6,228.2 Z'
DEF=f'''<defs>
<linearGradient id="lash" x1="10" x2="33" y1="0" y2="0" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#6a3038"/><stop offset=".25" stop-color="#33181f"/><stop offset="1" stop-color="#1c1118"/></linearGradient>
<linearGradient id="iris" x1="0" x2="0" y1="219" y2="232.4" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#3c1620"/><stop offset=".20" stop-color="#6d1a28"/><stop offset=".42" stop-color="#a82236"/><stop offset=".66" stop-color="#cf3148"/><stop offset=".86" stop-color="#e8616a"/><stop offset="1" stop-color="#f29a98"/></linearGradient>
<radialGradient id="rim" cx="18.6" cy="225.7" r="6.6" gradientUnits="userSpaceOnUse" gradientTransform="translate(18.6 225.7) scale(.89 1) translate(-18.6 -225.7)"><stop offset=".74" stop-color="#56101e" stop-opacity="0"/><stop offset=".91" stop-color="#56101e" stop-opacity=".55"/><stop offset="1" stop-color="#3c0c18" stop-opacity=".92"/></radialGradient>
<linearGradient id="shiro" x1="0" x2="0" y1="220.5" y2="234" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#c9b9c0"/><stop offset=".26" stop-color="#eee6ea"/><stop offset=".5" stop-color="#fdfbfb"/><stop offset="1" stop-color="#ffffff"/></linearGradient>
<radialGradient id="hoo" cx="0" cy="0" r="1" gradientTransform="translate(22 239.5) scale(10.5 6.4)" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#f7b0a8" stop-opacity=".62"/><stop offset=".5" stop-color="#f9bcb2" stop-opacity=".34"/><stop offset="1" stop-color="#fbccc2" stop-opacity="0"/></radialGradient>
<linearGradient id="kage" x1="0" x2="0" y1="198" y2="222" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#d9a294" stop-opacity=".85"/><stop offset=".55" stop-color="#eebfae" stop-opacity=".55"/><stop offset="1" stop-color="#f6cfc0" stop-opacity="0"/></linearGradient>
<filter id="b3" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation=".22"/></filter><filter id="b6" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation=".55"/></filter><filter id="b1" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation=".08"/></filter>
<clipPath id="me"><path d="{MEP}"/></clipPath><clipPath id="ir"><ellipse cx="18.6" cy="225.7" rx="5.85" ry="6.6"/></clipPath></defs>'''
SHIRO=f'<path d="{MEP}" fill="url(#shiro)"/>'
def hitomi(s):      # 赤い瞳。光は 小さな 丸 1つ(手本)。両目とも 同じ がわ
    h=lambda x,y,rx,ry,c,o,f='b1':f'<ellipse cx="{18.6+s*x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" opacity="{o}" filter="url(#{f})"/>'
    return f'''<g clip-path="url(#ir)"><rect x="11" y="218" width="16" height="16" fill="url(#iris)"/>
<path d="M12.8,224.4 C14.8,227 16.6,227.4 18.6,227.4 C20.6,227.4 22.4,227 24.4,224.4 L24.4,218 L12.8,218 Z" fill="#4a121e" opacity=".58" filter="url(#b3)"/>
<ellipse cx="18.6" cy="230.2" rx="3.7" ry="1.9" fill="#f8a8a0" opacity=".6" filter="url(#b6)"/>
<ellipse cx="18.6" cy="225.4" rx="2.0" ry="2.6" fill="#30070f" filter="url(#b1)"/>
<path d="M14.6,223.2 C15.6,221.2 21.6,221.2 22.6,223.2 C21,222.5 16.2,222.5 14.6,223.2 Z" fill="#a98088" opacity=".55" filter="url(#b3)"/>
<rect x="11" y="218" width="16" height="16" fill="url(#rim)"/></g>'''+h(.9,223.9,1.12,1.12,'#ffffff',.98)+h(-2.5,228.9,.55,.7,'#ffd0cc',.7)
MABUTA='''<path d="M10.4,227.2 C11.0,223.2 14.2,219.6 18.8,218.5 C24,217.6 29,218.9 33.4,222.0 C32.9,222.9 32.6,223.3 32.2,223.5 C32.6,224.6 32.4,225.6 31.6,226.6 C29.8,223.2 25,221.0 19.6,221.3 C15.6,221.6 12.6,223.9 11.4,227.6 Z" fill="url(#lash)"/>
<path d="M30.2,220.6 C32,220.6 33.8,219.9 35.2,218.8 C34.9,220.9 33.6,222.4 32,223.2 Z M28.4,219.3 C29.6,219.1 30.9,218.4 31.8,217.5 C31.7,219 31,220.1 30,220.7 Z" fill="#1c1118"/>
<path d="M31.0,227.6 C30.2,230.2 28.2,232.5 25.6,233.6" fill="none" stroke="#6a3038" stroke-width=".55" stroke-linecap="round"/><path d="M27.8,233.0 C24.6,234.8 18.6,235.2 15,233.2" fill="none" stroke="#a0625c" stroke-width=".42" stroke-linecap="round"/>
<path d="M27.0,233.5 l.9,1.3 M24.8,234.4 l.5,1.3 M22.4,234.8 l.1,1.2" stroke="#4a2228" stroke-width=".42" stroke-linecap="round"/>
<path d="M11.4,221.6 C14,217.9 18.6,215.7 23.4,215.8 C26.6,216 29.4,216.9 31.6,218.2" fill="none" stroke="#c4775a" stroke-width=".62" stroke-linecap="round" opacity=".85"/>'''
both=lambda f:''.join(f'<g transform="scale({s} 1)">{f(s) if callable(f) else f}</g>' for s in(1,-1))
def mayu(up=0,inn=0):return f'<path d="M9.4,{212.6-up-inn} C14,{210.0-up} 20,{208.2-up} 27.4,{210.4-up*.8} C20,{209.3-up} 14.4,{210.9-up} 9.7,{213.5-up-inn} Z" fill="#2c2228" stroke="#2c2228" stroke-width=".22" stroke-linejoin="round"/>'
HANA='<ellipse cx="-.2" cy="238.6" rx="1.6" ry="1.1" fill="#fffaf6" opacity=".85" filter="url(#b3)"/><path d="M.5,240.6 C.9,241 .9,241.6 .6,242" fill="none" stroke="#9a6a60" stroke-width=".5" stroke-linecap="round"/>'
KAGE=f'<rect x="{-Sx/2}" y="{Y0}" width="{Sx}" height="24" fill="url(#kage)"/>'      # 前髪の 影
def kuchi(k):
    if k=='toji':return '<path d="M-6.0,252.2 C-4.4,254.2 -2,254.7 0,254.7 C2,254.7 4.6,254.1 6.2,252.0" fill="none" stroke="#8a4a46" stroke-width=".55" stroke-linecap="round"/><path d="M-6.4,251.8 L-5.5,252.9 M6.6,251.6 L5.7,252.7" stroke="#6a3236" stroke-width=".62" stroke-linecap="round"/><path d="M-1.6,257.2 C-.6,257.5 .6,257.5 1.6,257.2" fill="none" stroke="#e0a79d" stroke-width=".36" stroke-linecap="round"/>'
    if k=='ko':return '<path d="M-4,252.8 C-2.6,251.8 2.6,251.8 4,252.8 C3.4,255.6 1.9,256.7 0,256.7 C-1.9,256.7 -3.4,255.6 -4,252.8 Z" fill="#9c3a42"/><path d="M-2.6,255.4 C-1.2,254.5 1.2,254.5 2.6,255.4 C1.9,256.4 1,256.7 0,256.7 C-1,256.7 -1.9,256.4 -2.6,255.4 Z" fill="#ec918e"/><path d="M-4.5,252.6 C-2.6,251.6 2.6,251.6 4.5,252.6" fill="none" stroke="#6a3236" stroke-width=".5" stroke-linecap="round"/>'
    if k=='ake':return '<clipPath id="kc"><path d="M-6.6,251.8 C-3,251 3,251 6.6,251.8 C5.4,255.9 3,257.7 0,257.7 C-3,257.7 -5.4,255.9 -6.6,251.8 Z"/></clipPath><path d="M-6.6,251.8 C-3,251 3,251 6.6,251.8 C5.4,255.9 3,257.7 0,257.7 C-3,257.7 -5.4,255.9 -6.6,251.8 Z" fill="#9c3a42"/><g clip-path="url(#kc)"><path d="M-6,250 L6,250 L5.4,252.6 C3,252.3 -3,252.3 -5.4,252.6 Z" fill="#fff8f4"/><ellipse cx="0" cy="257.4" rx="4.6" ry="2.9" fill="#ec918e"/></g><path d="M-7,251.5 C-3,250.8 3,250.8 7,251.5" fill="none" stroke="#6a3236" stroke-width=".52" stroke-linecap="round"/><path d="M-6.5,252 C-5.3,256 -3,257.9 0,257.9 C3,257.9 5.3,256 6.5,252" fill="none" stroke="#a5564f" stroke-width=".36"/>'
HOO=KAGE+both(f'<rect x="8" y="230" width="28" height="18" fill="url(#hoo)"/>')
TOJI=both('<path d="M11.4,228.4 C15,232 25,232.6 31.4,227.0 C32.4,227.4 33.4,227.4 34.4,227.0 C33.8,228.4 32.8,229.2 31.6,229.4 C26,234 15.4,233.8 11,229.2 Z" fill="url(#lash)"/><path d="M28.6,231.4 C29.8,232.4 31.2,232.6 32.4,232.2 C31,233.4 28.6,233.2 27.2,232.2 Z" fill="#1c1118"/><path d="M13,223.4 C17,221 25,221 29,223.6" fill="none" stroke="#c4775a" stroke-width=".5" stroke-linecap="round" opacity=".7"/>')
NIKO=both('<path d="M10.8,230.4 C13.4,224.6 18,222.2 22.4,222.8 C27,223.4 30.4,226.4 32.8,230.0 C31.8,230.6 31.2,230.4 30.6,229.8 C28.2,227 25.6,225.2 22,225 C18,224.8 14.6,226.8 12,230.8 Z" fill="url(#lash)"/><path d="M29.6,224.8 C31.2,224.6 32.6,223.8 33.6,222.6 C33.4,224.6 32.4,226 31.2,226.8 Z" fill="#1c1118"/><path d="M13.6,221.4 C17.4,218.8 24,218.6 28.4,221" fill="none" stroke="#c4775a" stroke-width=".5" stroke-linecap="round" opacity=".7"/>')
ME=both(lambda s:SHIRO+f'<g clip-path="url(#me)">{hitomi(s)}<path d="M9,219 L34,219 L34,222.6 C26,220.6 16,221.4 11,226 Z" fill="#5a3a48" opacity=".28" filter="url(#b3)"/></g>'+MABUTA)
KAO={'':both(mayu(0))+ME+HANA+kuchi('toji'),'ko':both(mayu(0))+ME+HANA+kuchi('ko'),'ake':both(mayu(0))+ME+HANA+kuchi('ake'),'niko':both(mayu(1.4))+NIKO+HANA+kuchi('ake'),'blink':both(mayu(-.4))+TOJI+HANA+kuchi('toji')}
if __name__=='__main__':
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page(viewport={'width':N,'height':N})
        def rd(s,tr=False):g.set_content('<style>body{margin:0;background:transparent}</style>'+s);return Image.open(io.BytesIO(g.screenshot(omit_background=tr)))
        for k,v in KAO.items():
            im=rd(svg(HOO+v,SK)).convert('RGB');im.save('zev/kao.png' if k=='' else f'zev/kao_{k}.png');(im.save(f'game/models/zev_{k}.webp',quality=92) if k else 0)
        W=rd(svg(both(SHIRO)),True);I=rd(svg(both(hitomi)),True);y0,y1=int(.26*N),int(.54*N);o=Image.new('RGBA',(N,(y1-y0)*2))
        def bleed(im):      # すける所の色を まわりの色で うめる(はしが 黒く ならない)
            a=np.asarray(im).astype(float);c=a[...,:3].copy();m=a[...,3]>250
            from scipy.ndimage import distance_transform_edt as E
            ix=E(~m,return_distances=False,return_indices=True);c=c[ix[0],ix[1]];return Image.fromarray(np.dstack([c,a[...,3]]).clip(0,255).astype('u1'),'RGBA')
        o.paste(bleed(W).crop((0,y0,N,y1)),(0,0));o.paste(bleed(I).crop((0,y0,N,y1)),(0,y1-y0));o.save('game/models/zev_me.webp',quality=94,exact=True);b.close()
