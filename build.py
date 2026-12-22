# joins src/*.js into one page: python3 build.py
import os,re
D=os.path.dirname(os.path.abspath(__file__));R=lambda n:open(f'{D}/src/{n}').read()
js='\n'.join(R(n) for n in('data.js','core.js','cast.js','game.js','draw.js','ui.js'))
html='''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>OPEN HOUSE '96</title>
<meta name="claude:search" content="OPEN HOUSE '96, a late-'90s pixel arcade game starring real estate agent Lauren Sandoval. Tidy a house against the clock, chase the pet, answer buyers' questions, then sell to the best offer. Top-down time-management game with four houses, combos and bidding wars, on phone or keyboard.">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover,user-scalable=no">
<meta name="description" content="Stage the house. Catch the dog. Start a bidding war. A '96-style pixel arcade game starring Lauren Sandoval.">
<meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent"><meta name="theme-color" content="#160a1e">
<link rel="manifest" href="manifest.webmanifest"><link rel="apple-touch-icon" href="icons/apple-touch-icon.png"><link rel="icon" href="icons/icon-192.png"><meta property="og:title" content="OPEN HOUSE '96"><meta property="og:description" content="Stage the house. Catch the dog. Start a bidding war."><meta property="og:image" content="https://openhouse96.victorianuestra.com/press/thumb.png"><meta name="twitter:card" content="summary_large_image">
<style>html,body{margin:0;height:100%;background:#160a1e;overflow:hidden;overscroll-behavior:none;touch-action:none;-webkit-user-select:none;user-select:none;-webkit-tap-highlight-color:transparent}#w{position:fixed;top:env(safe-area-inset-top);left:env(safe-area-inset-left);right:env(safe-area-inset-right);bottom:0;overflow:hidden}canvas{display:block;image-rendering:pixelated;image-rendering:crisp-edges;image-rendering:pixelated;touch-action:none;outline:none}#ld{position:fixed;inset:0;display:flex;align-items:center;justify-content:center;color:#ffd23a;font:700 18px monospace}</style>
</head>
<body><div id="w"><canvas id="g" tabindex="0" aria-label="Open House '96 game"></canvas></div><div id="ld">Unlocking the door...</div>
<script>
/* pixelfx (https://github.com/patch-gg/pixelfx), MIT License, Copyright (c) 2026 Patch. Parts adapted from Sprite Fusion's pixel art VFX, MIT, Copyright (c) 2026 Hugo Duprez. */
'''+R('pfx.js')+'''
</script>
<script>
"use strict";
'''+js+'''
</script>
</body>
</html>
'''
open(f'{D}/index.html','w').write(html);print('index.html',len(html)//1024,'KB')
