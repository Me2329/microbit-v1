# MicroBIT OS v1.0

A Linux-inspired mini operating system built in **MakeCode (Blocks & Python)** for the **BBC micro:bit V2.0**, featuring a multi-stage boot loader, hardware self-tests, user privilege management (`Arthur` vs. `Root`), system error codes, diagnostics, and an extension reflash-halt guard.

> Open this page at [https://me2329.github.io/microbit-v1/](https://me2329.github.io/microbit-v1/)

---

## Features

- **Linux-Style Boot Sequence:** Runs kernel initialization, binary stream animation, OS loading, and hardware checks for the speaker, 5×5 LED matrix, buttons (`A`/`B`), compass, and Bluetooth module.
- **User & Privilege System:**
  - **`Arthur` (Standard User):** Default user upon boot completion.
  - **`Root` (Administrator):** Elevated user account required to unlock restricted actions and the hidden Easter egg.
- **Boot Reflash Guard (`ERR 200`):** Halts boot if an incompatible extension configuration is detected, prompting a reflash via `.hex` file or the MakeCode web editor.
- **System Error Handling:** Dedicated audio-visual alerts and error codes for invalid user states, dual-login conflicts, low memory, Bluetooth link faults, datalogger capacity, permission denials, and virus/panic conditions.
- **Live Hardware Diagnostics:** Displays temperature (`°C`), ambient light level, cumulative error count, and active user session directly on the LED matrix.
- **Extension Ready (`datalogger` & `bluetooth`):** Includes event logging and serial broadcast hooks designed for micro:bit V2 flash logging and Bluetooth UART communication.

---

## Controls

| Input | Action |
| :--- | :--- |
| **Button `A`** | Display the currently logged-in user (`ARTHUR` or `ROOT`) |
| **Button `B`** | Toggle between `Arthur` and `Root` user accounts |
| **Buttons `A + B`** | Launch the secret LED Easter egg (`Root` access required) |
| **Touch Logo (V2)** | Run live `System_Diagnostics()` (Temp, Light, Errors, User) |

---

## Error Codes Reference

| Code | Function | Trigger / Meaning |
| :--- | :--- | :--- |
| **101** | `Error_2_users_logged_in_at_the_same_time()` | Both `Arthur` and `Root` are active simultaneously |
| **102** | `Error_Root_User_Login()` | Attempted to run the Easter egg without `Root` privileges |
| **103** | `User_system_glitched()` | Invalid user state (no active user or negative flag) |
| **104** | `Error_Virus()` | Critical conflict threshold reached |
| **200** | `Error_Reflash_Required()` | Boot halt: reflash `.hex` or update via website |
| **201** | `Error_Memory_Low()` | Low RAM/Flash threshold warning |
| **202** | `Error_Bluetooth_Link()` | Bluetooth UART/link unavailable |
| **203** | `Error_Logger_Full()` | Datalogger flash storage full |
| **204** | `Error_Permission_Denied()` | Action blocked for current privilege level |
| **999** | `Kernel_Panic_Dump()` | Unrecoverable system state halt |

---

## Hardware Requirements

- **BBC micro:bit V2.0** (required for built-in speaker, touch logo, and `datalogger` flash storage support).
- **BBC micro:bit v1.0 with external modules** (for using the BBC micro:bit v1.0 u need external modules such as for bluetooth, built-in speaker, etc)
---

## Use as Extension

This repository can be added as an **extension** in MakeCode.

- open [https://makecode.microbit.org/](https://makecode.microbit.org/)
- click on **New Project**
- click on **Extensions** under the gearwheel menu
- search for **https://github.com/me2329/microbit-v1** and import

## Edit this project

To edit this repository in MakeCode.

- open [https://makecode.microbit.org/](https://makecode.microbit.org/)
- click on **Import** then click on **Import URL**
- paste **https://github.com/me2329/microbit-v1** and click import

#### Metadata (used for search, rendering)

- for PXT/microbit
<script src="https://makecode.com/gh-pages-embed.js"></script><script>makeCodeRender("{{ site.makecode.home_url }}", "{{ site.github.owner_name }}/{{ site.github.repository_name }}");</script>