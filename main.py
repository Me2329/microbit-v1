# ==============================================================================
# MicroBIT OS v1.0 - Cleaned MakeCode Python Build
# Target: BBC micro:bit V2.0 | MakeCode Python
# ==============================================================================

# ------------------------------------------------------------------------------
# GLOBAL SYSTEM STATE & FLAGS
# ------------------------------------------------------------------------------
Root = 0
Arthur = 0
System_Booted = 0
Extension_Conflict = 0
Reflash_Required = 0
Bluetooth_Enabled = 0
Datalogger_Enabled = 0
Log_Counter = 0
Error_Count = 0
Uptime_Ticks = 0
Diagnostic_Mode = 0
Safe_Mode = 0
Last_Error_Code = 0
User_Session_Id = 1001
Easter_Egg_Unlocked = 0
Loop_Cycles = 0

# ------------------------------------------------------------------------------
# SOUND & TONE HELPERS
# ------------------------------------------------------------------------------
def Tone_Boot_Chime():
    music.play(music.string_playable("E F G A B C5 C5 C5 ", 200),
        music.PlaybackMode.UNTIL_DONE)

def Tone_Sound_Test():
    music.play(music.string_playable("C E B C5 F D A G ", 50),
        music.PlaybackMode.UNTIL_DONE)

def Tone_Login_Chime():
    music.play(music.string_playable("- E A G F - C5 - ", 200),
        music.PlaybackMode.UNTIL_DONE)

def Tone_Ready_Chime():
    music.play(music.string_playable("A B C5 A B C5 B A ", 200),
        music.PlaybackMode.UNTIL_DONE)

def Tone_Ack_Beep():
    music.play(music.tone_playable(587, music.beat(BeatFraction.EIGHTH)),
        music.PlaybackMode.UNTIL_DONE)

def Tone_Warn_Beep():
    music.play(music.tone_playable(262, music.beat(BeatFraction.QUARTER)),
        music.PlaybackMode.UNTIL_DONE)

def Tone_Error_Siren():
    music.play(music.create_sound_expression(WaveShape.SINE,
            5000,
            5000,
            255,
            255,
            5000,
            SoundExpressionEffect.NONE,
            InterpolationCurve.LINEAR),
        music.PlaybackMode.UNTIL_DONE)

def Tone_Static_Burst():
    music.play(music.create_sound_expression(WaveShape.NOISE,
            2955,
            276,
            255,
            255,
            2000,
            SoundExpressionEffect.NONE,
            InterpolationCurve.LINEAR),
        music.PlaybackMode.UNTIL_DONE)

def Tone_Halt_Alert():
    music.play(music.create_sound_expression(WaveShape.SINE,
            3500,
            1200,
            255,
            255,
            1200,
            SoundExpressionEffect.NONE,
            InterpolationCurve.LINEAR),
        music.PlaybackMode.UNTIL_DONE)

# ------------------------------------------------------------------------------
# LOGGING & SERIAL / EXTENSION HOOKS
# ------------------------------------------------------------------------------
def Record_Event(tag: str, detail: str):
    global Log_Counter
    Log_Counter += 1
    # Uncomment when datalogger is active:
    # datalogger.log(datalogger.create_cv("event", tag), datalogger.create_cv("detail", detail), datalogger.create_cv("count", Log_Counter))

def Broadcast_Serial_Line(line: str):
    # Uncomment when bluetooth is active:
    # bluetooth.uart_write_line(line)
    pass

def Init_Subsystems_v1():
    global Bluetooth_Enabled, Datalogger_Enabled
    Bluetooth_Enabled = 0
    Datalogger_Enabled = 0
    Record_Event("SUBSYS_INIT", "v1.0 flags checked")
    Broadcast_Serial_Line("[v1.0] Subsystems initialized")

