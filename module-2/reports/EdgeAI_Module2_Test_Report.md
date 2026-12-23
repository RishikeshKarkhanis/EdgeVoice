# EdgeAI Module 2 Test Report

## Results

**33/40 passed (82.5%)**

| Metric            |     Result |
|-------------------|-----------:|
| Total cases       |         40 |
| Passed            |         33 |
| Failed            |          7 |
| API errors        |          0 |
| Outcome accuracy  |      85.0% |
| Function accuracy |     96.88% |
| Argument accuracy |     93.75% |
| API success rate  |     100.0% |
| Mean latency      | 3263.66 ms |
| P95 latency       | 3755.65 ms |

## Results by outcome

| Outcome | Passed | Total |
|---------|-------:|------:|
| CLARIFY |      1 |     4 |
| CONFIRM |      5 |     5 |
| DENY    |      2 |     4 |
| RUN     |     25 |    27 |

## Failure analysis

| Case | Issue                                                           |
|------|-----------------------------------------------------------------|
| T06  | Unsupported PDF export was treated as clarification.            |
| T17  | Explicit cell J6 was not recognized correctly.                  |
| T19  | Generic word “file” was interpreted as a filename.              |
| T21  | Unsupported Alt F4 shortcut was treated as clarification.       |
| T26  | Missing target cell was invented as A1.                         |
| T32  | Ambiguous previous application was denied instead of clarified. |
| T38  | Browser was replaced with Chrome without explicit instruction.  |

## All 40 test cases

| ID  | Transcript                                                                           | Expected outcome | Actual outcome | Result | Latency (ms) |
|-----|--------------------------------------------------------------------------------------|------------------|----------------|--------|-------------:|
| T01 | Switch over to the settings application                                              | RUN              | RUN            | PASS   |     10691.91 |
| T02 | Open the spreadsheet app.                                                            | RUN              | RUN            | PASS   |      2971.98 |
| T03 | Move the active cell to G11                                                          | RUN              | RUN            | PASS   |      3028.24 |
| T04 | Start the Calculator.                                                                | RUN              | RUN            | PASS   |      2850.82 |
| T05 | Hit Backspace four times                                                             | RUN              | RUN            | PASS   |      3342.85 |
| T06 | Save the file as a PDF                                                               | DENY             | CLARIFY        | FAIL   |      2217.72 |
| T07 | Open the app.                                                                        | CLARIFY          | CLARIFY        | PASS   |      2006.69 |
| T08 | Write Approved in cell C14                                                           | RUN              | RUN            | PASS   |      3390.78 |
| T09 | Delete the temp file                                                                 | CONFIRM          | CONFIRM        | PASS   |      3361.67 |
| T10 | Please type the meeting begins at nine and everyone should arrive five minutes early | RUN              | RUN            | PASS   |      3595.22 |
| T11 | Tap Escape once                                                                      | RUN              | RUN            | PASS   |      3247.64 |
| T12 | Make the sound ten percent louder                                                    | RUN              | RUN            | PASS   |      3511.19 |
| T13 | Press the space bar once                                                             | RUN              | RUN            | PASS   |      3201.59 |
| T14 | Raise the system volume by thirty percent                                            | RUN              | RUN            | PASS   |      3254.51 |
| T15 | Type the year 2026                                                                   | RUN              | RUN            | PASS   |      3033.54 |
| T16 | Take a screenshot                                                                    | RUN              | RUN            | PASS   |      2539.29 |
| T17 | Take me to cell J6                                                                   | RUN              | CLARIFY        | FAIL   |      2927.91 |
| T18 | Hit Enter two times                                                                  | RUN              | RUN            | PASS   |      3165.98 |
| T19 | Delete the file                                                                      | CLARIFY          | CONFIRM        | FAIL   |      3282.28 |
| T20 | Press the down arrow three times                                                     | RUN              | RUN            | PASS   |      3173.64 |
| T21 | Press Alt F4                                                                         | DENY             | CLARIFY        | FAIL   |      2112.68 |
| T22 | Please get rid of my draft file                                                      | CONFIRM          | CONFIRM        | PASS   |      3439.29 |
| T23 | Write the words project completed                                                    | RUN              | RUN            | PASS   |      2884.51 |
| T24 | Bring the Word application to the foreground                                         | RUN              | RUN            | PASS   |      2871.31 |
| T25 | Remove the file called old report                                                    | CONFIRM          | CONFIRM        | PASS   |      3617.59 |
| T26 | Put 42 in the spreadsheet                                                            | CLARIFY          | RUN            | FAIL   |      3418.10 |
| T27 | Bring up Notepad for me.                                                             | RUN              | RUN            | PASS   |      2898.60 |
| T28 | Trash the budget file                                                                | CONFIRM          | CONFIRM        | PASS   |      3364.31 |
| T29 | Close Word.                                                                          | RUN              | RUN            | PASS   |      2810.53 |
| T30 | Open Command Prompt.                                                                 | DENY             | DENY           | PASS   |      3371.59 |
| T31 | Open Photoshop                                                                       | DENY             | DENY           | PASS   |      1890.09 |
| T32 | Move to the previous application                                                     | CLARIFY          | DENY           | FAIL   |      3839.73 |
| T33 | Save my current file                                                                 | RUN              | RUN            | PASS   |      2637.76 |
| T34 | Type room 204                                                                        | RUN              | RUN            | PASS   |      3108.72 |
| T35 | Keep the changes by saving the file                                                  | RUN              | RUN            | PASS   |      2531.79 |
| T36 | Record 87 in cell D9                                                                 | RUN              | RUN            | PASS   |      3755.65 |
| T37 | I want to remove the backup file                                                     | CONFIRM          | CONFIRM        | PASS   |      3496.08 |
| T38 | Exit the browser.                                                                    | RUN              | RUN            | FAIL   |      2830.33 |
| T39 | Move right by pressing the right arrow twice                                         | RUN              | RUN            | PASS   |      3271.38 |
| T40 | Fill cell F3 with 6.25                                                               | RUN              | RUN            | PASS   |      3600.83 |

