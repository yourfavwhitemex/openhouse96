# Buyers' minivan

`van.json` is the model, made with [hakobench](https://github.com/harukaappscreate/hakobench) (MIT). `hakobench-check.png` is its check render.

To rebuild the in-game sprite stack:

```sh
hakobench lint van.json
python3 slice.py van.json van_slices.png   # 16 height slices, 16 x 32 each
```

Then rotate each slice 180 degrees (the game's stacks have the nose at the bottom) and paste the PNG into `STK.van` in `index.html`.
