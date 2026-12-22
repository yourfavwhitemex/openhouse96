# the cast: looks used by the 3D people builder
C={}
def P(n,**k):C[n]=k
P('maya',skin='#a8643c',hair='#2a1622',hs='bun',top='#3fae62',bottom='#3a5aa8',shoes='#5a2a2a',bag='#c08a52')
P('dev',skin='#d8a070',hair='#4a2a1c',hs='short',top='#3a90c8',bottom='#c8ac78',shoes='#5a3a1c',sleeve='short')
P('gus',skin='#e8b08a',hair='#c8c4c4',hs='bald',top='#b83a32',bottom='#3a4a7a',shoes='#4a2c1c',belly=1,bulk=1.22,hat='cap',hatc='#2f7a58',stache='#d8d4d0',sleeve='long')
P('roxy',skin='#f0c0a0',hair='#d83a2a',hs='bob',top='#22222c',jacket='#f0d8b0',bottom='#22222c',style='skirt',shoes='#c8283c',tights='#4a3a4a',sleeve='long',pose='hips')
P('chip',skin='#f0c4a0',hair='#e8c060',hs='spiky',top='#fff6e4',jacket='#4a5a8a',bottom='#c8ac78',shoes='#3a2a2a',sleeve='long',pose='phone',tie='#f5c518')
P('dot',skin='#f4ccb0',hair='#e4e0ec',hs='curls',top='#e88ab0',bottom='#b06aa8',style='dress',shoes='#8a5a7a',h=.88,bulk=1.1,bag='#fff6e4',sleeve='long')
P('harold',skin='#ecb894',hair='#dcd8dc',hs='bald',top='#f5e0a0',bottom='#8a7a5a',shoes='#4a3424',h=.95,bulk=1.08,stache='#e8e4e8',tie='#c8283c',sleeve='long')
P('sunny',skin='#c8844c',hair='#f0d060',hs='long',top='#ff8a5a',bottom='#5ac8c0',style='shorts',shoes='#f5c518',sleeve='none',hat='band',hatc='#ff6a9a')
P('kai',skin='#b87444',hair='#3a2018',hs='bob',top='#f5c518',bottom='#e85a6a',style='shorts',shoes='#8a5a34',sleeve='short',neck='#fff6e4')
P('valentina',skin='#d89868',hair='#1e1224',hs='big',top='#8a3ab8',bottom='#8a3ab8',style='dress',shoes='#f5c518',neck='#f5c518',sleeve='none',pose='hips')
P('okafor',skin='#7a4a30',hair='#4a4048',hs='short',top='#fff6e4',jacket='#8a6a44',bottom='#5a4a3a',shoes='#2a1a1a',beard='#5a5058',sleeve='long',tie='#3fae62')
P('nadia',skin='#e0a880',hair='#3a2430',hs='pony',top='#e8483c',bottom='#3a5aa8',shoes='#fff6e4',sleeve='short')
P('leo',skin='#e0a880',hair='#4a2a1c',hs='short',top='#5ac878',bottom='#3a78c8',style='shorts',shoes='#e8483c',h=.62,hat='cap',hatc='#e8483c',sleeve='short',stripe='#fff6e4')
P('photog',skin='#d8a070',hair='#22222c',hs='short',top='#5a6478',bottom='#33384a',shoes='#1e1e28',hat='cap',hatc='#22222c',pose='camera',sleeve='long')
P('rick',skin='#e0a478',hair='#6a3a20',hs='short',top='#3a6ab0',bottom='#4a5a88',shoes='#6a3a20',boots=1,hat='cowboy',hatc='#d8b070',sleeve='long',stache='#6a3a20')
P('june',skin='#8a5434',hair='#1e1218',hs='afro',top='#f5c518',bottom='#e8784a',style='skirt',shoes='#fff6e4',sleeve='short',neck='#5ac8c0')
P('surfer',skin='#d89868',hair='#f0c850',hs='long',top='#d89868',bottom='#ff6a9a',style='shorts',shoes='#d89868',sleeve='none')
P('lauren',skin='#eba874',hair='#6e3a20',hl='#b06c38',hs='lauren',top='#2c2738',bottom='#2c2738',shoes='#241c2c',sleeve='none',vneck=1,wide_leg=1,bulk=.92)
PET=dict(
 dog=dict(c='#fbf4e8',patch='#c07a3c',hc='#c07a3c',muz='#fbf4e8',ear='flop',earc='#8a5028',tail='up',collar='#e8283c',leg=.26,len=.33,r=.16,head=.16),
 goat=dict(c='#efe4d0',hc='#d8c4a4',muz='#fbf4e8',ear='side',earc='#b89a78',tail='stub',horn='#7a6a5a',goatee='#fbf4e8',leg=.4,len=.36,r=.19,neck=.3,head=.14,snout=.9,sock='#4a3a34',collar='#3a78c8',patch='#b08a62'),
 cat=dict(c='#f0a048',belly='#fff0dc',muz='#fff0dc',ear='point',tail='cat',leg=.22,len=.28,r=.125,head=.145,snout=.35,sock='#fff0dc',patch='#d07a28',neck=.18,hz=.06),
 coon=dict(c='#8a8a98',belly='#c4c0c8',muz='#e8e4e8',mask='#33303e',ear='point',tail='ring',leg=.2,len=.28,r=.17,head=.155,snout=.5,sock='#33303e',legc='#5a5868',neck=.14))