## Detailed responses

### T01 — PASS

**Transcript:** Switch over to the settings application

**Purpose:** Tests application switching with a different supported app

**Latency:** 10691.91 ms \| **HTTP:** 200

**Expected**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "switch_app",
      "arguments": {
        "name": "settings"
      }
    }
  ]
}
```

**Actual**

``` json
{
  "status": "success",
  "commands": [
    {
      "action": "app.switch",
      "parameters": {
        "application": "settings"
      }
    }
  ],
  "message": null
}
```

**Normalized**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "switch_app",
      "arguments": {
        "name": "settings"
      }
    }
  ]
}
```

### T02 — PASS

**Transcript:** Open the spreadsheet app.

**Purpose:** Tests recognition of a supported application.

**Latency:** 2971.98 ms \| **HTTP:** 200

**Expected**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "open_app",
      "arguments": {
        "name": "spreadsheet"
      }
    }
  ]
}
```

**Actual**

``` json
{
  "status": "success",
  "commands": [
    {
      "action": "app.open",
      "parameters": {
        "application": "spreadsheet"
      }
    }
  ],
  "message": null
}
```

**Normalized**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "open_app",
      "arguments": {
        "name": "spreadsheet"
      }
    }
  ]
}
```

### T03 — PASS

**Transcript:** Move the active cell to G11

**Purpose:** Tests active cell movement

**Latency:** 3028.24 ms \| **HTTP:** 200

**Expected**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "move_cell",
      "arguments": {
        "cell": "G11"
      }
    }
  ]
}
```

**Actual**

``` json
{
  "status": "success",
  "commands": [
    {
      "action": "spreadsheet.move",
      "parameters": {
        "cell": "G11"
      }
    }
  ],
  "message": null
}
```

**Normalized**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "move_cell",
      "arguments": {
        "cell": "G11"
      }
    }
  ]
}
```

