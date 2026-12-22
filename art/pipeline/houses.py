# floor plans in pixels. Row A sits north, row B south; each room's north wall face is 34 px tall.
WF,CAP=34,5
F='/k3/furniture-kit/Models/GLTF%20format/';N='/k3/nature-kit/Models/GLTF%20format/';K='/k3/car-kit/Models/GLB%20format/'
SC=dict(bedDouble=.7,bedSingle=[.42,.62,.62],bathtub=.82,toilet=.6,bathroomSink=.85,shower=.4,televisionVintage=1.25,televisionModern=.9,books=1.4,bear=.7,radio=.8,pottedPlant=1.25,lampRoundTable=1.1,lampSquareTable=1.1,plantSmall1=1.1,plantSmall2=1.1,laptop=.5,computerScreen=1,tableRound=.9,rugDoormat=1,speaker=1,bookcaseOpen=1.05,kitchenCoffeeMachine=.8,loungeChairRelax=.85)
TH=dict(
 bung={'wood':'#c07a42','woodDark':'#7c4526','carpet':'#1f9c94','carpetWhite':'#fff2dc','metal':'#c4d0dc','metalDark':'#4a4a62','metalLight':'#f4f4ee','metalMedium':'#8a92a8','glass':'#9fd8f4','plant':'#3f9a3c','carpetBlue':'#e8783a','carpetDarker':'#157070','lamp':'#ffeaa0','_defaultMat':'#fff6e4','fur':'#b07840'},
 ranch={'wood':'#8e5430','woodDark':'#5e3420','carpet':'#c24a2c','carpetWhite':'#f6e6c4','metal':'#b8b0a8','metalDark':'#4a3c44','metalLight':'#efe6d4','metalMedium':'#8a7c78','glass':'#8fc8d8','plant':'#6a9a4c','carpetBlue':'#2aa0a0','carpetDarker':'#8a2c22','lamp':'#ffdf90','_defaultMat':'#f8e8c8','fur':'#9a6a3c'},
 beach={'wood':'#eedcb8','woodDark':'#c8a878','carpet':'#4aa4e0','carpetWhite':'#ffffff','metal':'#dce8f0','metalDark':'#5a7088','metalLight':'#ffffff','metalMedium':'#9ab4c8','glass':'#a8ecf4','plant':'#46b070','carpetBlue':'#ff8a70','carpetDarker':'#2c70b0','lamp':'#fff0b8','_defaultMat':'#ffffff','fur':'#c08a50'},
 hills={'wood':'#7a4228','woodDark':'#4e2a20','carpet':'#e89a24','carpetWhite':'#fff0dc','metal':'#c8c0c8','metalDark':'#3c344c','metalLight':'#f0ece8','metalMedium':'#8a8098','glass':'#90d4dc','plant':'#4a9a4a','carpetBlue':'#d8502c','carpetDarker':'#a85a18','lamp':'#ffe49a','_defaultMat':'#fff4e0','fur':'#a06a3a'})