# ------------------------------------------------------------------------------
# ERROR HANDLERS
# ------------------------------------------------------------------------------
def Show_Error_Screen(code: number, title: str, detail: str, fix_msg: str, icon, siren: bool):
    global Error_Count, Last_Error_Code
    Error_Count += 1
    Last_Error_Code = code
    Record_Event("ERR_" + str(code), detail)
    Broadcast_Serial_Line("ERR " + str(code) + ": " + detail)
    if siren:
        Tone_Error_Siren()
    else:
        Tone_Warn_Beep()
    basic.show_icon(icon)
    basic.show_string(title)
    basic.pause(500)
    basic.clear_screen()
    basic.show_string(detail)
    basic.pause(500)
    basic.clear_screen()
    basic.show_string(fix_msg)
    basic.pause(500)
    basic.clear_screen()

def Error_2_users_logged_in_at_the_same_time():
    Show_Error_Screen(
        101,
        "Error has been detected",
        "Error: 2 Users are logged in",
        "Please restart the MicroBIT and Log IN with only one user",
        IconNames.SAD,
        True
    )

def Error_Root_User_Login():
    global Error_Count, Last_Error_Code
    Error_Count += 1
    Last_Error_Code = 102
    Record_Event("ERR_102", "Root required for easter egg")
    Broadcast_Serial_Line("ERR 102: Root privilege required")
    Tone_Warn_Beep()
    basic.show_string("Please login as a Root user for this easter egg because it needs Root level acces ")

def User_system_glitched():
    Show_Error_Screen(
        103,
        "Error has been detected",
        "Error: The user system has glitched! No users found!",
        "Please restart or reset the MicroBIT",
        IconNames.SAD,
        True
    )

def Error_Virus():
    Show_Error_Screen(
        104,
        "Virus has been detected",
        "DATA may be irrecoverable",
        "Please Reset ur microbit to factory settings so u wont expose ur data or try restarting",
        IconNames.SAD,
        True
    )

def Error_Reflash_Required():
    global Error_Count, Last_Error_Code, Reflash_Required
    Error_Count += 1
    Last_Error_Code = 200
    Reflash_Required = 1
    Record_Event("ERR_200", "Reflash required .hex or web")
    Broadcast_Serial_Line("BOOT HALT 200: Reflash via .HEX or website required")
    Tone_Halt_Alert()
    basic.show_icon(IconNames.NO)
    basic.pause(500)
    basic.show_string("BOOT HALT: REFLASH REQUIRED")
    basic.pause(400)
    basic.show_string("FLASH .HEX OR VIA WEBSITE")
    basic.pause(400)
    while True:
        basic.show_leds("""
            # . . . #
            . # . # .
            . . # . .
            . # . # .
            # . . . #
            """)
        basic.pause(600)
        basic.clear_screen()
        basic.pause(300)

def Error_Memory_Low():
    global Error_Count, Last_Error_Code
    Error_Count += 1
    Last_Error_Code = 201
    Record_Event("ERR_201", "Low memory warning")
    Broadcast_Serial_Line("ERR 201: Low RAM/Flash threshold warning")
    Tone_Warn_Beep()
    basic.show_icon(IconNames.ASLEEP)
    basic.pause(400)
    basic.show_string("ERR 201: LOW MEM")
    basic.pause(400)
    basic.clear_screen()

def Error_Bluetooth_Link():
    global Error_Count, Last_Error_Code
    Error_Count += 1
    Last_Error_Code = 202
    Record_Event("ERR_202", "Bluetooth link fault")
    Broadcast_Serial_Line("ERR 202: Bluetooth UART/link unavailable")
    Tone_Warn_Beep()
    basic.show_icon(IconNames.CONFUSED)
    basic.pause(400)
    basic.show_string("ERR 202: BT LINK")
    basic.pause(400)
    basic.clear_screen()

def Error_Logger_Full():
    global Error_Count, Last_Error_Code
    Error_Count += 1
    Last_Error_Code = 203
    Record_Event("ERR_203", "Datalogger buffer full")
    Broadcast_Serial_Line("ERR 203: Datalogger storage full")
    Tone_Warn_Beep()
    basic.show_icon(IconNames.SKULL)
    basic.pause(400)
    basic.show_string("ERR 203: LOG FULL")
    basic.pause(400)
    basic.clear_screen()