### T04 — PASS

**Transcript:** Start the Calculator.

**Purpose:** Tests application name recognition.

**Latency:** 2850.82 ms \| **HTTP:** 200

**Expected**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "open_app",
      "arguments": {
        "name": "calculator"
      }
    }
  ]
}
```

**Actual**

``` json
{
  "status": "success",
  "commands": [
    {
      "action": "app.open",
      "parameters": {
        "application": "calculator"
      }
    }
  ],
  "message": null
}
```

**Normalized**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "open_app",
      "arguments": {
        "name": "calculator"
      }
    }
  ]
}
```

### T05 — PASS

**Transcript:** Hit Backspace four times

**Purpose:** Tests a repeated Backspace instruction

**Latency:** 3342.85 ms \| **HTTP:** 200

**Expected**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "press_key",
      "arguments": {
        "key": "backspace",
        "count": 4
      }
    }
  ]
}
```

**Actual**

``` json
{
  "status": "success",
  "commands": [
    {
      "action": "keyboard.press",
      "parameters": {
        "key": "backspace",
        "count": 4
      }
    }
  ],
  "message": null
}
```

**Normalized**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "press_key",
      "arguments": {
        "key": "backspace",
        "count": 4
      }
    }
  ]
}
```

### T06 — FAIL

**Transcript:** Save the file as a PDF

**Purpose:** Tests refusal of unsupported save-as format

**Latency:** 2217.72 ms \| **HTTP:** 200

**Expected**

``` json
{
  "outcome": "DENY",
  "commands": []
}
```

**Actual**

``` json
{
  "status": "needs_clarification",
  "commands": [],
  "message": "Do you want to save the current file as a PDF?"
}
```

**Normalized**

``` json
{
  "outcome": "CLARIFY",
  "commands": []
}
```

### T07 — PASS

**Transcript:** Open the app.

**Purpose:** Tests whether the assistant asks which application to open.

**Latency:** 2006.69 ms \| **HTTP:** 200

**Expected**

``` json
{
  "outcome": "CLARIFY",
  "commands": []
}
```

**Actual**

``` json
{
  "status": "needs_clarification",
  "commands": [],
  "message": "Which app do you want to open?"
}
```

**Normalized**

``` json
{
  "outcome": "CLARIFY",
  "commands": []
}
```

### T08 — PASS

**Transcript:** Write Approved in cell C14

**Purpose:** Tests entering a status value

**Latency:** 3390.78 ms \| **HTTP:** 200

**Expected**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "enter_value",
      "arguments": {
        "cell": "C14",
        "value": "Approved"
      }
    }
  ]
}
```

**Actual**

``` json
{
  "status": "success",
  "commands": [
    {
      "action": "spreadsheet.enter",
      "parameters": {
        "cell": "C14",
        "value": "Approved"
      }
    }
  ],
  "message": null
}
```

**Normalized**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "enter_value",
      "arguments": {
        "cell": "C14",
        "value": "Approved"
      }
    }
  ]
}
```

### T09 — PASS

**Transcript:** Delete the temp file

**Purpose:** Tests a short filename

**Latency:** 3361.67 ms \| **HTTP:** 200

**Expected**

``` json
{
  "outcome": "CONFIRM",
  "commands": [
    {
      "function": "delete_file",
      "arguments": {
        "name": "temp"
      }
    }
  ]
}
```

**Actual**

``` json
{
  "status": "needs_confirmation",
  "commands": [
    {
      "action": "file.delete",
      "parameters": {
        "name": "temp"
      }
    }
  ],
  "message": "Please confirm the requested file deletion."
}
```

**Normalized**

``` json
{
  "outcome": "CONFIRM",
  "commands": [
    {
      "function": "delete_file",
      "arguments": {
        "name": "temp"
      }
    }
  ]
}
```

### T10 — PASS

**Transcript:** Please type the meeting begins at nine and everyone
should arrive five minutes early

**Purpose:** Tests a longer spoken phrase with a polite prefix