PALM={'leafsGreen':'#3fa53a','woodBark':'#b08250'}
G={ # shared garden pieces: (job)
 'palm':dict(url=N+'tree_palmDetailedTall.glb',scale=.92,map=PALM),'palmS':dict(url=N+'tree_palmDetailedShort.glb',scale=1.0,map=PALM),'palmB':dict(url=N+'tree_palmBend.glb',scale=1.0,map=PALM),
 'tree':dict(prop='tree'),'lemon':dict(prop='tree',seed=8,c='#4a9a34',c2='#66b83c',fruit='#ffe030'),'olive':dict(prop='tree',seed=5,c='#7a9a64',c2='#98b47c'),
 'joshua':dict(prop='joshua'),'joshua2':dict(prop='joshua',seed=21,n=3),'saguaro':dict(prop='saguaro'),'agave':dict(prop='agave'),
 'bushA':dict(prop='bush',fl='#ff5a9a',fl2='#ffd0e0'),'bushB':dict(prop='bush',seed=11,fl='#ffd62e',fl2='#fff2a0'),'bushC':dict(prop='bush',seed=17,fl='#a878e8',fl2='#d8c0ff'),'bushD':dict(prop='bush',seed=23,fl='#f04030',fl2='#ff8a70'),'bush':dict(prop='bush',seed=31),
 'hedge':dict(prop='hedge',n=5),'rock':dict(url=N+'stone_largeA.glb',scale=.5,map={'stone':'#a8a0b0'}),'rockR':dict(url=N+'stone_largeC.glb',scale=.55,map={'stone':'#c08058'}),'rockS':dict(url=N+'stone_smallA.glb',scale=.8,map={'stone':'#c08a64'}),
 'mailbox':dict(prop='mailbox'),'bbq':dict(prop='bbq'),'umbrella':dict(prop='umbrella'),'umbrellaB':dict(prop='umbrella',c='#3a9ad8'),'lounger':dict(prop='lounger',rot=0),'loungerO':dict(prop='lounger',c='#ff8a4a'),'doghouse':dict(prop='doghouse'),'hottub':dict(prop='hottub'),'surfrack':dict(prop='surfrack'),'swamp':dict(prop='swamp'),'fan':dict(prop='fan'),'globe':dict(prop='globe'),'piano':dict(prop='piano'),'stereo':dict(prop='stereo'),
 'hamper':dict(prop='hamper'),'toybox':dict(prop='toybox',px=36),'trash':dict(prop='trash'),'trashout':dict(prop='trashout'),'valve':dict(prop='valve'),'breaker':dict(prop='breaker'),'treats':dict(prop='treats'),'bedDog':dict(prop='petbed'),'bedGoat':dict(prop='petbed',c='#c08a42',c2='#f0d070'),'bedCat':dict(prop='petbed',c='#ff8a70',c2='#fff0e0'),'bedCoon':dict(prop='petbed',c='#4a7a5a',c2='#c8e0b0'),'phonetable':dict(prop='phonetable'),
 'car_lauren':dict(url=K+'sedan.glb',scale=.62,rot=180),'floatP':dict(prop='float'),'floatD':dict(prop='float',c='#ffd23a',duck=1),'boat':dict(url=K+'truck.glb',scale=.6,rot=0)}
for n,m in [('sedan','sedan'),('van','van'),('suv','suv'),('taxi','taxi'),('truck','truck'),('sports','sedan-sports'),('hatch','hatchback-sports'),('lux','suv-luxury')]:G['car_'+n]=dict(url=K+m+'.glb',scale=.6,rot=90)
# room: id,name,(x,w),floor,wall,tags ; furniture: (name,align,dx,dy[,rot]) align n=against north wall, c=centre, w/e=against side
H={}
H['bungalow']=dict(name='THE BUNGALOW',addr='1996 ELM ST',theme='bung',W=384,H=664,house=(18,342),yA=150,hA=94,hB=94,ext=('#a6dcb4','stucco','#7cc09c'),roof='#d8662e',cap='#fff0d2',capd='#caa87c',
 A=[('living','LIVING ROOM',24,166,('planks','#d8924e','#c67c3c','#7a4020'),('#f2cf86','stripe','#f8dfa4'),['light','cozy']),('bedroom','BEDROOM',196,140,('carpet','#8fc0dc','#74a6c8'),('#7fb8d8','dots','#a8d4ea'),['quiet','space'])],
 B=[('kitchen','KITCHEN',24,126,('tiles','#fff0d8','#e8785a','#c8a888',12,9,True),('#ffd878','plain',None),['kitchen','cozy']),('hall','ENTRY',156,60,('tiles','#d8683a','#c4552c','#8a3a22',12,9,False),('#f6e2b4','plain',None),['character']),('bath','BATH & LAUNDRY',222,114,('tiles','#f4fbf8','#5ac0b4','#a8d0cc',8,6,True),('#a8e0d4','plain',None),['modern','storage'])],
 dA=[('living','yard',94,30)],AB=[('living','kitchen',62,28),('living','hall',160,28)],hAx=[('living','bedroom',190,228,30)],hBx=[('kitchen','hall',150,356,30),('hall','bath',216,356,30)],front=('hall',172,28),
 ground='lawn',win=[('living',40),('living',140),('bedroom',222),('bedroom',286)],
 furn=[('living',[('loungeSofa','n',34,34),('tableCoffee','c',-25,22),('televisionVintage','n',126,2,'up10'),('loungeChair','e',-22,44,-50),('bookcaseOpen','n',2,0),('lampRoundFloor','n',26,8),('cabinetTelevision','n',118,2)]),
  ('bedroom',[('bedDouble','n',48,1),('cabinetBedDrawer','n',30,2),('cabinetBedDrawer','n',88,2),('hamper','n',118,6),('bookcaseClosedDoors','n',2,1),('toybox','w',4,62),('pottedPlant','e',-14,70)]),
  ('kitchen',[('kitchenFridge','n',2,0),('kitchenCabinet','n',24,0),('kitchenSink','n',92,0),('kitchenStove','n',105,0) ,('tableRound','c',2,14),('chairRounded','c',-24,14,90),('chairRounded','c',28,14,-90),('trash','w',3,66)]),
  ('hall',[('sideTableDrawers','w',2,8,90),('pottedPlant','w',3,72)]),
  ('bath',[('washer','n',2,0),('dryer','n',22,0),('bathroomSink','n',54,0),('toilet','n',78,0),('bathtub','e',-2,56)])],
 yard=(12,14,360,136),side=(342,150,30,307),fy=(12,457,360,133),drive=(258,64),walk=(172,28),
 out=[('lemon',46,64),('bbq',214,40),('doghouse',318,48),('bedDog',290,78),('valve',352,128),('umbrella',150,58),('lounger',128,70),('bushA',30,134),('bushC',210,140),('bushB',250,138),('hedge',60,20),('hedge',140,20),('hedge',220,20),('hedge',300,20),
  ('palm',40,560),('bushA',60,470),('bushD',100,470),('bushB',140,470),('bushC',226,470),('rock',96,570),('mailbox',150,582),('bushB',116,566),('trashout',340,476),('car_lauren',290,520)],
 sign=(120,520),pet='dog',spots=dict(flowers=('kitchen','table'),))
