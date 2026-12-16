# Corne keyboard layouts

| Keyboard | Source | Install |
| --- | --- | --- |
| Corne-ish Zen v2 | [ZMK keymap](config/corneish_zen.keymap) | Download the left and right firmware from a successful **Build** workflow run and flash the matching image to each half. |
| YU-WC46 (W-CORNE) | [Vial profile](vial/yu-wc46.vil) | Connect the 2.4 GHz receiver, select W-CORNE in Vial, and save a backup. Then use **File → Load saved layout**. |

## Using the layout

- On the Zen, hold the inner left thumb for Numbers or the inner right thumb
  for Symbols. Tap them for Tab or Enter. On the YU, the inner thumbs send
  Tab and Enter. On both keyboards, the middle thumbs send Space and Backspace.
- On the YU, hold the bottom-left Ctrl key for Numbers or the key right of
  `/?` for Symbols. Both layers activate on press, and tapping either key
  alone sends no keystroke.
- On the YU, hold the key directly above the Symbols corner for Function.
  On the Zen, hold either bottom corner. From Function, the left inner thumb
  sends Ctrl+Tab and the right inner thumb sends Caps Lock.
- On the Zen, hold the left outside home-row key for Workspace or tap it for
  Alt+Tab. On the YU, that key sends Alt+Tab.
- On the Zen, hold Numbers and press the key just right of P to toggle Windows
  mode. Hold Function and press the right outside home-row key to toggle Gaming.
- To open Move window, hold Function and the slash position on the Zen, or hold
  the lower-left extra button on the YU.

## ASCII keymaps

`Tap/Hold` shows a dual-role key. `...` falls through to a lower layer and
`--` disables a position. `GUI` is Command on macOS and the Windows key on
Windows. `Alt` is Option on macOS. `tog:` toggles a layer and `to:` switches
to the named base layer.

<!-- BEGIN GENERATED KEYMAPS -->
<!-- Keymap sources SHA-256 65fcda792f4d1178676ed5e7e76bcaf4715a7977afd172e44fe2f26b02938845 -->

| Layer | Corne-ish Zen v2 | YU-WC46 |
| --- | --- | --- |
| Mac | Yes | Yes |
| Windows | Yes | — |
| Numbers | Yes | Yes |
| Symbols | Yes | Yes |
| Function | Yes | Yes |
| Gaming | Yes | — |
| Workspace | Yes | — |
| Move window | Yes | Yes |

| Keyboard | Home-row hold | Tab/Numbers hold | Enter/Symbols hold |
| --- | ---: | ---: | ---: |
| Corne-ish Zen v2 | 225 ms | 125 ms | 95 ms |
| YU-WC46 | 150 ms | — | — |

The YU receiver uses 30 ms for home-row tap macros. Its global tap-code delay is 10 ms. The Zen uses native ZMK hold-tap.

<details><summary>Mac</summary>

Corne-ish Zen v2

```text
[    Esc     ] [Q/Esc ] [  W  ] [  E  ] [   R   ] [   T   ]    [    Y    ] [   U   ] [  I  ] [  O  ] [  P   ] [--]
[Alt+Tab/Work] [A/Ctrl] [S/Alt] [D/GUI] [F/Shift] [   G   ]    [    H    ] [J/Shift] [K/GUI] [L/Alt] [;/Ctrl] [--]
[     Fn     ] [  Z   ] [  X  ] [  C  ] [   V   ] [   B   ]    [    N    ] [   M   ] [  ,  ] [  .  ] [  /   ] [Fn]
                                [Shift] [ Space ] [Tab/Num]    [Enter/Sym] [ Bksp  ] [Shift]
```

YU-WC46

```text
[  Esc  ] [Q/Esc ] [  W  ] [  E  ] [   R   ] [ T ]    [  Y  ] [   U   ] [  I  ] [  O  ] [  P   ] [-- ]
[Alt+Tab] [A/Ctrl] [S/Alt] [D/GUI] [F/Shift] [ G ]    [  H  ] [J/Shift] [K/GUI] [L/Alt] [;/Ctrl] [Fn ]
[  Num  ] [  Z   ] [  X  ] [  C  ] [   V   ] [ B ]    [  N  ] [   M   ] [  ,  ] [  .  ] [  /   ] [Sym]
                           [Shift] [ Space ] [Tab]    [Enter] [ Bksp  ] [Shift]
```

YU extra buttons (left upper/lower, right upper/lower) `[--] [Move]    [Shift] [--]`

</details>

<details><summary>Windows</summary>

Corne-ish Zen v2

```text
[    Esc     ] [Q/Esc] [  W  ] [  E   ] [   R   ] [   T   ]    [    Y    ] [   U   ] [  I   ] [  O  ] [  P  ] [--]
[Alt+Tab/Work] [A/GUI] [S/Alt] [D/Ctrl] [F/Shift] [   G   ]    [    H    ] [J/Shift] [K/Ctrl] [L/Alt] [;/GUI] [--]
[     Fn     ] [  Z  ] [  X  ] [  C   ] [   V   ] [   B   ]    [    N    ] [   M   ] [  ,   ] [  .  ] [  /  ] [Fn]
                               [Shift ] [ Space ] [Tab/Num]    [Enter/Sym] [ Bksp  ] [Shift ]
```

</details>

<details><summary>Numbers</summary>

Corne-ish Zen v2

