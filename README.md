# Corne keyboard layouts

| Keyboard | Source | Install |
| --- | --- | --- |
| Corne-ish Zen v2 | [ZMK keymap](config/corneish_zen.keymap) | Download the left and right firmware from a successful **Build** workflow run and flash the matching image to each half. |
| YU-WC46 (W-CORNE) | [Vial profile](vial/yu-wc46.vil) | Connect the 2.4 GHz receiver, select W-CORNE in Vial, and save a backup. Then use **File → Load saved layout**. |

## Using the layout

- The inner thumbs send Tab and Enter. The middle thumbs send Space and Backspace.
- Hold the bottom-left key, left of Z, for Numbers or the key right of `/?`
  for Symbols. Both layers activate on press. Tapping either key alone sends
  no keystroke.
- Hold the key directly above the Symbols corner for Function. From Function,
  the left inner thumb sends Ctrl+Tab and the right inner thumb sends Caps Lock.
- The left outside home-row key sends Alt+Tab.
- On the Zen, hold Numbers and press the key just right of P to toggle Windows
  mode. Hold Function and press `/?` to toggle Gaming.

## ASCII keymaps

`Tap/Hold` shows a dual-role key. `...` falls through to a lower layer and
`--` disables a position. `GUI` is Command on macOS and the Windows key on
Windows. `Alt` is Option on macOS. `tog:` toggles a layer and `to:` switches
to the named base layer.

<!-- BEGIN GENERATED KEYMAPS -->
<!-- Keymap sources SHA-256 8e2d44c54eaaecd7928832ad77db6c7039387a2607e0e48c52c20a4f254d97be -->

| Layer | Corne-ish Zen v2 | YU-WC46 |
| --- | --- | --- |
| Mac | Yes | Yes |
| Windows | Yes | — |
| Numbers | Yes | Yes |
| Symbols | Yes | Yes |
| Function | Yes | Yes |
| Gaming | Yes | — |

| Keyboard | Home-row hold |
| --- | ---: |
| Corne-ish Zen v2 | 225 ms |
| YU-WC46 | 150 ms |

The YU receiver uses 30 ms for home-row tap macros. Its global tap-code delay is 10 ms. The Zen uses native ZMK hold-tap.

<details><summary>Mac</summary>

Both keyboards

```text
[  Esc  ] [Q/Esc ] [  W  ] [  E  ] [   R   ] [ T ]    [  Y  ] [   U   ] [  I  ] [  O  ] [  P   ] [-- ]
[Alt+Tab] [A/Ctrl] [S/Alt] [D/GUI] [F/Shift] [ G ]    [  H  ] [J/Shift] [K/GUI] [L/Alt] [;/Ctrl] [Fn ]
[  Num  ] [  Z   ] [  X  ] [  C  ] [   V   ] [ B ]    [  N  ] [   M   ] [  ,  ] [  .  ] [  /   ] [Sym]
                           [Shift] [ Space ] [Tab]    [Enter] [ Bksp  ] [Shift]
```

YU extra buttons (left upper/lower, right upper/lower) `[--] [--]    [Shift] [--]`

</details>

<details><summary>Windows</summary>

Corne-ish Zen v2

```text
[  Esc  ] [Q/Esc] [  W  ] [  E   ] [   R   ] [ T ]    [  Y  ] [   U   ] [  I   ] [  O  ] [  P  ] [-- ]
[Alt+Tab] [A/GUI] [S/Alt] [D/Ctrl] [F/Shift] [ G ]    [  H  ] [J/Shift] [K/Ctrl] [L/Alt] [;/GUI] [Fn ]
[  Num  ] [  Z  ] [  X  ] [  C   ] [   V   ] [ B ]    [  N  ] [   M   ] [  ,   ] [  .  ] [  /  ] [Sym]
                          [Shift ] [ Space ] [Tab]    [Enter] [ Bksp  ] [Shift ]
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
[Unpair] [BT 0] [BT 1] [BT 2 ] [BT 3 ] [  BT 4  ]    [ F1 ] [    F2    ] [ F3  ] [F4 ] [   F5   ] [Unpair all]
[Reset ] [BLE ] [Left] [Play ] [Right] [  Bri+  ]    [ F6 ] [    F7    ] [ F8  ] [F9 ] [  F10   ] [   ...    ]
[ Boot ] [USB ] [Vol-] [Mute ] [Vol+ ] [  Bri-  ]    [ -- ] [Ctrl+GUI+Q] [ F11 ] [F12] [tog:Game] [   Boot   ]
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

<!-- END GENERATED KEYMAPS -->

## Updating a map

Edit the Zen keymap or the saved Vial profile, then regenerate this README.

```sh
python3 scripts/update-keymaps.py
```

Commit the README with the mapping change. The build workflow checks that
both sources agree with the generated maps.