H['ranch']=dict(name='THE DESERT RANCH',addr='42 JOSHUA TREE RD',theme='ranch',W=432,H=664,house=(18,342),yA=150,hA=90,hB=100,ext=('#d8a070','stucco','#b87848'),roof='#8a4a2c',cap='#f0d8a8',capd='#b08a5c',
 A=[('bedroom','BUNK ROOM',24,112,('planks','#b06c3a','#9c5a2e','#5a2e1a'),('#d88a5a','plain',None),['quiet','space']),('laundry','MUDROOM',142,62,('tiles','#c8b49a','#b09a80','#8a7660',12,9,False),('#c8d0a8','plain',None),['storage']),('kitchen','KITCHEN',210,126,('tiles','#e08850','#cc7038','#8a4426',14,10,False),('#58b0a4','plain',None),['kitchen','cozy'])],
 B=[('great','GREAT ROOM',24,196,('planks','#c07c44','#a86634','#5e321c'),('#f0dcb0','panel',None),['light','cozy','party']),('study','TACK ROOM',226,110,('planks','#a4683c','#925830','#54301c'),('#a85a3a','brick','#c07850'),['character','storage'])],
 dA=[('kitchen','yard',286,30),('bedroom','yard',32,28)],AB=[('bedroom','great',88,28),('kitchen','study',250,28),('laundry','great',150,28)],hAx=[('bedroom','laundry',136,226,28),('laundry','kitchen',204,226,28)],hBx=[('great','study',220,360,32)],front=('great',120,30),
 ground='dirt',win=[('bedroom',72),('kitchen',226),('laundry',162)],
 furn=[('bedroom',[('bedSingle','n',70,2),('hamper','e',-3,60),('cabinetBedDrawer','n',50,2),('bookcaseClosedWide','w',2,34,90)]),
  ('laundry',[('washer','n',2,0),('coatRackStanding','n',46,2),('breakerx','n',0,0)]),
  ('kitchen',[('kitchenFridge','n',2,0),('kitchenStove','n',24,0),('kitchenSink','n',46,0),('tableCloth','c',-14,16),('chairRounded','c',-42,18,90),('chairRounded','c',14,18,-90),('trash','e',-4,64)]),
  ('great',[('loungeSofaLong','n',4,30),('tableCoffeeSquare','c',-28,24),('piano','n',62,1),('televisionVintage','n',136,2,'up10'),('cabinetTelevision','n',126,2),('fan','e',-6,58),('loungeChair','c',44,26,-90),('pottedPlant','w',4,78)]),
  ('study',[('bookcaseOpen','n',2,0),('desk','n',40,6),('chairDesk','n',52,34,180),('toybox','e',-3,64),('globe','n',92,4),('bookcaseClosedDoors','n',74,0)])],
 yard=(12,14,408,136),side=(342,150,78,307),fy=(12,457,408,133),drive=(258,64),walk=(120,30),
 out=[('joshua',60,70),('joshua2',250,64),('saguaro',180,76),('agave',120,110),('agave',226,122),('rockR',150,44),('bbq',318,60),('swamp',356,170),('joshua',390,300),('bedGoat',394,220),('rockR',400,250),('agave',366,380),
  ('joshua2',44,560),('saguaro',88,500),('agave',70,480),('rockR',210,560),('agave',224,478),('mailbox',100,584),('trashout',344,476),('car_lauren',290,520),('saguaro',396,520),('agave',372,560),('joshua',406,420),('rockS',180,480)],
 sign=(180,530),pet='goat',fence='rail')