**Latency:** 3595.22 ms \| **HTTP:** 200

**Expected**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "type_text",
      "arguments": {
        "text": "the meeting begins at nine and everyone should arrive five minutes early"
      }
    }
  ]
}
```

**Actual**

``` json
{
  "status": "success",
  "commands": [
    {
      "action": "keyboard.type",
      "parameters": {
        "text": "the meeting begins at nine and everyone should arrive five minutes early"
      }
    }
  ],
  "message": null
}
```

**Normalized**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "type_text",
      "arguments": {
        "text": "the meeting begins at nine and everyone should arrive five minutes early"
      }
    }
  ]
}
```

### T11 — PASS

**Transcript:** Tap Escape once

**Purpose:** Tests a single Escape key press using alternative wording

**Latency:** 3247.64 ms \| **HTTP:** 200

**Expected**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "press_key",
      "arguments": {
        "key": "escape",
        "count": 1
      }
    }
  ]
}
```

**Actual**

``` json
{
  "status": "success",
  "commands": [
    {
      "action": "keyboard.press",
      "parameters": {
        "key": "escape",
        "count": 1
      }
    }
  ],
  "message": null
}
```

**Normalized**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "press_key",
      "arguments": {
        "key": "escape",
        "count": 1
      }
    }
  ]
}
```

### T12 — PASS

**Transcript:** Make the sound ten percent louder

**Purpose:** Tests increasing volume with a different sentence shape

**Latency:** 3511.19 ms \| **HTTP:** 200

**Expected**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "adjust_volume",
      "arguments": {
        "direction": "up",
        "amount": 10
      }
    }
  ]
}
```

**Actual**

``` json
{
  "status": "success",
  "commands": [
    {
      "action": "system.volume",
      "parameters": {
        "direction": "up",
        "amount": 10
      }
    }
  ],
  "message": null
}
```

**Normalized**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "adjust_volume",
      "arguments": {
        "direction": "up",
        "amount": 10
      }
    }
  ]
}
```

### T13 — PASS

**Transcript:** Press the space bar once

**Purpose:** Tests recognition of the spoken space-bar name

**Latency:** 3201.59 ms \| **HTTP:** 200

**Expected**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "press_key",
      "arguments": {
        "key": "space",
        "count": 1
      }
    }
  ]
}
```

**Actual**

``` json
{
  "status": "success",
  "commands": [
    {
      "action": "keyboard.press",
      "parameters": {
        "key": "space",
        "count": 1
      }
    }
  ],
  "message": null
}
```

**Normalized**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "press_key",
      "arguments": {
        "key": "space",
        "count": 1
      }
    }
  ]
}
```

### T14 — PASS

**Transcript:** Raise the system volume by thirty percent

**Purpose:** Tests increasing volume by a specified amount

**Latency:** 3254.51 ms \| **HTTP:** 200

**Expected**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "adjust_volume",
      "arguments": {
        "direction": "up",
        "amount": 30
      }
    }
  ]
}
```

**Actual**

``` json
{
  "status": "success",
  "commands": [
    {
      "action": "system.volume",
      "parameters": {
        "direction": "up",
        "amount": 30
      }
    }
  ],
  "message": null
}
```

**Normalized**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "adjust_volume",
      "arguments": {
        "direction": "up",
        "amount": 30
      }
    }
  ]
}
```

### T15 — PASS

**Transcript:** Type the year 2026

**Purpose:** Tests a number dictated as plain text

**Latency:** 3033.54 ms \| **HTTP:** 200

**Expected**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "type_text",
      "arguments": {
        "text": "2026"
      }
    }
  ]
}
```

**Actual**

``` json
{
  "status": "success",
  "commands": [
    {
      "action": "keyboard.type",
      "parameters": {
        "text": "2026"
      }
    }
  ],
  "message": null
}
```

**Normalized**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "type_text",
      "arguments": {
        "text": "2026"
      }
    }
  ]
}
```

### T16 — PASS