def Error_Permission_Denied():
    global Error_Count, Last_Error_Code
    Error_Count += 1
    Last_Error_Code = 204
    Record_Event("ERR_204", "Permission denied")
    Broadcast_Serial_Line("ERR 204: Access denied for current user")
    Tone_Warn_Beep()
    basic.show_icon(IconNames.NO)
    basic.pause(400)
    basic.show_string("ERR 204: PERM DENIED")
    basic.pause(400)
    basic.clear_screen()

def Kernel_Panic_Dump():
    global Error_Count, Last_Error_Code
    Error_Count += 1
    Last_Error_Code = 999
    Record_Event("PANIC_999", "Kernel panic invoked")
    Broadcast_Serial_Line("KERNEL PANIC 999: Halting non-root/invalid state")
    Tone_Static_Burst()
    basic.show_icon(IconNames.SKULL)
    basic.show_string("KERNEL PANIC")
    basic.pause(500)
    basic.show_string("CODE 999")
    basic.pause(500)
    basic.clear_screen()

# ------------------------------------------------------------------------------
# USER & SYSTEM FUNCTIONS
# ------------------------------------------------------------------------------
def Root_Login():
    global Root, Arthur, User_Session_Id
    Root = 1
    Arthur = 0
    User_Session_Id += 1
    Record_Event("LOGIN_ROOT", "Switched to Root")
    Broadcast_Serial_Line("AUTH: User switched to ROOT")
    basic.show_string("Logging in")
    basic.clear_screen()
    basic.show_string("Logged In")
    basic.clear_screen()
    basic.show_string("User Root")
    basic.clear_screen()
    basic.show_string("Welcome to MicroBIT OS")
    basic.clear_screen()
    Tone_Login_Chime()

def Switch_To_Arthur():
    global Root, Arthur, User_Session_Id
    Root = 0
    Arthur = 1
    User_Session_Id += 1
    Record_Event("LOGIN_ARTHUR", "Switched to Arthur")
    Broadcast_Serial_Line("AUTH: User switched to Arthur")
    basic.show_string("Logging in")
    basic.clear_screen()
    basic.show_string("User Arthur")
    basic.clear_screen()
    Tone_Ack_Beep()

def System_Diagnostics():
    global Diagnostic_Mode
    Diagnostic_Mode = 1
    Record_Event("DIAG_RUN", "Diagnostics started")
    Broadcast_Serial_Line("DIAG: Temp, light, errors, user state")
    basic.show_string("DIAG")
    basic.pause(300)
    basic.show_string("T:" + str(input.temperature()) + "C")
    basic.pause(300)
    basic.show_string("L:" + str(input.light_level()))
    basic.pause(300)
    basic.show_string("E:" + str(Error_Count))
    basic.pause(300)
    if Root == 1:
        basic.show_string("U:ROOT")
    elif Arthur == 1:
        basic.show_string("U:ARTHUR")
    else:
        basic.show_string("U:NONE")
    basic.pause(300)
    basic.clear_screen()
    Diagnostic_Mode = 0

def Check_Extension_Guard():
    global Reflash_Required
    if Extension_Conflict == 1:
        Reflash_Required = 1
        Error_Reflash_Required()

# ------------------------------------------------------------------------------
# BOOLEAN CONDITION FUNCTIONS FOR `if`
# ------------------------------------------------------------------------------
def Is_Dual_User_Conflict():
    return Arthur == 1 and Root == 1

def Is_User_State_Invalid():
    return Arthur < 0 or Root < 0 or (Arthur == 0 and Root == 0)

def Is_Virus_Condition():
    return (Arthur + Root) >= 2 and Error_Count >= 3

def Is_Root_Active():
    return Root == 1