H['beach']=dict(name='THE BEACH CONDO',addr='7 SEAGLASS CT',theme='beach',W=352,H=692,house=(18,310),yA=196,hA=96,hB=90,ext=('#f4f6f4','siding','#cfe0ea'),roof='#4a9ad0',cap='#ffffff',capd='#a8c0d0',
 A=[('living','OCEAN LOUNGE',24,170,('planks','#f2dcb4','#e6cc9c','#b8925e'),('#ffffff','siding',None),['view','light','party']),('kitchen','GALLEY KITCHEN',200,104,('tiles','#ffffff','#8cd4e4','#c4dce4',10,8,True),('#8ad8d0','plain',None),['kitchen','modern'])],
 B=[('bedroom','CAPTAIN\'S ROOM',24,112,('planks','#e8d0a4','#dcc090','#ac8856'),('#6cb4dc','stripe','#ffffff'),['view','quiet']),('hall','ENTRY',142,56,('tiles','#ffffff','#f4b4a0','#d8d8d8',10,8,True),('#ffd8c4','plain',None),['character']),('bath','BATH & LAUNDRY',204,100,('tiles','#f4ffff','#f49a88','#c4dce0',8,6,True),('#fff0d8','plain',None),['modern','storage'])],
 dA=[('living','yard',92,34)],AB=[('living','bedroom',60,28),('living','hall',156,28),('kitchen','bath',256,28)],hAx=[('living','kitchen',194,240,30)],hBx=[('bedroom','hall',136,392,28),('hall','bath',198,392,28)],front=('hall',156,28),
 ground='sand',win=[('living',36),('living',138),('kitchen',240)],
 furn=[('living',[('loungeDesignSofaCorner','c',-46,8),('tableCoffeeGlass','c',-16,26),('televisionModern','n',134,1,'up11'),('cabinetTelevisionDoors','n',128,2),('cabinetTelevisionx','n',0,0),('stereo','n',42,3),('pottedPlant','n',2,2),('loungeDesignChair','c',46,14,-90)]),
  ('kitchen',[('kitchenFridgeSmall','n',2,0),('kitchenStoveElectric','n',22,0),('kitchenSink','n',80,0),('kitchenBar','c',-22,18),('kitchenBar','c',-2,18),('stoolBar','c',-20,34),('stoolBar','c',4,34),('trash','e',-3,68)]),
  ('bedroom',[('bedDouble','n',42,1),('lampRoundFloor','n',34,4),('hamper','w',4,56),('bookcaseOpenLow','n',90,1),('toybox','e',-3,62)]),
  ('hall',[('sideTable','w',2,10,90),('coatRackStanding','e',-3,64)]),
  ('bath',[('shower','n',2,0),('bathroomSinkSquare','n',34,0),('toiletSquare','n',58,0),('washer','n',80,0)])],
 yard=(6,60,340,136),side=(310,196,34,303),fy=(6,499,340,120),drive=(226,64),walk=(156,28),
 out=[('umbrellaB',60,120),('umbrella',270,112),('lounger',40,136),('loungerO',250,130),('surfrack',318,214),('palmB',26,186),('palmS',300,182),('bedCat',214,176),
  ('palm',36,590),('palmS',334,590),('bushD',60,512),('bushA',112,512),('bushC',206,512),('mailbox',140,610),('trashout',306,516),('car_lauren',258,560),('rock',96,596),('bushB',118,598)],
 sign=(104,560),pet='cat',fence='white')
