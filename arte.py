# letras, caras y cajas con el estilo del vídeo de los estados de México
from arte_base import *
_tz,_an=traza,ancho
def ancho(s,tam,f='lucky',tr=0): return _an(s,tam,f,tr)
def traza(cx,s,x,y,tam,f='lucky',tr=0): return _tz(cx,s,x,y+(tam*.045 if f=='lucky' else 0),tam,f,tr)
COL=dict(oro=AMA,blanco=(1,1,1),rojo=(1,.29,.23),hielo=(.56,.88,1),verde=(.49,1,.60),gris=(1,1,1))
@functools.lru_cache(700)
def rot(s,tam,col='oro',f='lucky',tr=0):
    t=tam*Z; w_=.25 if f=='rubik' else .20; m=int(t*.30)+4; w=int(_an(s,t,f,tr*Z)+2*m); h=int(t*1.15+2*m); S=ca.ImageSurface(ca.FORMAT_ARGB32,w,h); cx=ca.Context(S); cx.set_line_join(ca.LINE_JOIN_ROUND); x,y=m,m+t*.90
    _tz(cx,s,x,y+t*.055,t,f,tr*Z); cx.set_source_rgba(*O,1); cx.set_line_width(t*w_); cx.stroke_preserve(); cx.fill(); _tz(cx,s,x,y,t,f,tr*Z); cx.set_source_rgb(*O); cx.set_line_width(t*w_); cx.stroke(); _tz(cx,s,x,y,t,f,tr*Z); cx.set_source_rgb(*COL[col]); cx.fill(); S.flush(); return np.frombuffer(S.get_data(),np.uint8).reshape(h,S.get_stride()//4,4).copy()
# ---- cara (la misma de las bolas del canal)
EX=dict(meh='neutral',feliz='feliz',enfado='enfado',sorpresa='grito',triste='triste',sueno='pasota',listo='chulo',miedo='miedo',alucina='risa',duda='duda',dientes='nervioso')
PARP=dict(neutral=(.1,0),feliz=(0,0),duda=(.32,-6),chulo=(.46,4),miedo=(0,0),nervioso=(.14,-14),grito=(0,0),decidido=(.28,16),enfado=(.42,27),triste=(.36,-22),pasota=(.52,0),risa=(0,0))
CEJA=dict(neutral=(0,0),feliz=(-8,-.05),duda=(-12,-.03),chulo=(6,.08),miedo=(-24,-.1),nervioso=(-18,-.04),grito=(-16,-.06),decidido=(22,.05),enfado=(30,.1),triste=(-26,-.02),pasota=(0,.06),risa=(-10,-.06))
_az=lambda n:(math.sin(n*127.1+311.7)*43758.5453)%1
def _el(cx,x,y,a,b): cx.save(); cx.translate(x,y); cx.scale(a,b); cx.new_sub_path(); cx.arc(0,0,1,0,2*math.pi); cx.restore()
def rostro(cx,x,y,R,c,mir=(0,0),hab=False,bo=0.,parp=0.,t=0.,sem=0,al=1.):
    if R<4*Z: return
    cx.save(); cx.translate(x,y); cx.rotate(rad(math.sin(t*1.7+sem)*3)); cx.scale(R,R*(1+.05*math.sin(t*14) if hab else 1)); 
    if al<1: cx.push_group()
    cx.set_line_cap(ca.LINE_CAP_ROUND); cx.set_line_join(ca.LINE_JOIN_ROUND); big=c in('miedo','grito'); oj=1.15; ex,ey=.30,-.06; rx=(.28 if big else .25)*oj; ry=(.35 if big else .28 if c=='feliz' else .31)*oj; c0,ang=PARP[c]; cu=min(1,c0+parp*(1-c0)); pr=dict(miedo=.055,grito=.07,enfado=.075,feliz=.12).get(c,.105); te=.025 if big else 0; q=math.floor(t*24)+sem; px=cl(mir[0],-1,1)*.10+(_az(q)-.5)*2*te; py=cl(mir[1],-1,1)*.07+(_az(q+50)-.5)*2*te+(.06 if c=='triste' else .04 if c=='chulo' else 0)
    if c=='pasota': py=-ry*(1-2*.52)+pr*.95
    ink=lambda:cx.set_source_rgb(*O)
    cA,cH=CEJA[c]; by=ey-ry-.08+cH-(.04 if big else 0)
    for s in(-1,1):
        X=s*ex; ly=ey-ry+cu*ry*2; ro=rad(-s*ang)
        if c=='risa': cx.move_to(X-rx*.8,ey+ry*.15); cx.curve_to(X-rx*.3,ey-ry*.55,X+rx*.3,ey-ry*.55,X+rx*.8,ey+ry*.15); ink(); cx.set_line_width(.08); cx.stroke()
        else:
            if cu<.97:
                cx.save(); cx.save(); cx.translate(X,ly); cx.rotate(ro); cx.rectangle(-1,0,2,2); cx.restore(); cx.clip(); _el(cx,X,ey,rx,ry); cx.set_source_rgb(1,1,1); cx.fill_preserve(); ink(); cx.set_line_width(.055); cx.stroke(); cx.save(); _el(cx,X,ey,rx,ry); cx.clip()
                if c=='enfado': cx.arc(X+px,ey+py,pr*2.0,0,7); cx.set_source_rgb(.88,.15,.11); cx.fill_preserve(); ink(); cx.set_line_width(.02); cx.stroke()
                cx.arc(X+px,ey+py,pr,0,7); ink(); cx.fill(); cx.arc(X+px-pr*.35,ey+py-pr*.35,max(pr*.3,.018),0,7); cx.set_source_rgb(1,1,1); cx.fill(); cx.restore(); cx.restore()
            if cu>.04 or ang: cx.save(); _el(cx,X,ey,rx,ry); cx.clip(); cx.translate(X,ly); cx.rotate(ro); cx.move_to(-1,0); cx.line_to(1,0); ink(); cx.set_line_width(.08); cx.stroke(); cx.restore()
            if cu>=.97: cx.move_to(X-rx,ey+ry*.2); cx.line_to(X+rx,ey+ry*.2); ink(); cx.set_line_width(.065); cx.stroke()
        if c not in('pasota','chulo'): cx.save(); cx.translate(X,by); cx.rotate(rad(-s*cA)); cx.move_to(-.17,0); cx.line_to(.17,0); ink(); cx.set_line_width(.07); cx.stroke(); cx.restore()
    my=.44; mo=bo if hab else 0
    def relleno(b): cx.set_source_rgb(.353,.063,.063); cx.fill_preserve(); cx.save(); cx.clip_preserve(); cx.new_path(); b(); cx.restore()
    if c=='enfado':
        w,h=.5,.2+mo*.16; f=lambda:(cx.new_path(),cx.move_to(-w/2,my-h/2),cx.line_to(w/2,my-h/2),cx.curve_to(w/2,my+h*.4,w*.2,my+h/2,0,my+h/2),cx.curve_to(-w*.2,my+h/2,-w/2,my+h*.4,-w/2,my-h/2),cx.close_path()); f(); cx.set_source_rgb(.353,.063,.063); cx.fill(); cx.save(); f(); cx.clip(); cx.rectangle(-w/2,my-h/2,w,h*.32); cx.set_source_rgb(1,1,1); cx.fill(); _el(cx,0,my+h*.45,w*.28,h*.3); cx.set_source_rgb(.88,.376,.353); cx.fill(); cx.restore(); f(); ink(); cx.set_line_width(.045); cx.stroke()
    elif c=='triste' and mo<.05 or (c=='nervioso' and mo<.05): w,h,k=.36,.13,.07 if c=='triste' else 0; cx.move_to(-w/2,my+k); cx.curve_to(-w/2,my-h/2,w/2,my-h/2,w/2,my+k); cx.curve_to(w*.2,my+h*.2,-w*.2,my+h*.2,-w/2,my+k); cx.close_path(); cx.set_source_rgb(1,1,1); cx.fill_preserve(); ink(); cx.set_line_width(.042); cx.stroke(); [(cx.move_to(i*w,my-h*.34),cx.line_to(i*w,my+h*.15+k*.4)) for i in(-.25,0,.25)]; cx.set_line_width(.022); cx.stroke()
    elif c=='risa' or (mo>.05) or c=='grito':
        an=.36 if c=='grito' else .42 if c in('risa','feliz') else .30; w=an*(1+.12*mo); h=(.10+mo*.24) if c in('risa','feliz','grito') else .05+mo*.22
        if c in('risa','feliz'): f=lambda:(cx.new_path(),cx.move_to(-w/2,my-h*.3),cx.curve_to(-w*.2,my-h*.42,w*.2,my-h*.42,w/2,my-h*.3),cx.curve_to(w*.48,my+h*.7,w*.2,my+h*.9,0,my+h*.9),cx.curve_to(-w*.2,my+h*.9,-w*.48,my+h*.7,-w/2,my-h*.3),cx.close_path())
        else: f=lambda:(cx.new_path(),_el(cx,0,my,w/2+.02,h/2+.01))
        f(); cx.set_source_rgb(.353,.063,.063); cx.fill(); cx.save(); f(); cx.clip(); _el(cx,0,my+h*.5,w*.28,h*.26); cx.set_source_rgb(.88,.376,.353); cx.fill(); cx.restore(); f(); ink(); cx.set_line_width(.045); cx.stroke()
    elif c=='miedo': _el(cx,0,my,.06,.08+abs(math.sin(t*30))*.015); cx.set_source_rgb(.353,.063,.063); cx.fill_preserve(); ink(); cx.set_line_width(.04); cx.stroke()
    else:
        cx.new_path()
        if c=='feliz': cx.move_to(-.17,my-.04); cx.curve_to(-.08,my+.10,.08,my+.10,.17,my-.04)
        elif c in('duda','chulo'): cx.move_to(-.1,my); cx.curve_to(0,my+.03,.08,my,.15,my-.07)
        elif c=='pasota': cx.move_to(-.02,my+.01); cx.line_to(.17,my-.02)
        else: cx.move_to(-.12,my); cx.line_to(.12,my)
        ink(); cx.set_line_width(.055); cx.stroke()
    if c in('miedo','nervioso'):
        for k in range(2): u=((t+sem*.31+k*.53)%(1.1+k*.37))/(1.1+k*.37); l=-1 if k else 1; gx,gy=l*(.72+k*.05),-.55+k*.12+u*.45; s=(.12+.04*math.sin(u*math.pi))*min(1,u*5); cx.move_to(gx,gy-s*1.25); cx.curve_to(gx-s*.9,gy,gx-s*.6,gy+s*.75,gx,gy+s*.75); cx.curve_to(gx+s*.6,gy+s*.75,gx+s*.9,gy,gx,gy-s*1.25); cx.set_source_rgba(.56,.83,1,1 if u<.85 else (1-u)/.15); cx.fill_preserve(); cx.set_source_rgba(*O,1 if u<.85 else (1-u)/.15); cx.set_line_width(.028); cx.stroke()
    if al<1: cx.pop_group_to_source(); cx.paint_with_alpha(al)
    cx.restore()