def Is_Arthur_Active():
    return Arthur == 1 and Root == 0

def Should_Run_Diagnostics():
    return input.logo_is_pressed()

def Should_Switch_Root():
    return input.button_is_pressed(Button.B)

def Should_Trigger_EasterEgg():
    return input.button_is_pressed(Button.AB)

# ------------------------------------------------------------------------------
# EASTER EGG
# ------------------------------------------------------------------------------
def EasterEgg():
    global Easter_Egg_Unlocked
    Easter_Egg_Unlocked = 1
    Record_Event("EASTER_EGG", "Root EasterEgg executed")
    Broadcast_Serial_Line("EASTER EGG: Root animation unlocked")
    basic.show_leds("""
        . # # # .
        # . . . #
        # # # # #
        # . . . #
        # . . . #
        """)
    basic.show_leds("""
        . # # # #
        # . . . .
        # . # # #
        # . . . #
        . # # # #
        """)
    basic.show_leds("""
        # # # # #
        # . . . .
        # # # # .
        # . . . .
        # # # # #
        """)
    basic.show_leds("""
        # . . . #
        # # . . #
        # . # . #
        # . . # #
        # . . . #
        """)
    basic.show_leds("""
        # # # # #
        . . # . .
        . . # . .
        . . # . .
        . . # . .
        """)
    basic.clear_screen()
    basic.pause(500)
    basic.show_leds("""
        # . . . #
        # . . . #
        # # # # #
        # . . . #
        # . . . #
        """)
    basic.show_leds("""
        # # # # #
        . . # . .
        . . # . .
        . . # . .
        # # # # #
        """)
    basic.show_leds("""
        # # # # #
        . . # . .
        . . # . .
        . . # . .
        # # # # #
        """)
    basic.show_leds("""
        # . . . .
        # . . . .
        # . . . .
        # . . . .
        # # # # #
        """)
    basic.show_leds("""
        # # # # #
        # . . . .
        # # # # .
        # . . . .
        # # # # #
        """)
    basic.show_leds("""
        # # # # .
        # . . . #
        # # # # .
        # . . # .
        # . . . #
        """)
    basic.clear_screen()
    basic.pause(500)
    basic.show_leds("""
        # # # # #
        # . . . .
        # # # # .
        # . . . .
        # . . . .
        """)
    basic.show_leds("""
        # # # # .
        # . . . #
        # # # # .
        # . . . #
        # # # # .
        """)
    basic.show_leds("""
        # # # # #
        . . # . .
        . . # . .
        . . # . .
        # # # # #
        """)
    basic.clear_screen()
    basic.pause(500)
    basic.show_leds("""
        . # # # .
        # . . . #
        # # # # #
        # . . . #
        # . . . #
        """)
    basic.show_leds("""
        # # # # #
        . . # . .
        . . # . .
        . . # . .
        . . # . .
        """)
    basic.clear_screen()
    basic.pause(500)
    basic.show_leds("""
        # # # # .
        # . . . #
        # . . . #
        # . . . #
        # # # # .
        """)
    basic.show_leds("""
        # . . . #
        # . . . #
        # . . . #
        # . . . #
        . # # # .
        """)
    basic.show_leds("""
        # # # # #
        . . # . .
        . . # . .
        . . # . .
        . . # . .
        """)
    basic.show_leds("""
        # . . . #
        . # . # .
        . . # . .
        . . # . .
        . . # . .
        """)
    basic.clear_screen()
    basic.pause(500)
    # Y
    basic.show_leds("""
        # # # . #
        . . # . #
        # # # # #
        # . # . .
        # . # # #
        """)
    basic.pause(400)
    basic.clear_screen()