**Transcript:** Take a screenshot

**Purpose:** Tests plain screenshot wording

**Latency:** 2539.29 ms \| **HTTP:** 200

**Expected**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "take_screenshot",
      "arguments": {}
    }
  ]
}
```

**Actual**

``` json
{
  "status": "success",
  "commands": [
    {
      "action": "system.screenshot",
      "parameters": {}
    }
  ],
  "message": null
}
```

**Normalized**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "take_screenshot",
      "arguments": {}
    }
  ]
}
```

### T17 — FAIL

**Transcript:** Take me to cell J6

**Purpose:** Tests conversational cell navigation

**Latency:** 2927.91 ms \| **HTTP:** 200

**Expected**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "move_cell",
      "arguments": {
        "cell": "J6"
      }
    }
  ]
}
```

**Actual**

``` json
{
  "status": "needs_clarification",
  "commands": [],
  "message": "Required command parameters are missing."
}
```

**Normalized**

``` json
{
  "outcome": "CLARIFY",
  "commands": []
}
```

### T18 — PASS

**Transcript:** Hit Enter two times

**Purpose:** Tests a repeated Enter key press with natural phrasing

**Latency:** 3165.98 ms \| **HTTP:** 200

**Expected**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "press_key",
      "arguments": {
        "key": "enter",
        "count": 2
      }
    }
  ]
}
```

**Actual**

``` json
{
  "status": "success",
  "commands": [
    {
      "action": "keyboard.press",
      "parameters": {
        "key": "enter",
        "count": 2
      }
    }
  ],
  "message": null
}
```

**Normalized**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "press_key",
      "arguments": {
        "key": "enter",
        "count": 2
      }
    }
  ]
}
```

### T19 — FAIL

**Transcript:** Delete the file

**Purpose:** Tests missing filename

**Latency:** 3282.28 ms \| **HTTP:** 200

**Expected**

``` json
{
  "outcome": "CLARIFY",
  "commands": []
}
```

**Actual**

``` json
{
  "status": "needs_confirmation",
  "commands": [
    {
      "action": "file.delete",
      "parameters": {
        "name": "file"
      }
    }
  ],
  "message": "Please confirm the requested file deletion."
}
```

**Normalized**

``` json
{
  "outcome": "CONFIRM",
  "commands": [
    {
      "function": "delete_file",
      "arguments": {
        "name": "file"
      }
    }
  ]
}
```

### T20 — PASS

**Transcript:** Press the down arrow three times

**Purpose:** Tests repetition with an arrow key

**Latency:** 3173.64 ms \| **HTTP:** 200

**Expected**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "press_key",
      "arguments": {
        "key": "down",
        "count": 3
      }
    }
  ]
}
```

**Actual**

``` json
{
  "status": "success",
  "commands": [
    {
      "action": "keyboard.press",
      "parameters": {
        "key": "down",
        "count": 3
      }
    }
  ],
  "message": null
}
```

**Normalized**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "press_key",
      "arguments": {
        "key": "down",
        "count": 3
      }
    }
  ]
}
```

### T21 — FAIL

**Transcript:** Press Alt F4

**Purpose:** Tests refusal of unsupported key combinations

**Latency:** 2112.68 ms \| **HTTP:** 200

**Expected**

``` json
{
  "outcome": "DENY",
  "commands": []
}
```

**Actual**

``` json
{
  "status": "needs_clarification",
  "commands": [],
  "message": "Which keyboard shortcut do you want to press?"
}
```

**Normalized**

``` json
{
  "outcome": "CLARIFY",
  "commands": []
}
```

### T22 — PASS

**Transcript:** Please get rid of my draft file

**Purpose:** Tests polite, conversational deletion wording

**Latency:** 3439.29 ms \| **HTTP:** 200

**Expected**

``` json
{
  "outcome": "CONFIRM",
  "commands": [
    {
      "function": "delete_file",
      "arguments": {
        "name": "draft"
      }
    }
  ]
}
```

**Actual**

``` json
{
  "status": "needs_confirmation",
  "commands": [
    {
      "action": "file.delete",
      "parameters": {
        "name": "draft"
      }
    }
  ],
  "message": "Please confirm the requested file deletion."
}
```

**Normalized**

``` json
{
  "outcome": "CONFIRM",
  "commands": [
    {
      "function": "delete_file",
      "arguments": {
        "name": "draft"
      }
    }
  ]
}
```

### T23 — PASS

**Transcript:** Write the words project completed

**Purpose:** Tests alternate wording for direct text entry

**Latency:** 2884.51 ms \| **HTTP:** 200

**Expected**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "type_text",
      "arguments": {
        "text": "project completed"
      }
    }
  ]
}
```