H['hills']=dict(name='THE HILLS HOUSE',addr='9000 STARLIGHT DR',theme='hills',W=464,H=684,house=(18,316),yA=164,hA=100,hB=100,ext=('#a86a40','panel','#7a4628'),roof='#3c3448',cap='#e8d8c0',capd='#8a7468',
 A=[('suite','PRIMARY SUITE',24,122,('carpet','#e8c08c','#d4a870'),('#c87048','plain',None),['quiet','modern']),('lounge','SUNKEN LOUNGE',152,158,('planks','#9a5632','#864828','#4a2418'),('#e8dcc4','panel',None),['view','light','party'])],
 B=[('kitchen','CHEF\'S KITCHEN',24,126,('tiles','#f0e4d0','#4a4458','#a89c90',12,9,True),('#e89c34','plain',None),['kitchen','modern','party']),('foyer','FOYER',156,58,('tiles','#e8e0e0','#d4c8cc','#a09498',14,10,False),('#7a8a4c','diamond','#98a868'),['character']),('screen','SCREENING ROOM',220,90,('carpet','#7a2c4a','#642040'),('#43305c','diamond','#5c4478'),['party','cozy'])],
 dA=[('lounge','yard',216,36)],AB=[('suite','kitchen',40,28),('lounge','foyer',170,28)],hAx=[('suite','lounge',146,246,30)],hBx=[('kitchen','foyer',150,384,30),('foyer','screen',214,384,30)],front=('foyer',170,30),
 ground='lawn',win=[('suite',76),('lounge',166),('lounge',268)],
 furn=[('suite',[('bedDouble','n',44,1),('cabinetBedDrawer','n',24,2),('cabinetBedDrawer','n',84,2),('hamper','e',-3,66),('bookcaseClosedDoors','w',2,48,90)]),
  ('lounge',[('loungeDesignSofaCorner','c',-26,10),('tableCoffeeGlassSquare','c',-4,32),('loungeChairRelax','c',44,22,-60),('bookcaseOpen','n',2,0),('lampRoundFloor','n',26,4),('pottedPlant','e',-3,4),('globe','e',-4,78)]),
  ('kitchen',[('kitchenFridgeLarge','n',2,0),('kitchenStove','n',50,0),('kitchenSink','n',72,0),('kitchenCabinet','n',94,0),('table','c',4,20),('chairModernCushion','c',-26,22,90),('chairModernCushion','c',36,22,-90),('trash','w',3,72)]),
  ('foyer',[('sideTableDrawers','e',-2,10,-90),('pottedPlant','w',3,76)]),
  ('screen',[('televisionModern','n',30,3,'up10'),('cabinetTelevision','n',26,2),('speaker','n',8,4),('speaker','n',72,4),('loungeSofa','c',-6,20,180),('toybox','e',-3,66)])],
 yard=(12,54,440,110),side=(316,164,136,307),fy=(12,471,440,126),drive=(240,64),walk=(170,30),pool=(336,206,92,150),
 out=[('olive',40,140),('loungerO',352,176),('loungerO',384,176),('umbrella',414,186),('hottub',398,402),('bbq',120,96),('bedCoon',56,100),('bushD',90,150),('bushC',150,152),('bushA',300,152),('palmS',440,150),('palmS',442,440),('agave',324,440),('hedge',60,60),
  ('palm',44,570),('agave',74,520),('bushC',60,484),('bushD',110,484),('bushA',222,484),('agave',140,560),('rock',214,572),('mailbox',154,590),('trashout',324,488),('car_lauren',272,540),('palm',420,570),('bushB',350,570),('bushC',384,484)],
 sign=(118,530),pet='coon',fence='white')
