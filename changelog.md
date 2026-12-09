Changes from chai chamee's clipHistory v12.1:

- added feedback with sound effects. Sounds come from an online trove of very old operating system sounds.
- added more list-management context menu items and hotkeys that are active when the history list has focus
- pinned items are now indicated with a unicode pushpin character
- incremental clipboard feature load added
- search now reports number of matches as they change
- manually release modifier keys before the paste action sends ctrl+v. Notepad++'s keyboard handler appeared to conflate the trigger gesture with the paste keystrokes, so that clipHistory would falsely report a completed paste. This happened when the incremental clipboard gesture was customized to include modifiers other than the Windows key and when an alt+p paste hotkey was experimentally implemented. Release of the modifier keys fixed it.
- now attempts to determine if focus in the target window can accept a paste action. Tests were developed against Word, Libre Office Writer, Notepad, Notepad++, Firefox, Chrome, Thunderbird, and File Explorer.