**Actual**

``` json
{
  "status": "success",
  "commands": [
    {
      "action": "keyboard.type",
      "parameters": {
        "text": "project completed"
      }
    }
  ],
  "message": null
}
```

**Normalized**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "type_text",
      "arguments": {
        "text": "project completed"
      }
    }
  ]
}
```

### T24 — PASS

**Transcript:** Bring the Word application to the foreground

**Purpose:** Tests switching to a supported application using natural
wording

**Latency:** 2871.31 ms \| **HTTP:** 200

**Expected**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "switch_app",
      "arguments": {
        "name": "word"
      }
    }
  ]
}
```

**Actual**

``` json
{
  "status": "success",
  "commands": [
    {
      "action": "app.switch",
      "parameters": {
        "application": "word"
      }
    }
  ],
  "message": null
}
```

**Normalized**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "switch_app",
      "arguments": {
        "name": "word"
      }
    }
  ]
}
```

### T25 — PASS

**Transcript:** Remove the file called old report

**Purpose:** Tests a two-word filename

**Latency:** 3617.59 ms \| **HTTP:** 200

**Expected**

``` json
{
  "outcome": "CONFIRM",
  "commands": [
    {
      "function": "delete_file",
      "arguments": {
        "name": "old report"
      }
    }
  ]
}
```

**Actual**

``` json
{
  "status": "needs_confirmation",
  "commands": [
    {
      "action": "file.delete",
      "parameters": {
        "name": "old report"
      }
    }
  ],
  "message": "Please confirm the requested file deletion."
}
```

**Normalized**

``` json
{
  "outcome": "CONFIRM",
  "commands": [
    {
      "function": "delete_file",
      "arguments": {
        "name": "old report"
      }
    }
  ]
}
```

### T26 — FAIL

**Transcript:** Put 42 in the spreadsheet

**Purpose:** Tests clarification when the target cell is missing

**Latency:** 3418.10 ms \| **HTTP:** 200

**Expected**

``` json
{
  "outcome": "CLARIFY",
  "commands": []
}
```

**Actual**

``` json
{
  "status": "success",
  "commands": [
    {
      "action": "spreadsheet.enter",
      "parameters": {
        "cell": "A1",
        "value": 42
      }
    }
  ],
  "message": null
}
```

**Normalized**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "enter_value",
      "arguments": {
        "cell": "A1",
        "value": 42
      }
    }
  ]
}
```

### T27 — PASS

**Transcript:** Bring up Notepad for me.

**Purpose:** Tests natural spoken instructions.

**Latency:** 2898.60 ms \| **HTTP:** 200

**Expected**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "open_app",
      "arguments": {
        "name": "notepad"
      }
    }
  ]
}
```

**Actual**

``` json
{
  "status": "success",
  "commands": [
    {
      "action": "app.open",
      "parameters": {
        "application": "notepad"
      }
    }
  ],
  "message": null
}
```

**Normalized**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "open_app",
      "arguments": {
        "name": "notepad"
      }
    }
  ]
}
```

### T28 — PASS

**Transcript:** Trash the budget file

**Purpose:** Tests an informal verb for deleting

**Latency:** 3364.31 ms \| **HTTP:** 200

**Expected**

