# ミレイの顔の絵を 描く(SVG → PNG)。場所は 手本の画素(正面のコマ)。まぶた・白目・瞳を 別々に出す(58章の作り)
import io,sys,os,numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
N=1536;Sx=88.;Y0=121.;K=N/Sx;SK='#fde2d8'
def svg(body,bg=None):return f'<svg xmlns="http://www.w3.org/2000/svg" width="{N}" height="{N}" viewBox="-44 {Y0} {Sx} {Sx}">'+DEF+(f'<rect x="-44" y="{Y0}" width="{Sx}" height="{Sx}" fill="{bg}"/>' if bg else '')+body+'</svg>'
DEF='''<defs>
<linearGradient id="lash" x1="12" x2="38" y1="0" y2="0" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#c4686a"/><stop offset=".20" stop-color="#8a3a42"/><stop offset=".42" stop-color="#4a2028"/><stop offset=".72" stop-color="#3c1a22"/><stop offset="1" stop-color="#7c3438"/></linearGradient>
<linearGradient id="iris" x1="0" x2="0" y1="152.6" y2="169.6" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#1f2858"/><stop offset=".22" stop-color="#2c3d7c"/><stop offset=".44" stop-color="#40609f"/><stop offset=".60" stop-color="#7d9bd6"/><stop offset=".78" stop-color="#bccbf3"/><stop offset="1" stop-color="#eef2ff"/></linearGradient>
<radialGradient id="rim" cx="21" cy="161.2" r="8.5" gradientUnits="userSpaceOnUse" gradientTransform="translate(21 161.2) scale(.80 1) translate(-21 -161.2)"><stop offset=".72" stop-color="#1c2654" stop-opacity="0"/><stop offset=".90" stop-color="#1c2654" stop-opacity=".62"/><stop offset="1" stop-color="#161d44" stop-opacity=".95"/></radialGradient>
<linearGradient id="shiro" x1="0" x2="0" y1="153" y2="169" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#cfc3d6"/><stop offset=".28" stop-color="#efe6ee"/><stop offset=".6" stop-color="#fbf6f8"/><stop offset="1" stop-color="#f8ecec"/></linearGradient>
<radialGradient id="hoo" cx="0" cy="0" r="1" gradientTransform="translate(28 174) scale(11.5 7.6)" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#f9a9a4" stop-opacity=".74"/><stop offset=".5" stop-color="#fab4ae" stop-opacity=".42"/><stop offset="1" stop-color="#fbc4bc" stop-opacity="0"/></radialGradient>
<filter id="b3" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation=".28"/></filter><filter id="b6" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation=".7"/></filter><filter id="b1" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation=".10"/></filter>
<clipPath id="me"><path d="M13.2,158.6 C15,154.6 18.5,152.6 23,152.6 C28.5,152.8 32.6,157 34.6,162.6 C32.6,166.8 28.6,169.3 23.6,169.5 C18.4,169.5 14.4,167 13.2,162 Z"/></clipPath><clipPath id="ir"><path d="M14.3,160.4 C14.3,155.6 16.6,152 21,152 C25.5,152 27.8,155.6 27.8,160.4 C27.8,165.8 25.4,169.6 21.1,169.7 C16.8,169.6 14.3,165.8 14.3,160.4 Z"/></clipPath></defs>'''
MEP='M13.2,158.6 C15,154.6 18.5,152.6 23,152.6 C28.5,152.8 32.6,157 34.6,162.6 C32.6,166.8 28.6,169.3 23.6,169.5 C18.4,169.5 14.4,167 13.2,162 Z'
SHIRO=f'<path d="{MEP}" fill="url(#shiro)"/>'
def hitomi(s):      # 瞳。s=+1 本人の左(絵の右)。光は 両目とも 左上(鏡にしない)
    h=lambda x,y,rx,ry,c,o,f='b1',r=0:f'<ellipse cx="{21+s*x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" opacity="{o}" filter="url(#{f})" transform="rotate({s*r} {21+s*x} {y})"/>'
    return f'''<g clip-path="url(#ir)"><rect x="13" y="151" width="16" height="20" fill="url(#iris)"/>
<ellipse cx="21" cy="166.6" rx="5.4" ry="3.3" fill="#f3f6ff" opacity=".85" filter="url(#b6)"/>
<path d="M14.5,158.2 C16.6,161.8 18.6,162.6 21,162.6 C23.4,162.6 25.4,161.8 27.5,158.2 L27.5,151 L14.5,151 Z" fill="#25316a" opacity=".62" filter="url(#b3)"/>
<ellipse cx="21" cy="160.9" rx="3.0" ry="3.7" fill="#10153a" filter="url(#b1)"/>
<path d="M15.8,156.8 C17.6,153.9 24.4,153.9 26.2,156.8 C24.2,155.9 17.8,155.9 15.8,156.8 Z" fill="#8fb4e0" opacity=".9" filter="url(#b3)"/>
<rect x="13" y="151" width="16" height="20" fill="url(#rim)"/></g>'''+h(-2.9,157.4,1.75,1.35,'#ffffff',.97,'b1',-14)+h(3.0,163.9,.95,1.15,'#ffffff',.85)+h(2.6,157.3,.8,.6,'#cfe0ff',.75)
MABUTA='''<path d="M12.6,158.2 C14.2,153.4 18.4,150.1 23.2,149.7 C28.8,149.6 33.6,152.9 37.4,159.4 C37.9,161.2 37.5,162.8 36.5,163.8 C36.1,162.9 35.3,162.4 34.4,162.6 C32.4,157.4 28.4,153.9 23.2,153.7 C18.8,153.6 15.6,155.2 13.6,159.2 Z" fill="url(#lash)"/>
<path d="M33.4,154.1 C34.8,153.7 36,152.9 36.8,151.9 C36.6,153.7 35.8,155 34.9,155.8 Z M35.6,157 C37,156.8 38.3,156.1 39.1,155.2 C38.7,157 37.8,158.3 36.8,159 Z M31,152 C32,151.6 32.8,150.9 33.2,150 C33.2,151.3 32.8,152.3 32.2,153 Z" fill="#54262c"/>
<path d="M34.8,162.9 C33.6,166 31.6,168.2 28.8,169.3" fill="none" stroke="#a85a58" stroke-width=".62" stroke-linecap="round"/><path d="M28.8,169.5 C25.6,170.5 19.6,170.5 16.6,169.2" fill="none" stroke="#c98a86" stroke-width=".34" stroke-linecap="round" opacity=".8"/>
<path d="M14.2,152.6 C17.2,148.7 21.4,147.1 25.6,147.4 C28.4,147.7 30.4,148.7 32,150.2" fill="none" stroke="#b4706a" stroke-width=".42" stroke-linecap="round" opacity=".85"/>'''
both=lambda f:''.join(f'<g transform="scale({s} 1)">{f(s) if callable(f) else f}</g>' for s in(1,-1))
def mayu(up=0,inn=0):return f'<path d="M12.9,{139.0-up-inn} C17,{136.4-up} 24,{134.9-up} 32.6,{138.1-up*.8} C25,{136.1-up} 17.6,{137.6-up} 13.2,{139.9-up-inn} Z" fill="#8487ab" stroke="#8487ab" stroke-width=".25" stroke-linejoin="round"/>'
HANA='<ellipse cx="-.3" cy="167" rx="2.1" ry="1.5" fill="#fffaf6" opacity=".9" filter="url(#b3)"/><path d="M-.9,169.9 C-.3,170.4 -.1,171.2 -.5,171.9" fill="none" stroke="#b07a6e" stroke-width=".55" stroke-linecap="round"/>'
def kuchi(k):
    if k=='ake':return '<clipPath id="kc"><path d="M-9.7,183.2 C-7.4,181.9 -4,181.1 0,181.1 C4,181.1 7.4,181.9 9.7,183.2 C7.8,188 4.2,190.7 0,190.8 C-4.2,190.7 -7.8,188 -9.7,183.2 Z"/></clipPath><path d="M-9.7,183.2 C-7.4,181.9 -4,181.1 0,181.1 C4,181.1 7.4,181.9 9.7,183.2 C7.8,188 4.2,190.7 0,190.8 C-4.2,190.7 -7.8,188 -9.7,183.2 Z" fill="#a93f46"/><g clip-path="url(#kc)"><path d="M-9,180 L9,180 L8,183.4 C4,183.0 -4,183.0 -8,183.4 Z" fill="#fff8f4"/><ellipse cx="0" cy="190.2" rx="7" ry="4.9" fill="#f59a98"/><ellipse cx="-.6" cy="188.2" rx="3.4" ry="1.2" fill="#fbb9b4" opacity=".8" filter="url(#b3)"/></g><path d="M-10.3,182.6 C-7.6,181.7 -4,180.9 0,180.9 C4,180.9 7.6,181.7 10.3,182.6" fill="none" stroke="#7c3438" stroke-width=".62" stroke-linecap="round"/><path d="M-9.6,183.4 C-7.7,188.2 -4.2,190.9 0,191 C4.2,190.9 7.7,188.2 9.6,183.4" fill="none" stroke="#b2605c" stroke-width=".42"/>'
    if k=='ko':return '<path d="M-5.2,184 C-3.4,182.7 3.4,182.7 5.2,184 C4.4,187.2 2.4,188.6 0,188.6 C-2.4,188.6 -4.4,187.2 -5.2,184 Z" fill="#a93f46"/><path d="M-3.4,187 C-1.6,185.8 1.6,185.8 3.4,187 C2.4,188.3 1.3,188.6 0,188.6 C-1.3,188.6 -2.4,188.3 -3.4,187 Z" fill="#f59a98"/><path d="M-5.8,183.7 C-3.4,182.5 3.4,182.5 5.8,183.7" fill="none" stroke="#7c3438" stroke-width=".6" stroke-linecap="round"/>'
    if k=='toji':return '<path d="M-7.6,183 C-4.6,185.9 4.6,185.9 7.6,183" fill="none" stroke="#8a4044" stroke-width=".66" stroke-linecap="round"/><path d="M-2,187.6 C-.8,188 .8,188 2,187.6" fill="none" stroke="#e0a79d" stroke-width=".4" stroke-linecap="round"/>'
