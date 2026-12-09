<div align="center">
  <img src="https://www.nvaccess.org/files/nvda/documentation/userGuide/images/nvda.ico" alt="NVDA Logo" width="120">
  
  # ClipHistory

<br>

Never lose what you copied — a fully accessible clipboard history manager for NVDA.
  
**author:** Neill Hadder with code adapted from chai chaimee<br>
**url:** [https://github.com/adlevision/ClipHistory](https://github.com/adlevision/ClipHistory)
</div>

## Introduction

ClipHistory automatically saves text copied to the clipboard into persistent storage. A dialog allows entries to be searched, pinned, named, edited, deleted, and reordered. It's more than your clipboard; capture any text content you want to save without the need to paste it into a document.

Hot Keys:

 - NVDA+h opens the clipboard history dialog.
 - Shift+Control+V loads the next history entry without opening the history dialog. A double-tap loads the prior entry.


Feedback for most actions is provided through sound effects. Sound files come from various 30+ year-old operating system sounds.

## The Clipboard History Dialog

- Focus immediately lands in the history list. Press enter to paste an entry.
-  A context menu provides the option to place entries on the clipboard without pasting, as well as additional list management features.
- Hotkeys listed in the context menu are active any time focus is in the list.
- Other dialog controls include a search field and a button that resets the incremental load feature back to the top entry.

## Chai Chaimee's underlying machinery

ClipHistory registers a hidden, invisible listener window with Windows itself, so it is notified the instant the system clipboard changes — there is no need to poll or check repeatedly. Each time new content is copied:

1. Windows sends a clipboard-changed notification to the add-on.
2. ClipHistory reads both the plain text (CF_UNICODETEXT) and, if present, the rich HTML fragment (CF_HTML) from the clipboard.
3. If the copied text is different from the last captured text, it is added to the top of your history.
4. If the text duplicates and existing entry, it is moved to top without duplication.

To avoid overload from applications that update the clipboard rapidly, captures are throttled so that clipboard changes fewer than 50 milliseconds apart are ignored.

The clipboard history is stored as a JSON file in your NVDA configuration folder, under a JotPlus subfolder. History is loaded in the background when NVDA starts (so startup is never delayed), and any items copied while that background load is still running are safely merged.

Saving is debounced: rather than writing to disk on every single change, ClipHistory waits briefly and bundles changes together, writing to a temporary file first and then swapping it into place. This protects your history file from becoming corrupted if NVDA is closed unexpectedly. On shutdown, ClipHistory always performs one final, immediate save so the very latest item is never lost.

The history holds up to 500 items. Once that limit is exceeded, ClipHistory automatically removes the oldest non-pinned items to make room for new ones — pinned items are always protected from this automatic cleanup.

## Limitations

Some actions that produce sound effects are not accompanied by Braille messages. Also, there is no localization to languages other than English.

No further development is planned for this fork, because my version of ClipHistory will be incorporated into a larger add-on (hence, the odd name of the folder where its settings are stored).