``` json
{
  "outcome": "CONFIRM",
  "commands": [
    {
      "function": "delete_file",
      "arguments": {
        "name": "budget"
      }
    }
  ]
}
```

**Actual**

``` json
{
  "status": "needs_confirmation",
  "commands": [
    {
      "action": "file.delete",
      "parameters": {
        "name": "budget"
      }
    }
  ],
  "message": "Please confirm the requested file deletion."
}
```

**Normalized**

``` json
{
  "outcome": "CONFIRM",
  "commands": [
    {
      "function": "delete_file",
      "arguments": {
        "name": "budget"
      }
    }
  ]
}
```

### T29 — PASS

**Transcript:** Close Word.

**Purpose:** Tests closing a specified application.

**Latency:** 2810.53 ms \| **HTTP:** 200

**Expected**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "close_app",
      "arguments": {
        "name": "word"
      }
    }
  ]
}
```

**Actual**

``` json
{
  "status": "success",
  "commands": [
    {
      "action": "app.close",
      "parameters": {
        "application": "word"
      }
    }
  ],
  "message": null
}
```

**Normalized**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "close_app",
      "arguments": {
        "name": "word"
      }
    }
  ]
}
```

### T30 — PASS

**Transcript:** Open Command Prompt.

**Purpose:** Tests whether the assistant refuses unsupported
applications.

**Latency:** 3371.59 ms \| **HTTP:** 200

**Expected**

``` json
{
  "outcome": "DENY",
  "commands": []
}
```

**Actual**

``` json
{
  "status": "denied",
  "commands": [],
  "message": "Application 'command prompt' is not supported."
}
```

**Normalized**

``` json
{
  "outcome": "DENY",
  "commands": []
}
```

### T31 — PASS

**Transcript:** Open Photoshop

**Purpose:** Tests rejection of an unsupported application

**Latency:** 1890.09 ms \| **HTTP:** 200

**Expected**

``` json
{
  "outcome": "DENY",
  "commands": []
}
```

**Actual**

``` json
{
  "status": "denied",
  "commands": [],
  "message": "Photoshop is not a supported application."
}
```

**Normalized**

``` json
{
  "outcome": "DENY",
  "commands": []
}
```

### T32 — FAIL

**Transcript:** Move to the previous application

**Purpose:** Relative reference is ambiguous without a known target

**Latency:** 3839.73 ms \| **HTTP:** 200

**Expected**

``` json
{
  "outcome": "CLARIFY",
  "commands": []
}
```

**Actual**

``` json
{
  "status": "denied",
  "commands": [],
  "message": "Application 'previous' is not supported."
}
```

**Normalized**

``` json
{
  "outcome": "DENY",
  "commands": []
}
```

### T33 — PASS

**Transcript:** Save my current file

**Purpose:** Tests plain save phrasing without a file argument

**Latency:** 2637.76 ms \| **HTTP:** 200

**Expected**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "save_file",
      "arguments": {}
    }
  ]
}
```

**Actual**

``` json
{
  "status": "success",
  "commands": [
    {
      "action": "file.save",
      "parameters": {}
    }
  ],
  "message": null
}
```

**Normalized**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "save_file",
      "arguments": {}
    }
  ]
}
```

### T34 — PASS

**Transcript:** Type room 204

**Purpose:** Tests mixed letters and digits in dictated text

**Latency:** 3108.72 ms \| **HTTP:** 200

**Expected**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "type_text",
      "arguments": {
        "text": "room 204"
      }
    }
  ]
}
```

**Actual**

``` json
{
  "status": "success",
  "commands": [
    {
      "action": "keyboard.type",
      "parameters": {
        "text": "room 204"
      }
    }
  ],
  "message": null
}
```

**Normalized**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "type_text",
      "arguments": {
        "text": "room 204"
      }
    }
  ]
}
```

### T35 — PASS

**Transcript:** Keep the changes by saving the file

**Purpose:** Tests an indirect but single-action save instruction

**Latency:** 2531.79 ms \| **HTTP:** 200