HOO=both('<rect x="12" y="163" width="31" height="20" fill="url(#hoo)"/>')+both(lambda s:''.join(f'<path d="M{24+i*3.1},{173.4} l{-1.2},{2.6}" stroke="#ee9890" stroke-width=".28" stroke-linecap="round" opacity=".38"/>' for i in range(3)))
TOJI=both('<path d="M13.4,162.6 C17.6,167.6 29.6,168.6 36.6,161.6 C37.6,162.4 37.8,163.2 37.2,164 C31,170.6 17.8,170 13.0,163.4 Z" fill="url(#lash)"/><path d="M33,166.2 C34.6,167 36.2,167.1 37.6,166.7 C36.5,168.2 34.4,168.6 32.2,167.6 Z M27.6,168.3 C28.6,169.6 30,170.3 31.4,170.3 C29.8,171.2 27.6,170.8 26,169.3 Z" fill="#54262c"/><path d="M15,158.4 C19,155.6 28,155.4 33,158.6" fill="none" stroke="#c98a80" stroke-width=".4" stroke-linecap="round" opacity=".7"/>')
NIKO=both('<path d="M12.8,165.8 C15.6,158.2 21.4,155.2 26.4,156.2 C31.4,157.2 35.2,161 37.4,165.8 C36.2,166.4 35.6,166.2 35,165.4 C32.6,161.6 29.6,159.2 25.8,158.6 C21.4,158 17.2,160.8 14.2,166.2 Z" fill="url(#lash)"/><path d="M33.6,158.8 C35.4,158.5 36.8,157.6 37.6,156.4 C37.4,158.6 36.4,160.2 35.2,161 Z" fill="#54262c"/><path d="M16,154.8 C20,151.8 27,151.6 31.6,154.4" fill="none" stroke="#c98a80" stroke-width=".4" stroke-linecap="round" opacity=".7"/>')
ME=both(lambda s:SHIRO+f'<g clip-path="url(#me)">{hitomi(s)}</g>'+MABUTA)
KAO={'':both(mayu(0))+ME+HANA+kuchi('ake'),'ko':both(mayu(0))+ME+HANA+kuchi('ko'),'toji':both(mayu(0))+ME+HANA+kuchi('toji'),'niko':both(mayu(1.6))+NIKO+HANA+kuchi('ake'),'blink':both(mayu(-.5))+TOJI+HANA+kuchi('toji')}
if __name__=='__main__':
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page(viewport={'width':N,'height':N})
        def rd(s,tr=False):g.set_content('<style>body{margin:0;background:transparent}</style>'+s);return Image.open(io.BytesIO(g.screenshot(omit_background=tr)))
        for k,v in KAO.items():
            im=rd(svg(HOO+v,SK)).convert('RGB');im.save('mirei/kao.png' if k=='' else f'mirei/kao_{k}.png');(im.save(f'game/models/mirei_{k}.webp',quality=92) if k else 0)
        W=rd(svg(both(SHIRO)),True);I=rd(svg(both(hitomi)),True);y0,y1=int(.32*N),int(.60*N);o=Image.new('RGBA',(N,(y1-y0)*2))
        def bleed(im):      # すける所の色を まわりの色で うめる(はしが 黒く ならない)
            a=np.asarray(im).astype(float);c=a[...,:3].copy();m=a[...,3]>250
            from scipy.ndimage import distance_transform_edt as E
            ix=E(~m,return_distances=False,return_indices=True);c=c[ix[0],ix[1]];return Image.fromarray(np.dstack([c,a[...,3]]).clip(0,255).astype('u1'),'RGBA')
        o.paste(bleed(W).crop((0,y0,N,y1)),(0,0));o.paste(bleed(I).crop((0,y0,N,y1)),(0,y1-y0));o.save('game/models/mirei_me.webp',quality=94,exact=True);b.close()