```text
[...] [ 1 ] [ 2 ] [ 3 ] [ 4 ] [ 5 ]    [  Home   ] [ End ] [  PgUp  ] [  PgDn   ] [--] [tog:Win]
[...] [ 6 ] [ 7 ] [ 8 ] [ 9 ] [ 0 ]    [  Left   ] [Down ] [   Up   ] [  Right  ] [--] [  --   ]
[...] [...] [...] [...] [...] [ . ]    [Shift+Ins] [PrtSc] [Alt+Left] [Alt+Right] [--] [  ...  ]
                  [...] [...] [...]    [   ...   ] [ Del ] [  ...   ]
```

YU-WC46

```text
[...] [ 1 ] [ 2 ] [ 3 ] [ 4 ] [ 5 ]    [  Home   ] [ End ] [  PgUp  ] [  PgDn   ] [--] [-- ]
[...] [ 6 ] [ 7 ] [ 8 ] [ 9 ] [ 0 ]    [  Left   ] [Down ] [   Up   ] [  Right  ] [--] [-- ]
[...] [...] [...] [...] [...] [ . ]    [Shift+Ins] [PrtSc] [Alt+Left] [Alt+Right] [--] [...]
                  [...] [...] [...]    [   ...   ] [ Del ] [  ...   ]
```

YU extra buttons (left upper/lower, right upper/lower) `[...] [...]    [...] [...]`

</details>

<details><summary>Symbols</summary>

Both keyboards

```text
[...] [!] [@] [ # ] [  $  ] [   %   ]    [ [ ] [ ] ] [ { ] [}] ['] [-- ]
[...] [^] [&] [ * ] [  (  ] [   )   ]    [ _ ] [ = ] [ ` ] [~] [|] [-- ]
[...] [,] [.] [ ' ] [  "  ] [   ?   ]    [ - ] [ + ] [ < ] [>] [\] [...]
              [GUI] [Space] [Alt+Tab]    [...] [...] [...]
```

YU extra buttons (left upper/lower, right upper/lower) `[...] [...]    [...] [...]`

</details>

<details><summary>Function</summary>

Corne-ish Zen v2

```text
[Unpair] [BT 0] [BT 1] [BT 2 ] [BT 3 ] [  BT 4  ]    [ F1 ] [    F2    ] [ F3  ] [F4 ] [ F5 ] [Unpair all]
[Reset ] [BLE ] [Left] [Play ] [Right] [  Bri+  ]    [ F6 ] [    F7    ] [ F8  ] [F9 ] [F10 ] [ tog:Game ]
[ Boot ] [USB ] [Vol-] [Mute ] [Vol+ ] [  Bri-  ]    [ -- ] [Ctrl+GUI+Q] [ F11 ] [F12] [Move] [   Boot   ]
                       [GUI+1] [GUI+2] [Ctrl+Tab]    [Caps] [  GUI+3   ] [GUI+4]
```

YU-WC46

```text
[-- ] [--] [ -- ] [ --  ] [ --  ] [   --   ]    [ F1 ] [    F2    ] [ F3  ] [F4 ] [F5 ] [-- ]
[-- ] [--] [Left] [Play ] [Right] [  Bri+  ]    [ F6 ] [    F7    ] [ F8  ] [F9 ] [F10] [-- ]
[...] [--] [Vol-] [Mute ] [Vol+ ] [  Bri-  ]    [ -- ] [Ctrl+GUI+Q] [ F11 ] [F12] [-- ] [...]
                  [GUI+1] [GUI+2] [Ctrl+Tab]    [Caps] [  GUI+3   ] [GUI+4]
```

YU extra buttons (left upper/lower, right upper/lower) `[...] [...]    [...] [...]`

</details>

<details><summary>Gaming</summary>

Corne-ish Zen v2

```text
[ ... ] [Q] [W] [  E  ] [ ... ] [...]    [...] [...] [...] [...] [...] [ ...  ]
[Shift] [A] [S] [  D  ] [  F  ] [...]    [...] [...] [...] [...] [...] [ ...  ]
[Ctrl ] [Z] [X] [  C  ] [ ... ] [...]    [...] [...] [...] [...] [...] [to:Mac]
                [Space] [Space] [...]    [...] [...] [...]
```

</details>

<details><summary>Workspace</summary>

Corne-ish Zen v2

```text
[...] [Alt+1] [Alt+2] [Alt+3] [Alt+4] [Alt+5]    [...] [...] [...] [...] [...] [...]
[...] [Alt+6] [Alt+7] [Alt+8] [Alt+9] [Alt+0]    [...] [...] [...] [...] [...] [...]
[...] [ ... ] [ ... ] [ ... ] [ ... ] [ ... ]    [...] [...] [...] [...] [...] [...]
                      [ ... ] [ ... ] [ ... ]    [...] [...] [...]
```

</details>

<details><summary>Move window</summary>

Both keyboards

```text
[...] [Alt+Shift+1] [Alt+Shift+2] [Alt+Shift+3] [Alt+Shift+4] [Alt+Shift+5]    [...] [...] [...] [...] [...] [...]
[...] [Alt+Shift+6] [Alt+Shift+7] [Alt+Shift+8] [Alt+Shift+9] [Alt+Shift+0]    [...] [...] [...] [...] [...] [...]
[...] [    ...    ] [    ...    ] [    ...    ] [    ...    ] [    ...    ]    [...] [...] [...] [...] [...] [...]
                                  [    ...    ] [    ...    ] [    ...    ]    [...] [...] [...]
```

YU extra buttons (left upper/lower, right upper/lower) `[...] [...]    [...] [...]`

</details>

<!-- END GENERATED KEYMAPS -->

## Updating a map

Edit the Zen keymap or the saved Vial profile, then regenerate this README.

```sh
python3 scripts/update-keymaps.py
```

Commit the README with the mapping change. The build workflow checks that
both sources agree with the generated maps.
