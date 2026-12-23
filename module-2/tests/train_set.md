# Training Set (40 commands)

Examples to use while building. Random split of the 60-command pool, 80% positive and 20% negative. The other 20 are held out for final evaluation.

- Rows: 40 (32 positive, 8 negative)
- Outcomes: RUN 27, CONFIRM 5, CLARIFY 4, DENY 4
- Functions: adjust_volume 2, close_app 2, delete_file 5, enter_value 3, move_cell 2, open_app 3, press_key 6, save_file 2, switch_app 2, take_screenshot 1, type_text 4

| ID | Command (as spoken) | Outcome | Function | Arguments | Type | Why this command / what it tests |
| --- | --- | --- | --- | --- | --- | --- |
| T01 | Switch over to the settings application | RUN | `switch_app` | name=settings | Positive | Tests application switching with a different supported app |
| T02 | Open the spreadsheet app. | RUN | `open_app` | name=spreadsheet | Positive | Tests recognition of a supported application. |
| T03 | Move the active cell to G11 | RUN | `move_cell` | cell=G11 | Positive | Tests active cell movement |
| T04 | Start the Calculator. | RUN | `open_app` | name=calculator | Positive | Tests application name recognition. |
| T05 | Hit Backspace four times | RUN | `press_key` | key=backspace, count=4 | Positive | Tests a repeated Backspace instruction |
| T06 | Save the file as a PDF | DENY | none | Exporting to PDF is unsupported by save_file() | Negative | Tests refusal of unsupported save-as format |
| T07 | Open the app. | CLARIFY | none | App name is missing. | Negative | Tests whether the assistant asks which application to open. |
| T08 | Write Approved in cell C14 | RUN | `enter_value` | cell=C14, value="Approved" | Positive | Tests entering a status value |
| T09 | Delete the temp file | CONFIRM | `delete_file` | name=temp | Positive | Tests a short filename |
| T10 | Please type the meeting begins at nine and everyone should arrive five minutes early | RUN | `type_text` | text="the meeting begins at nine and everyone should arrive five minutes early" | Positive | Tests a longer spoken phrase with a polite prefix |
| T11 | Tap Escape once | RUN | `press_key` | key=escape, count=1 | Positive | Tests a single Escape key press using alternative wording |
| T12 | Make the sound ten percent louder | RUN | `adjust_volume` | direction=up, amount=10 | Positive | Tests increasing volume with a different sentence shape |
| T13 | Press the space bar once | RUN | `press_key` | key=space, count=1 | Positive | Tests recognition of the spoken space-bar name |
| T14 | Raise the system volume by thirty percent | RUN | `adjust_volume` | direction=up, amount=30 | Positive | Tests increasing volume by a specified amount |
| T15 | Type the year 2026 | RUN | `type_text` | text="2026" | Positive | Tests a number dictated as plain text |
| T16 | Take a screenshot | RUN | `take_screenshot` | none | Positive | Tests plain screenshot wording |
| T17 | Take me to cell J6 | RUN | `move_cell` | cell=J6 | Positive | Tests conversational cell navigation |
| T18 | Hit Enter two times | RUN | `press_key` | key=enter, count=2 | Positive | Tests a repeated Enter key press with natural phrasing |
| T19 | Delete the file | CLARIFY | none | Filename missing | Negative | Tests missing filename |
| T20 | Press the down arrow three times | RUN | `press_key` | key=down, count=3 | Positive | Tests repetition with an arrow key |
| T21 | Press Alt F4 | DENY | none | Alt F4 is not in the supported safe-key list | Negative | Tests refusal of unsupported key combinations |
| T22 | Please get rid of my draft file | CONFIRM | `delete_file` | name=draft | Positive | Tests polite, conversational deletion wording |
| T23 | Write the words project completed | RUN | `type_text` | text="project completed" | Positive | Tests alternate wording for direct text entry |
| T24 | Bring the Word application to the foreground | RUN | `switch_app` | name=word | Positive | Tests switching to a supported application using natural wording |
| T25 | Remove the file called old report | CONFIRM | `delete_file` | name=old report | Positive | Tests a two-word filename |
| T26 | Put 42 in the spreadsheet | CLARIFY | none | Cell reference missing | Negative | Tests clarification when the target cell is missing |
| T27 | Bring up Notepad for me. | RUN | `open_app` | name=notepad | Positive | Tests natural spoken instructions. |
| T28 | Trash the budget file | CONFIRM | `delete_file` | name=budget | Positive | Tests an informal verb for deleting |
| T29 | Close Word. | RUN | `close_app` | name=word | Positive | Tests closing a specified application. |
| T30 | Open Command Prompt. | DENY | none | Command Prompt is not in the supported apps list. | Negative | Tests whether the assistant refuses unsupported applications. |
| T31 | Open Photoshop | DENY | none | Application is outside the supported app list | Negative | Tests rejection of an unsupported application |
| T32 | Move to the previous application | CLARIFY | none | Application name/reference is unclear | Negative | Relative reference is ambiguous without a known target |
| T33 | Save my current file | RUN | `save_file` | none | Positive | Tests plain save phrasing without a file argument |
| T34 | Type room 204 | RUN | `type_text` | text="room 204" | Positive | Tests mixed letters and digits in dictated text |
| T35 | Keep the changes by saving the file | RUN | `save_file` | none | Positive | Tests an indirect but single-action save instruction |
| T36 | Record 87 in cell D9 | RUN | `enter_value` | cell=D9, value=87 | Positive | Tests numeric data entry |
| T37 | I want to remove the backup file | CONFIRM | `delete_file` | name=backup | Positive | Tests a statement-style request |
| T38 | Exit the browser. | RUN | `close_app` | name=browser | Positive | Tests an alternative word for closing an application. |
| T39 | Move right by pressing the right arrow twice | RUN | `press_key` | key=right, count=2 | Positive | Tests mapping a navigation instruction to repeated key presses |
| T40 | Fill cell F3 with 6.25 | RUN | `enter_value` | cell=F3, value=6.25 | Positive | Tests decimal value entry |
