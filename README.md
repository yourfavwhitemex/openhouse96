# OPEN HOUSE '96

**Stage the house. Catch the dog. Start a bidding war.**

<img src="press/poster.png" alt="OPEN HOUSE '96 poster" width="360">

Lauren Sandoval of RE/MAX All-Pro has until 1:00 to turn a mess into a listing. Scoop up the clutter, bake the cookies, plant the sign, and keep the pet out of the hamper. Then the buyers arrive, and every one of them wants something different.

A MexGaming game. Plays in any modern browser, on a phone or a keyboard, with no account and no install.

## How it plays

1. **Get it ready (about two minutes).** Run over clutter to pick it up, and follow the dotted trail to the glowing hamper, sink, toy box, shelf or trash to drop it off. Open blinds, make the bed, mop spills. Jobs done back to back build a combo. Clear a room and it lights up.
2. **Dress it up.** The sign, flowers, a candle and balloons are in Lauren's car. Cookies go in the oven, and need to come out in time.
3. **Show it.** Buyers walk the house on their own and react to what they see. When one has a question, run over and pick the right answer.
4. **Sell it.** Happy buyers make offers. Two very happy buyers start a bidding war. Accept, or counter and risk it.

Commission buys upgrades. Each sale earns up to three stars and unlocks the next house.

| House | Pet | Trouble |
| --- | --- | --- |
| The Bungalow | Biscuit the dog | Sprinklers |
| The Desert Ranch | Waffles the goat | Wind and tumbleweeds |
| The Beach Condo | Mochi the cat | A sandy surfer who wants the shower |
| The Hills House | Bandit the raccoon | Little earthquakes |

## Controls

| Action | Keyboard | Phone |
| --- | --- | --- |
| Move | WASD or arrows | Drag anywhere |
| Action | Space | Big button |
| Dash | Shift | DASH |
| Answer | 1, 2, 3 or arrows and Space | Tap |
| Pause / mute | Esc / M | Pause button |

## Files

```
index.html      The built game, one file. Made by build.py, so don't edit it by hand
build.py        Joins src/ into index.html: python3 build.py
src/core.js     Screen, sprites, text, input, sound
src/cast.js     Buyers and their lines, house prices, upgrades
src/game.js     Staging, pets, trouble, buyers
src/draw.js     The world and the HUD
src/ui.js       Menus, offers, results
src/data.js     Packed art, floor plans, font and sound (generated)
art/pipeline/   How the art is made: 3D models rendered to pixel sprites, floor plans, textures
tests/          npm test plays the page with real taps and keys, then a bot sells all four houses
press/          Media kit (still shows the first version)
```

## Credits

- Title art, sign and portrait are from Lauren's own artwork. The RE/MAX All-Pro name and balloon logo belong to their owners and appear because the game stars one of their agents.
- Furniture, cars and plants: Furniture Kit, Nature Kit and Car Kit by [Kenney](https://kenney.nl) (CC0), rendered to pixel sprites. People, pets and props are modelled in code for this game. Rendering uses [three.js](https://github.com/mrdoob/three.js) (MIT).
- Sound effects and music: [HAP 8-Bit SFX & Music Pack V2](https://hunteraudioproduction.com) by Hunter Audio Production, licensed for use inside this game only (please don't extract them).
- Footsteps: 40 FREE PSX Crunchy Footsteps by Hazard Pay (royalty free). Menu click: Interface Sounds by Kenney (CC0).
- Sprinkler spray: [Weather Elements](https://heltonyan.itch.io/weatherelements) by Helton Yan, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- Effects: [pixelfx](https://github.com/patch-gg/pixelfx) by Patch (MIT), with parts from Sprite Fusion's VFX by Hugo Duprez (MIT).
- Screen wipe: after [Universal Transition Shader](https://github.com/cashew-olddew/Universal-Transition-Shader) by cashew-olddew (CC0).
- Font: Pixel Operator by Jayvee Enaguas (CC0).
