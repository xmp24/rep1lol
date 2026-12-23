import sys;sys.path.insert(0,'/home/claude/ag/tools');from anti import *
Q='''CDMX 19.4326 -99.1332|Cancun 21.1619 -86.8515|Tijuana 32.5149 -117.0382|Monterrey 25.6866 -100.3161|Guadalajara 20.6597 -103.3496
Bogota 4.711 -74.0721|Cali 3.4516 -76.532|Bucaramanga 7.1193 -73.1227|Medellin 6.2442 -75.5812|Barranquilla 10.9685 -74.7813|Pasto 1.2136 -77.2811|Neiva 2.9273 -75.2819
Brasilia -15.7939 -47.8828|Rio -22.9068 -43.1729|SaoPaulo -23.5505 -46.6333|Manaus -3.119 -60.0217|Sinop -11.8604 -55.5091|PalmasPR -26.4839 -51.9906|NovoProgresso -7.0367 -55.4172|SaoGabriel -0.1303 -67.0892|Barcelos -0.975 -62.924
Caracas 10.4806 -66.9036|SanFernando 7.8939 -67.4728|Anzoategui 8.45 -64.8|Maracaibo 10.6427 -71.6125|SaltoAngel 5.9701 -62.5362|CiudadBolivar 8.1222 -63.5497|PuertoAyacucho 5.6639 -67.6236|ElTigre 8.8861 -64.2450|SantaElena 4.6023 -61.1103
Quito -0.1807 -78.4678|Guayaquil -2.1894 -79.8891|Cuenca -2.9006 -79.0045|Yasuni -1.36 -76.17|Galapagos -0.7432 -90.3135|Loja -3.9931 -79.2042|Mendez -2.7167 -78.3167
LaPaz -16.4897 -68.1193|LagunaColorada -22.2 -67.78|SanMatias -16.3667 -58.4|Uyuni -20.4603 -66.825|SantaCruz -17.7833 -63.1821|Sucre -19.0196 -65.2619|RobordeSJ -18.33 -59.76
GuateCity 14.6349 -90.5069|Tikal 17.222 -89.6237|SantoDomingo 18.4861 -69.9312|PuntaCana 18.5601 -68.3725|Santiago_RD 19.4517 -70.697
Habana 23.1136 -82.3666|SantiagoCuba 20.0169 -75.8302|Varadero 23.1394 -81.2861|Tegucigalpa 14.0723 -87.1921|SanPedroSula 15.5042 -88.025|Roatan 16.3269 -86.5363
Asuncion -25.2637 -57.5759|PozoColorado -23.4925 -58.7970|CiudadEste -25.5097 -54.6111|Filadelfia -22.3500 -60.0333|Encarnacion -27.3306 -55.8667
Montevideo -34.9011 -56.1645|Cebollati -33.2667 -53.7833|PuntaEste -34.9667 -54.95|BellaUnion -30.2597 -57.5992|Salto -31.3833 -57.9667
SanSalvador 13.6929 -89.2182|SantaAna 13.9942 -89.5597|Managua 12.115 -86.2362|CornIsland 12.17 -83.05|Bluefields 12.0137 -83.7647|Ometepe 11.5 -85.6
SanJose 9.9281 -84.0907|IslaCoco 5.5282 -87.0574|Limon 9.9907 -83.0360|PanamaCity 8.9824 -79.5199|Darien 7.76 -77.7|David 8.4273 -82.4309|BocasToro 9.3403 -82.2420
Honolulu 21.3069 -157.8583|PuntaArenas -53.1638 -70.9171|Cusco -13.532 -71.9675|Pascua -27.15 -109.4333|Malaga 36.7213 -4.4214|Madrid 40.4168 -3.7038|Taipei 25.033 121.5654|Seul 37.5665 126.978|Tokio 35.68 139.69|Sevilla 37.3891 -5.9845|Lima -12.0464 -77.0428|Sydney -33.87 151.21|Cordoba -31.42 -64.18|PuertoRico 18.4655 -66.1057|Lisboa 38.72 -9.14|Bermuda 32.3 -64.78|Iquitos -3.7437 -73.2516|Arequipa -16.409 -71.5375|Trujillo -8.1116 -79.0287|Tanger 35.76 -5.83|LaQuiaca -22.1 -65.6|Salamanca 40.97 -5.66|Oruro -17.97 -67.11|Pucallpa -8.3791 -74.5539|Ayacucho -13.16 -74.22|Calafate -50.34 -72.26'''
for c in Q.replace('\n','|').split('|'):
    n,a,b=c.split();la,lo=anti(float(a),float(b));e=en(la,lo)
    print(n,'->',round(la,2),round(lo,2),'TIERRA '+e if e else 'mar',[] if e else cerca(la,lo))