# ------------------------------------------------------------------------------
# BOOT SEQUENCE
# ------------------------------------------------------------------------------
def Boot_Sequence():
    global Root, Arthur, System_Booted
    Root = 0
    Arthur = 0
    music.set_built_in_speaker_enabled(True)
    Tone_Boot_Chime()
    basic.show_string("Loading Kernel")
    basic.show_leds("""
        # # # # #
        # # # # #
        # # # # #
        # # # # #
        # # # # #
        """)
    basic.show_leds("""
        . . . . .
        . . . . .
        . . . . .
        . . . . .
        . . . . .
        """)
    basic.show_leds("""
        # # # # #
        # # # # #
        # # # # #
        # # # # #
        # # # # #
        """)
    basic.show_leds("""
        . . . . .
        . . . . .
        . . . . .
        . . . . .
        . . . . .
        """)
    basic.show_leds("""
        # # # # #
        # # # # #
        # # # # #
        # # # # #
        # # # # #
        """)
    basic.show_leds("""
        . . . . .
        . . . . .
        . . . . .
        . . . . .
        . . . . .
        """)
    basic.show_leds("""
        # # # # #
        # # # # #
        # # # # #
        # # # # #
        # # # # #
        """)
    basic.show_leds("""
        . . . . .
        . . . . .
        . . . . .
        . . . . .
        . . . . .
        """)
    Tone_Static_Burst()
    basic.show_string("101100110110")
    basic.clear_screen()
    basic.pause(500)
    basic.show_string("Kernel OK")
    basic.clear_screen()
    basic.pause(500)
    basic.show_string("Loading OS")
    basic.show_leds("""
        . # # # .
        # . . . #
        # . . . #
        # . . . #
        . . . . .
        """)
    basic.pause(500)
    basic.show_leds("""
        . # # # .
        # . . . .
        # . . . .
        # . . . .
        . # # # .
        """)
    basic.pause(500)
    basic.show_leds("""
        . . . . .
        # . . . #
        # . . . #
        # . . . #
        . # # # .
        """)
    basic.pause(500)
    basic.show_leds("""
        . # # # .
        . . . . #
        . . . . #
        . . . . #
        . # # # .
        """)
    basic.pause(500)
    basic.show_leds("""
        . # # # .
        # . . . #
        # . . . #
        # . . . #
        . . . . .
        """)
    basic.pause(500)
    basic.clear_screen()
    basic.show_string("OS OK")
    basic.pause(500)
    basic.clear_screen()
    basic.show_string("Checking Modules")
    basic.pause(500)
    basic.clear_screen()
    Init_Subsystems_v1()
    Check_Extension_Guard()
    basic.show_string("Testing Sound")
    Tone_Sound_Test()
    basic.pause(500)
    basic.clear_screen()
    basic.show_string("Sound Module OK")
    basic.pause(500)
    basic.clear_screen()
    basic.show_string("Testing LEDs")
    basic.show_leds("""
        . # . . #
        # # . . #
        . . . . .
        . . # # .
        . . . . .
        """)
    basic.show_leds("""
        . . . # .
        . # . # #
        . # . . .
        . . . . .
        # # . . .
        """)
    basic.show_leds("""
        # . . . .
        # . . # #
        . . . . .
        # # . . .
        . # . . .
        """)
    basic.show_leds("""
        # # . . .
        . . # . .
        . . # . .
        . . . # #
        . . . # .
        """)
    basic.show_leds("""
        # . . # .
        # # . # .
        # . # . #
        # . . . #
        . # # . .
        """)
    basic.show_leds("""
        . # . # #
        . . . # .
        # # . . .
        # . . # .
        . # # . .
        """)
    basic.show_leds("""
        . . # . #
        . # . . #
        # . . . #
        . # # . .
        # . . . #
        """)
    basic.show_leds("""
        # . # . #
        . . # # .
        . # . # .
        . # . . #
        . . . # .
        """)
    basic.show_leds("""
        # . . . #
        . # . # .
        . . # . .
        . # . # .
        # . . . #
        """)
    basic.show_leds("""
        . . # . #
        . # . . #
        # . # # .
        . # . . .
        . . . # .
        """)
    basic.pause(500)
    basic.clear_screen()
    basic.show_string("LEDs OK")
    basic.pause(500)
    basic.clear_screen()
    basic.show_string("Testing Buttons A, B")
    basic.pause(500)
    basic.clear_screen()
    basic.show_string("Testing connection of A, B")
    basic.pause(500)
    basic.clear_screen()
    basic.show_string("Buttons A, B OK")
    basic.pause(500)
    basic.clear_screen()
    basic.show_string("Testing compass module")
    basic.pause(500)
    basic.clear_screen()
    basic.show_arrow(ArrowNames.NORTH)
    basic.show_arrow(ArrowNames.EAST)
    basic.show_arrow(ArrowNames.NORTH_EAST)
    basic.show_arrow(ArrowNames.SOUTH_EAST)
    basic.show_arrow(ArrowNames.WEST)
    basic.show_arrow(ArrowNames.NORTH_WEST)
    basic.show_arrow(ArrowNames.SOUTH_WEST)
    basic.show_arrow(ArrowNames.SOUTH)
    basic.pause(500)
    basic.clear_screen()
    basic.show_string("Compass module OK")
    basic.pause(500)
    basic.clear_screen()
    basic.show_string("Testing bluetooth")
    basic.pause(500)
    basic.clear_screen()
    basic.show_string("Testing connection strength")
    basic.pause(500)
    basic.clear_screen()
    basic.show_string("Bluetooth OK")
    basic.pause(500)
    basic.clear_screen()
    basic.show_string("Modules OK")
    basic.pause(500)
    basic.clear_screen()
    basic.show_string("Welcome To MicroBIT Os v1.0")
    basic.pause(500)
    basic.clear_screen()
    basic.show_string("Based on linux")
    basic.pause(500)
    basic.clear_screen()
    basic.show_string("Loading List of Users")
    basic.pause(500)
    basic.clear_screen()
    basic.show_string("Logging in")
    basic.pause(500)
    basic.clear_screen()
    basic.show_string("U are logged in as Arthur now")
    basic.pause(500)
    basic.clear_screen()
    basic.show_string("Press B to switch to the ROOT user")
    basic.pause(500)
    basic.clear_screen()
    Tone_Ready_Chime()
    Arthur = 1
    Root = 0
    System_Booted = 1
    Record_Event("BOOT_COMPLETE", "Arthur logged in")
    Broadcast_Serial_Line("BOOT COMPLETE: MicroBIT OS v1.0 ready (user=Arthur)")

