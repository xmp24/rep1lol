from cara import *
L=['US','TV','RU','GB','JP','FI','CA','IN','NP','ES','CH','BR']; bolas(L)
caja(0,2,-.02,60,40,.04,mat('#c98b4a',.5),None,0); cielo('#5fb4ee','#ffe9c8',.9); sol(.8,-.6,3.4,(1,.92,.78),.05)
ee=list(EX)
for i,c in enumerate(L):
    o=BO[c]; o.location=((i%6)*2.3-5.75,0,1+2.4*(i//6)); K=Cara(o,c); K.pon(EX[ee[i]],((i%3-1)*.6,0),0)
prep(int(sys.argv[1]),int(sys.argv[2]),10); CAM.location=(0,-15,2.3); CAM.rotation_euler=(math.pi/2,0,0); cd.lens=36; S.render.filepath=os.path.abspath('pc.jpg'); bpy.ops.render.render(write_still=True)
