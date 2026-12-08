# OPEN HOUSE '96

**Stage the house. Wrangle the dog. Sell the yard.**

<img src="press/poster.png" alt="OPEN HOUSE '96 poster" width="360">

Lauren Sandoval of RE/MAX All-Pro has five in-game minutes to get a sunny Southern California bungalow ready before the buyers pull into the driveway at 1:00. The laundry is on the couch, the open-house sign is still in her car, the side gate won't stay latched, and Biscuit the dog has plans of his own. OPEN HOUSE '96 is a chunky late-'90s pixel-art arcade game: about 90 seconds of setup, then a walking tour where every choice shows up in the buyers' reactions.

It plays in any modern browser, on desktop or phone, with no account and no install. Press and creators: see the [media kit](https://openhouse96.victorianuestra.com/press/).

## Play

Open `index.html` in a browser. The whole game is that one file: art, sound and music are built in. The only outside request is for two Google Fonts used in the HUD; without them it falls back to system fonts.

To put it online, see [Publish with GitHub Pages](#publish-with-github-pages) below. On iPhone, open the site in Safari, tap Share, then **Add to Home Screen** to get the game as an app icon that opens full screen.

## Controls

| Action | Keyboard | Phone |
| --- | --- | --- |
| Move | WASD or arrow keys | Thumbstick |
| Interact (one prompt for the closest object) | Space | Big INTERACT button (its label changes, like "Latch gate") |
| Dash | Shift | DASH button |
| Pause | Esc or P | PAUSE button |
| Mute | M | SOUND button |
| Restart | | RESTART button |

You can move and interact at the same time.

## The Bungalow

**1. Get the house ready (12:55 to 1:00).** The clock starts when Lauren takes the keys from the lockbox. Four staging tasks, one point each, in any order:

- Open the living-room blinds and let the afternoon sun in.
- Carry the laundry from the couch to the basket down the hall.
- Take the RE/MAX flyers from the kitchen island to the entry table.
- Grab the open-house sign from beside her car and plant it on the front lawn.

She can carry one thing at a time. Grabbing something else drops what she is holding. When the blinds are open and the laundry is away, the photographer gets the shot.

**2. The dog and the sprinklers.** About 35 seconds in, the sprinkler timer clicks on and the unlatched side gate swings open. Biscuit pricks up his ears, crouches, and bolts for the driveway. Latch the gate or shut off the timer early and that part never happens. If he gets out, a treat from the kitchen jar makes him follow Lauren home. Dash through running sprinklers and she slips; if she is carrying flyers they scatter and she has to pick all three up.

**3. Show the house.** At 1:00 the buyers pull in whether the house is ready or not, and wait at the porch until Lauren greets them. Maya says their dog needs room to run; Dev asks about the afternoon light. Lead them to two stops (backyard, living room, or the kitchen's sunny nook or cabinets) and press Interact to show each one. Their reactions depend on the real state of the house. If Lauren gets ahead of them, the stop starts on its own once they catch up. They give her about 45 seconds of walking time (the clock stops while anyone is talking), and Maya mentions their next showing when time is getting short.

## Scoring

| Category | Points |
| --- | --- |
| House ready | 1 per staging task, up to 4 |
| Dog and yard | 1 for Biscuit safe, 1 for sprinklers off |
| Tour | 2 for opening in a ready backyard (or 1 for a strong indoor opener), 1 for a prepared second stop, 1 for showing what they asked for |

8 to 10 is **OFFER INCOMING**, 5 to 7 is **THEY WANT A SECOND LOOK**, 0 to 4 is **THEY'RE STILL LOOKING**. The results screen shows each category and a comment from the buyers, and your best score is saved in the browser.

## Publish with GitHub Pages

1. In the repository, open **Settings → Pages**.
2. Under **Build and deployment**, set **Source** to **Deploy from a branch**.
3. Set **Branch** to **main** and the folder to **/ (root)**, then select **Save**.

After a minute or two the game is live at `https://openhouse96.victorianuestra.com` (custom domain set in `CNAME`). Every push to `main` updates it. To use your own subdomain instead, add a `CNAME` file with the domain name and point a CNAME record at `<your-username>.github.io` with your DNS provider.

## Project layout

```
index.html        The game (single file)
art/              Game-ready sprites: Lauren's sheet and portrait, buyers, photographer, sign, RE/MAX All-Pro logo
press/            Media kit page (press/index.html): copy, fact sheet, logo, key art, banner, screenshots
tests/playtest.js Automated playthrough on desktop and phone (Playwright)
icons/            Home-screen and browser icons (from the poster)
manifest.webmanifest  App name and icons for "Add to Home Screen"
```

## Testing

```
npm install
npx playwright install chromium
npm test
```

The test plays the level with a bot on the keyboard and with touch on a phone-sized screen. It checks a perfect run, a messy run, the dog escape and treat lure, early gate and sprinkler prevention, the flyer scatter, and that Play Again resets everything. Screenshots go to `tests/shots/`.

## Credits

- Lauren's sprites and portrait are made from her own pixel-art character sheet.
- The RE/MAX All-Pro name and balloon logo belong to their owners and appear here because this game stars one of their agents.
- Furniture, cars and trees are fake-3D "sprite stacks" carved with [sprite-stacking](https://github.com/danielwh2/sprite-stacking) (MIT).
- HUD fonts: Pixelify Sans and Rubik, from Google Fonts.

## Credits

- Sound effects and the tour music (Music Loop 5): [HAP 8-Bit SFX & Music Pack V2](https://hunteraudioproduction.com) by Hunter Audio Production, used under its license for use inside this game only (please don't extract them).
- Footsteps: [40 FREE PSX Crunchy Footsteps](https://itch.io/c/6202534/sounds) by Hazard Pay (royalty free).
- Sprinkler spray: [Weather Elements](https://heltonyan.itch.io/weatherelements) by Helton Yan, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- Menu clicks: Interface Sounds by [Kenney](https://kenney.nl) (CC0).
- Checklist and button icons: [Pixel Icon Library](https://github.com/hackernoon/pixel-icon-library) by HackerNoon, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- Keyboard pictures: Control Pack by Pixlyee, licensed for use inside this game only.
- Banner ribbon: UI Pack: Pixel Adventure by [Kenney](https://kenney.nl) (CC0).
- House lighting: the colour-ramp technique from [LutLight2D](https://github.com/NullTale/LutLight2D) by NullTale (MIT), rebuilt for canvas.
- START button: made with the kit and method from [Pixel Worlds](https://github.com/finktheartist/pixel-worlds) by Justin Finkelman (MIT).
- Buyers' minivan: modelled in [hakobench](https://github.com/harukaappscreate/hakobench) (MIT), see `art/van/`, and drawn with [sprite-stacking](https://github.com/danielwh2/sprite-stacking) (MIT).
- Pixel effects (staging burst, sprinkler splash, confetti, firework): [pixelfx](https://github.com/patch-gg/pixelfx) by Patch, MIT License, with parts adapted from Sprite Fusion's pixel art VFX by Hugo Duprez (MIT).
- Diamond screen wipe: ported from [Universal Transition Shader](https://github.com/cashew-olddew/Universal-Transition-Shader) by cashew-olddew (CC0).
