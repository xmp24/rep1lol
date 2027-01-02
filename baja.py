import subprocess as S,json
I="""a1_es ee9c5a55d6c54230b4d70584409e4564
a2_en 8390eb76646b4cb6ab0d26ecd57efbd2
a2_de a7a61b51f18a463aa5d29c88c18755f7
a2_fr 69abcf04d10b4e04bfd9b85822d67c07
a2_it 1ddcf4449fd34bd4bcae253605e93ba5
a2_pl 10a72bf76f1a4260a010384a74e1f710
a3_en 867821576bf547c2973fd929be3e1f1b
a3_hi 4ae88ddc256c4e38b05aff9b2ca86e45
a3_id 1a9d281777d842f3bf1450298cb48328
a3_es 0446db64fb1c44e6bc3192f049107abe
a3_pt 26c04d39da244ff5b4f8cd8778feb20b
a3_de ad5b4df20b4b42b8a8a0ba75787855b0
a3_fr 5b5d1fd6668b42bc95901ae7172c5227
a3_it bb3dce358546412d8d1a852038289416
a3_pl 20edf01298d2411db22cde1a6f9dd77b
a3_nl eb7eb799762745f7a70383267be6947c
a3_tr 501445fd25b647d0a3e940d087027894
a3_ja 1ff0ffe89b7d4aa1b470e0a14410f1fc
a3_ko ad8b23b4de1b4136a22e8deaf376ef7e
a3_ar 707b6ff2f07e4f77989712ab3c0c6eed
a3_ru 8a0305c26ec44ea388ac3bdb3f30a811
a3_th b1fe90dffdde427cba5d30a16f44a092
a3_vi cfb2896b0b5449b1a48ec8a316b21ee3
a3_tl 612a29e15d1f406fbaf2c2e676dfd2ea
a3_bn ac096c632da84891a9855056d010f2c9
a3_ur 010c2200ce394c9aad7297ba8abdb140
mxar_es 89f5279701524635804205680c3315ee
cove_es a55d2ef6715e4aecbf4843323d47051c
clpe_es 93d44693440a45428f3312029d284166
arbr_es d4c068b705184a589c4a9c36f78881f0
boec_es 3e59a2003ea841049f29903d210617c7
gtsv_es 6a3f8ca86c7d4583b5306b7211e13b1b
inus_en 587b0b937ded40009d526db6b0584718
inus_hi a825606a97214b11837389992259c650
idin_en 9e60a800403c4340bdbdbe9979221b71
idin_hi c95be40d2788436aad6ea8a1b21230f0
idin_id 504d58b08364455ea11a750a152c1d36
defr_en d08488278b414cdd8a788ef4e53616d2
defr_de 5a14308faf1f4c74ad31b6c44ef5987b
defr_fr e6570b357844455c8d387ae3daab50a1
plit_en 248c97990c6141ea88fb4bcfd18564d2
plit_it 60d95f133a5841b68d41b327390800a2
plit_pl 0f4c9456825e43fba554df2852c85824
itde_en 1d365353945943a5b71e9b15eb92e739
itde_de 2418f418cfc74f05a64f30f2db474d46
itde_it 068a3d9bcce74c8a859c9e905665e7af""".split('\n')
P=[]
for l in I:
    k,t=l.split();P.append((k,S.Popen(['curl','-sf','-o',f'voz/r/{k}.mp3',f'https://platform.r2.fish.audio/tasks/2027-01-02/{t}.mp3'])))
for k,p in P:
    if p.wait():print('FALLO',k)
import soundfile as sf,numpy as np
for k,_ in P:
    S.run(['ffmpeg','-v','error','-y','-i',f'voz/r/{k}.mp3','-ac','1','-ar','48000',f'voz/r/{k}.wav']);y,_=sf.read(f'voz/r/{k}.wav');h=480
    e=np.sqrt((y[:len(y)//h*h].reshape(-1,h)**2).mean(1));a=np.where(e>.012)[0];i,j=max(0,a[0]-2),min(len(e),a[-1]+6);y=y[i*h:j*h];sf.write(f'voz/r/{k}.wav',y,48000);print(k,round(len(y)/48000,2),end=' | ')
