from boxsim import Drv
# Datos de fabricante / loudspeakerdatabase. DVC: valores ya convertidos a la conexion usada.
D={}
D['GTi84']   =Drv('Crunch GTi84 (4 ohm)',            Re=3.8, Bl=11.2,Mms=0.084, Fs=42.0,Qms=7.84,Sd_cm2=214,  Le_mH=1.28,Xlin=7.5,Xlim=15,Prms=200,price=71.78,depth=77)
D['MWS844p'] =Drv('Musway MWS844 (4+4 en paralelo=2)',Re=1.8, Bl=8.2, Mms=0.0975,Fs=40.7,Qms=5.47,Sd_cm2=214,  Le_mH=0.82,Xlin=10, Xlim=15,Prms=250,price=102.99,depth=78)
D['MWS822s'] =Drv('Musway MWS822 (2+2 en serie=4)',   Re=3.6, Bl=11.6,Mms=0.0945,Fs=39.7,Qms=6.41,Sd_cm2=214,  Le_mH=2.3, Xlin=10, Xlim=15,Prms=250,price=116.10,depth=78)
D['S2W8D4p'] =Drv('Alpine S2-W8D4 (4+4 en paralelo=2)',Re=1.8,Bl=7.6, Mms=0.0789,Fs=47.9,Qms=5.90,Sd_cm2=194,  Le_mH=1.11,Xlin=13, Xlim=20,Prms=300,price=119.0,depth=94)
D['S2W8D2s'] =Drv('Alpine S2-W8D2 (2+2 en serie=4)',  Re=3.6, Bl=11.8,Mms=0.0868,Fs=46.5,Qms=5.60,Sd_cm2=194,  Le_mH=2.62,Xlin=13, Xlim=20,Prms=300,price=119.0,depth=94)
D['JBL810']  =Drv('JBL Stage 810/82 (4 ohm)',         Re=3.7, Bl=12.0,Mms=0.056, Fs=41.6,Qms=5.46,Sd_cm2=207.65,Le_mH=1.48,Xlin=6, Xlim=12,Prms=200,price=74.0,depth=94.6)
D['MRW84']   =Drv('Hifonics MRW84 (4 ohm)',           Re=2.8, Bl=10.0,Mms=0.0732,Fs=42.6,Qms=4.53,Sd_cm2=222,  Le_mH=1.34,Xlin=6.5,Xlim=13,Prms=300,price=62.10,depth=105)
D['APS8Dp']  =Drv('Audison APS 8 D (4+4 en paralelo=2)',Re=2.1,Bl=8.8,Mms=0.085, Fs=30.0,Qms=5.10,Sd_cm2=245,  Le_mH=1.0, Xlin=8.8,Xlim=14,Prms=250,price=179.0,depth=79)
D['CARBON08']=Drv('Audio System Carbon 08 (2+2 serie=4)',Re=4.2,Bl=9.7,Mms=0.0608,Fs=43.1,Qms=3.14,Sd_cm2=211, Le_mH=1.43,Xlin=6, Xlim=12,Prms=200,price=74.0,depth=89)
D['ZST8D2s'] =Drv('Hifonics ZST8D2 (2+2 en serie=4)',  Re=4.0, Bl=13.2,Mms=0.110, Fs=37.4,Qms=7.04,Sd_cm2=214,  Le_mH=4.36,Xlin=10, Xlim=15,Prms=250,price=116.10,depth=78)