Boot_Sequence()

def on_forever():
    global Uptime_Ticks, Loop_Cycles
    Uptime_Ticks += 1
    Loop_Cycles += 1

    if Should_Switch_Root():
        if Is_Root_Active():
            Switch_To_Arthur()
        else:
            Root_Login()
        basic.pause(250)

    if Should_Trigger_EasterEgg():
        if Is_Root_Active():
            EasterEgg()
        else:
            Error_Root_User_Login()
        basic.pause(250)

    if Should_Run_Diagnostics():
        System_Diagnostics()
        basic.pause(250)

    if Is_Dual_User_Conflict():
        Error_2_users_logged_in_at_the_same_time()

    if Is_User_State_Invalid():
        User_system_glitched()

    if Is_Virus_Condition():
        Error_Virus()

    if input.button_is_pressed(Button.A) and not input.button_is_pressed(Button.B):
        if Is_Root_Active():
            basic.show_string("ROOT")
        elif Is_Arthur_Active():
            basic.show_string("ARTHUR")
        basic.clear_screen()
        basic.pause(200)

    if Loop_Cycles % 500 == 0:
        Record_Event("HEARTBEAT", "Alive cycle " + str(Loop_Cycles))
        Broadcast_Serial_Line("HEARTBEAT cycle=" + str(Loop_Cycles))

    if Is_Arthur_Active() or Is_Root_Active():
        basic.show_icon(IconNames.DIAMOND)

    basic.pause(50)

basic.forever(on_forever)