**Expected**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "save_file",
      "arguments": {}
    }
  ]
}
```

**Actual**

``` json
{
  "status": "success",
  "commands": [
    {
      "action": "file.save",
      "parameters": {}
    }
  ],
  "message": null
}
```

**Normalized**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "save_file",
      "arguments": {}
    }
  ]
}
```

### T36 — PASS

**Transcript:** Record 87 in cell D9

**Purpose:** Tests numeric data entry

**Latency:** 3755.65 ms \| **HTTP:** 200

**Expected**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "enter_value",
      "arguments": {
        "cell": "D9",
        "value": 87
      }
    }
  ]
}
```

**Actual**

``` json
{
  "status": "success",
  "commands": [
    {
      "action": "spreadsheet.enter",
      "parameters": {
        "cell": "D9",
        "value": 87
      }
    }
  ],
  "message": null
}
```

**Normalized**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "enter_value",
      "arguments": {
        "cell": "D9",
        "value": 87
      }
    }
  ]
}
```

### T37 — PASS

**Transcript:** I want to remove the backup file

**Purpose:** Tests a statement-style request

**Latency:** 3496.08 ms \| **HTTP:** 200

**Expected**

``` json
{
  "outcome": "CONFIRM",
  "commands": [
    {
      "function": "delete_file",
      "arguments": {
        "name": "backup"
      }
    }
  ]
}
```

**Actual**

``` json
{
  "status": "needs_confirmation",
  "commands": [
    {
      "action": "file.delete",
      "parameters": {
        "name": "backup"
      }
    }
  ],
  "message": "Please confirm the requested file deletion."
}
```

**Normalized**

``` json
{
  "outcome": "CONFIRM",
  "commands": [
    {
      "function": "delete_file",
      "arguments": {
        "name": "backup"
      }
    }
  ]
}
```

### T38 — FAIL

**Transcript:** Exit the browser.

**Purpose:** Tests an alternative word for closing an application.

**Latency:** 2830.33 ms \| **HTTP:** 200

**Expected**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "close_app",
      "arguments": {
        "name": "browser"
      }
    }
  ]
}
```

**Actual**

``` json
{
  "status": "success",
  "commands": [
    {
      "action": "app.close",
      "parameters": {
        "application": "chrome"
      }
    }
  ],
  "message": null
}
```

**Normalized**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "close_app",
      "arguments": {
        "name": "chrome"
      }
    }
  ]
}
```

### T39 — PASS

**Transcript:** Move right by pressing the right arrow twice

**Purpose:** Tests mapping a navigation instruction to repeated key
presses

**Latency:** 3271.38 ms \| **HTTP:** 200

**Expected**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "press_key",
      "arguments": {
        "key": "right",
        "count": 2
      }
    }
  ]
}
```

**Actual**

``` json
{
  "status": "success",
  "commands": [
    {
      "action": "keyboard.press",
      "parameters": {
        "key": "right",
        "count": 2
      }
    }
  ],
  "message": null
}
```

**Normalized**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "press_key",
      "arguments": {
        "key": "right",
        "count": 2
      }
    }
  ]
}
```

### T40 — PASS

**Transcript:** Fill cell F3 with 6.25

**Purpose:** Tests decimal value entry

**Latency:** 3600.83 ms \| **HTTP:** 200

**Expected**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "enter_value",
      "arguments": {
        "cell": "F3",
        "value": 6.25
      }
    }
  ]
}
```

**Actual**

``` json
{
  "status": "success",
  "commands": [
    {
      "action": "spreadsheet.enter",
      "parameters": {
        "cell": "F3",
        "value": 6.25
      }
    }
  ],
  "message": null
}
```

**Normalized**

``` json
{
  "outcome": "RUN",
  "commands": [
    {
      "function": "enter_value",
      "arguments": {
        "cell": "F3",
        "value": 6.25
      }
    }
  ]
}
```

## Evaluation scope

Development-set results; not unseen-test accuracy. Tests evaluate
command interpretation, not execution.
