# Testing, step by step

Standard: [WCAG 2.2](https://www.w3.org/TR/WCAG22/), levels A and AA. For looking things up: the [quick reference](https://www.w3.org/WAI/WCAG22/quickref/). *Checked on 2027-01-01.*

## Keyboard

Click into the address bar, and then only use the keys.

| Key | Expected |
|---|---|
| Tab, Shift+Tab | To the next and the previous thing, in the order of reading |
| Enter | Follows links, presses buttons |
| Space | Presses buttons, sets check marks |
| Arrows | Inside menus, tabs, radio buttons |
| Escape | Closes dialogs and menus |

Ask at each stop:

1. Do I see where I am? (2.4.7) And is it not covered by a fixed bar? (2.4.11)
2. Is this a thing that I can use, or only decoration?
3. Did I skip something that the mouse can reach? (2.1.1)
4. Do I get away again? (2.1.2)

**Dialog:** opening moves the focus inside. Tab stays inside. Escape closes it. Afterwards the focus is on the button that opened it.

**After deleting a row:** the focus must not disappear. It goes to the next row or to a heading.

## Screen reader

| System | Program | Browser for it | Start |
|---|---|---|---|
| Windows | [NVDA](https://www.nvaccess.org/), free | Firefox or Chrome | Ctrl+Alt+N |
| Mac | VoiceOver, built in | Safari | Cmd+F5 |
| iPhone | VoiceOver | Safari | Settings, Accessibility |
| Android | TalkBack | Chrome | Settings, Accessibility |

Installing a program needs the yes of the owner of the computer. First steps with NVDA: H jumps to headings, B to buttons, F to form fields, Insert+F7 opens the list of links and headings.

Listen for:

- **Name, kind, state:** "Send, button". "Newsletter, check box, not checked".
- **Headings** give an overview of the page
- **Field:** label, required, error and help are read out
- **Changes:** "3 results", "Saved" are spoken, although the focus is somewhere else
- **Pictures:** description, or silence when they are decoration

Turn off the screen and try the task again. This is the most honest trial.

## Enlarging

1. Window 1,280 pixels wide, zoom 400 percent. This corresponds to a width of 320 pixels. Only one direction for scrolling. Tables and maps are an exception. (1.4.10)
2. Zoom 200 percent: text is not cut off. (1.4.4)
3. Larger line height and letter spacing: nothing overlaps. (1.4.12)

## Eyes

| What | At least | Rule |
|---|---|---|
| Normal text | 4.5 to 1 | 1.4.3 |
| Large text: from 24 px, or from about 18.7 px bold | 3 to 1 | 1.4.3 |
| Edges of fields, icons, state | 3 to 1 | 1.4.11 |

Also check: text on pictures, placeholder, visited links, dark mode, and the color while the mouse is on it. Inactive buttons are an exception, but often a riddle for everybody.

## What you note

`Page, state, step, expected, happened, who is affected, rule, level.` With the version of the browser and the screen reader. Without them, nobody can repeat it.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
