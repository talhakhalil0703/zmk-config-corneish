# Corne keyboard layouts

| Keyboard | Source | Install |
| --- | --- | --- |
| Corne-ish Zen v2 | [ZMK keymap](config/corneish_zen.keymap) | Download the left and right firmware from a successful **Build** workflow run and flash the matching image to each half. |
| YU-WC46 (W-CORNE) | [Vial profile](vial/yu-wc46.vil) | Connect the 2.4 GHz receiver, select W-CORNE in Vial, and save a backup. Then use **File → Load saved layout**. |

## Using the layout

- Hold the inner left thumb for Numbers or the inner right thumb for Symbols.
  Tap them for Tab or Enter. Tap the middle thumbs for Space and Backspace.
- Hold either bottom outside corner for Function. From Function, the left
  inner thumb sends Ctrl+Tab and the right inner thumb sends Caps Lock.
- Hold the left outside home-row key for Workspace or tap it for Alt+Tab.
  Hold Numbers and press the key just right of P to toggle Windows mode.
- On the Zen, hold Function and press the right outside home-row key to
  toggle Gaming. Hold Function and the slash position to reach Move window.
  On the YU, use the extra buttons shown under the maps.

## ASCII keymaps

`Tap/Hold` shows a dual-role key. `...` falls through to a lower layer and
`--` disables a position. `GUI` is Command on macOS and the Windows key on
Windows. `Alt` is Option on macOS. `tog:` toggles a layer and `to:` switches
to the named base layer.

<!-- BEGIN GENERATED KEYMAPS -->
<!-- Keymap sources SHA-256 e1c696802bf658761722fc8ec694e215e30c409fb8232471711ae6e22511648c -->

| Keyboard | Home-row hold | Tab/Numbers hold | Enter/Symbols hold |
| --- | ---: | ---: | ---: |
| Corne-ish Zen v2 | 225 ms | 125 ms | 95 ms |
| YU-WC46 | 150 ms | 125 ms | 95 ms |

The YU receiver uses 30 ms for home-row tap macros and 30 ms for the Enter macro. Its global tap-code delay is 10 ms. The Zen uses native ZMK hold-tap.

<details><summary>Mac</summary>

Both keyboards

```text
[    Esc     ] [Q/Esc ] [  W  ] [  E  ] [   R   ] [   T   ]    [    Y    ] [   U   ] [  I  ] [  O  ] [  P   ] [--]
[Alt+Tab/Work] [A/Ctrl] [S/Alt] [D/GUI] [F/Shift] [   G   ]    [    H    ] [J/Shift] [K/GUI] [L/Alt] [;/Ctrl] [--]
[     Fn     ] [  Z   ] [  X  ] [  C  ] [   V   ] [   B   ]    [    N    ] [   M   ] [  ,  ] [  .  ] [  /   ] [Fn]
                                [Shift] [ Space ] [Tab/Num]    [Enter/Sym] [ Bksp  ] [Shift]
```

YU extra buttons (left upper/lower, right upper/lower) `[Work] [Move]    [Shift] [tog:Game]`

</details>

<details><summary>Windows</summary>

Both keyboards

```text
[    Esc     ] [Q/Esc] [  W  ] [  E   ] [   R   ] [   T   ]    [    Y    ] [   U   ] [  I   ] [  O  ] [  P  ] [--]
[Alt+Tab/Work] [A/GUI] [S/Alt] [D/Ctrl] [F/Shift] [   G   ]    [    H    ] [J/Shift] [K/Ctrl] [L/Alt] [;/GUI] [--]
[     Fn     ] [  Z  ] [  X  ] [  C   ] [   V   ] [   B   ]    [    N    ] [   M   ] [  ,   ] [  .  ] [  /  ] [Fn]
                               [Shift ] [ Space ] [Tab/Num]    [Enter/Sym] [ Bksp  ] [Shift ]
```

YU extra buttons (left upper/lower, right upper/lower) `[Work] [Move]    [Shift] [tog:Game]`

</details>

<details><summary>Numbers</summary>

Both keyboards

```text
[...] [ 1 ] [ 2 ] [ 3 ] [ 4 ] [ 5 ]    [  Home   ] [ End ] [  PgUp  ] [  PgDn   ] [--] [tog:Win]
[...] [ 6 ] [ 7 ] [ 8 ] [ 9 ] [ 0 ]    [  Left   ] [Down ] [   Up   ] [  Right  ] [--] [  --   ]
[...] [...] [...] [...] [...] [ . ]    [Shift+Ins] [PrtSc] [Alt+Left] [Alt+Right] [--] [  ...  ]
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

Both keyboards

```text
[ ... ] [Q] [W] [  E  ] [ ... ] [...]    [...] [...] [...] [...] [...] [ ...  ]
[Shift] [A] [S] [  D  ] [  F  ] [...]    [...] [...] [...] [...] [...] [ ...  ]
[Ctrl ] [Z] [X] [  C  ] [ ... ] [...]    [...] [...] [...] [...] [...] [to:Mac]
                [Space] [Space] [...]    [...] [...] [...]
```

YU extra buttons (left upper/lower, right upper/lower) `[...] [...]    [...] [...]`

</details>

<details><summary>Workspace</summary>

Both keyboards

```text
[...] [Alt+1] [Alt+2] [Alt+3] [Alt+4] [Alt+5]    [...] [...] [...] [...] [...] [...]
[...] [Alt+6] [Alt+7] [Alt+8] [Alt+9] [Alt+0]    [...] [...] [...] [...] [...] [...]
[...] [ ... ] [ ... ] [ ... ] [ ... ] [ ... ]    [...] [...] [...] [...] [...] [...]
                      [ ... ] [ ... ] [ ... ]    [...] [...] [...]
```

YU extra buttons (left upper/lower, right upper/lower) `[...] [...]    [...] [...]`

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
