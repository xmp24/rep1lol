from motor import *
def rc(c,x,y,w,h,k):c.drawRect(skia.Rect.MakeXYWH(x,y,w,h),pt(k))
def est(c,x,y,r,k,rot=0):
    p=skia.Path();p.addPoly([skia.Point(x+math.sin(math.radians(rot)+i*math.pi/5)*(r if i%2==0 else r*.4),y-math.cos(math.radians(rot)+i*math.pi/5)*(r if i%2==0 else r*.4)) for i in range(10)],True);c.drawPath(p,pt(k))
def tri(*k):return lambda c,w,h:[rc(c,0,h*i/len(k),w,h/len(k)+1,x) for i,x in enumerate(k)]
def f_uar(c,w,h):tri('#ce1126','#ffffff','#000000')(c,w,h);est(c,w*.36,h*.5,h*.13,'#007a3d');est(c,w*.64,h*.5,h*.13,'#007a3d')
def f_yu(c,w,h):tri('#0c4076','#ffffff','#de0000')(c,w,h);est(c,w*.5,h*.5,h*.37,'#ffd23f');est(c,w*.5,h*.5,h*.30,'#de0000')
def f_dd(c,w,h):
    tri('#000000','#dd0000','#ffce00')(c,w,h);x,y,r=w/2,h/2,h*.2;c.drawCircle(x,y,r*1.02,pt('#c40000'));
    for a_ in range(-150,151,15):
        q=math.radians(a_);c.save();c.translate(x+math.sin(q)*r*.86,y+math.cos(q)*r*.86*-1);c.rotate(a_);c.drawOval(skia.Rect.MakeXYWH(-r*.07,-r*.14,r*.14,r*.28),pt('#ffce00'));c.restore()
    c.drawLine(x,y-r*.5,x,y+r*.5,pt('#ffce00',w=r*.12));c.drawRect(skia.Rect.MakeXYWH(x-r*.26,y-r*.62,r*.5,r*.22),pt('#ffce00'));p=skia.Path();p.moveTo(x-r*.42,y+r*.45);p.lineTo(x,y-r*.3);p.lineTo(x+r*.42,y+r*.45);c.drawPath(p,pt('#ffce00',w=r*.09))
def f_su(c,w,h):c.clear(col('#cc0000'));imagen(c,icono('hammer-sickle','#ffd700'),w*.2,h*.33,h*.42);est(c,w*.2,h*.075,h*.055,'#ffd700')
def f_ca(c,w,h):
    tri('#4b9cd3','#ffffff','#4b9cd3')(c,w,h);p=skia.Path();x,y,r=w/2,h/2,h*.15;p.moveTo(x,y-r);p.lineTo(x+r,y+r*.75);p.lineTo(x-r,y+r*.75);p.close();c.drawPath(p,pt('#dff0ff'));c.save();c.clipPath(p,skia.ClipOp.kIntersect,True)
    for i in range(5):
        q=skia.Path();u=x-r*.8+i*r*.4;q.moveTo(u,y+r*.0);q.lineTo(u+r*.3,y+r*.55);q.lineTo(u-r*.3,y+r*.55);q.close();c.drawPath(q,pt('#2f8f4e'))
    rc(c,x-r,y+r*.45,2*r,r*.4,'#2d6fb0');c.restore();c.drawPath(p,pt('#c9a227',w=h*.012))
def f_ah(c,w,h):
    rc(c,0,0,w,h/3+1,'#c8102e');rc(c,0,h/3,w,h/3+1,'#ffffff');rc(c,0,2*h/3,w/2,h/3+1,'#c8102e');rc(c,w/2,2*h/3,w/2+1,h/3+1,'#2f7d3b')
    for s,x in((0,w*.27),(1,w*.73)):
        q=h*.16;p=skia.Path();p.moveTo(x-q,h*.36);p.lineTo(x+q,h*.36);p.lineTo(x+q,h*.52);p.quadTo(x+q,h*.66,x,h*.70);p.quadTo(x-q,h*.66,x-q,h*.52);p.close();c.save();c.clipPath(p,skia.ClipOp.kIntersect,True);rc(c,x-q,h*.36,2*q,h*.4,'#c8102e')
        if s==0:rc(c,x-q,h*.46,2*q,h*.1,'#ffffff')
        else:[rc(c,x-q,h*(.40+.08*i),q,h*.04,'#ffffff') for i in range(4)];rc(c,x+q*.42,h*.42,q*.16,h*.2,'#ffffff');rc(c,x+q*.2,h*.47,q*.6,h*.025,'#ffffff')
        c.restore();c.drawPath(p,pt('#c9a227',w=h*.012));imagen(c,icono('imperial-crown' if s==0 else 'crown','#c9a227'),x,h*.26,h*.17)
def nord(f,cr,fi):
    def d(c,w,h):
        c.clear(col(f));q=h*.25 if fi else h*.2
        rc(c,w*.3125,0,q*.8,h,cr);rc(c,0,h*.4,w,h*.2,cr)
        if fi:rc(c,w*.3125+q*.2,0,q*.4,h,fi);rc(c,0,h*.45,w,h*.1,fi)
        # marca de unión en el cantón: arriba/abajo rojo noruego, lados azul sueco
        X,Y_=w*.3125,h*.4;c.save();c.clipRect(skia.Rect.MakeWH(X,Y_));c.clear(col('#ba0c2f'))
        for s in(0,1):p=skia.Path();p.moveTo(X*s,0);p.lineTo(X/2,Y_/2);p.lineTo(X*s,Y_);p.close();c.drawPath(p,pt('#006aa7'))
        e=Y_*.2;rc(c,0,Y_/2-e*.5,X,e,'#fecc00');rc(c,X/2-e*.8,0,e*1.6,Y_/2-e*.5,'#ffffff');rc(c,X/2-e*.8,Y_/2+e*.5,e*1.6,Y_/2,'#ffffff');rc(c,X/2-e*.4,0,e*.8,Y_/2-e*.5,'#00205b');rc(c,X/2-e*.4,Y_/2+e*.5,e*.8,Y_/2,'#00205b');c.restore()
    return d
HI=dict(CS='cz',UR=f_uar,YU=f_yu,DD=f_dd,SU=f_su,CA=f_ca,AH=f_ah,GC=tri('#ffce00','#0039a6','#ce1126'),FY=tri('#0c4076','#ffffff','#de0000'),SEU=nord('#006aa7','#fecc00',None),NOU=nord('#ba0c2f','#ffffff','#00205b'),DW='de',SG='sg')
