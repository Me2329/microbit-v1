//  ==============================================================================
//  MicroBIT OS v1.0 - Cleaned MakeCode Python Build
//  Target: BBC micro:bit V2.0 | MakeCode Python
//  ==============================================================================
//  ------------------------------------------------------------------------------
//  GLOBAL SYSTEM STATE & FLAGS
//  ------------------------------------------------------------------------------
let Root = 0
let Arthur = 0
let System_Booted = 0
let Extension_Conflict = 0
let Reflash_Required = 0
let Bluetooth_Enabled = 0
let Datalogger_Enabled = 0
let Log_Counter = 0
let Error_Count = 0
let Uptime_Ticks = 0
let Diagnostic_Mode = 0
let Safe_Mode = 0
let Last_Error_Code = 0
let User_Session_Id = 1001
let Easter_Egg_Unlocked = 0
let Loop_Cycles = 0
//  ------------------------------------------------------------------------------
//  SOUND & TONE HELPERS
//  ------------------------------------------------------------------------------
function Tone_Boot_Chime() {
    music.play(music.stringPlayable("E F G A B C5 C5 C5 ", 200), music.PlaybackMode.UntilDone)
}

function Tone_Sound_Test() {
    music.play(music.stringPlayable("C E B C5 F D A G ", 50), music.PlaybackMode.UntilDone)
}

function Tone_Login_Chime() {
    music.play(music.stringPlayable("- E A G F - C5 - ", 200), music.PlaybackMode.UntilDone)
}

function Tone_Ready_Chime() {
    music.play(music.stringPlayable("A B C5 A B C5 B A ", 200), music.PlaybackMode.UntilDone)
}

function Tone_Ack_Beep() {
    music.play(music.tonePlayable(587, music.beat(BeatFraction.Eighth)), music.PlaybackMode.UntilDone)
}

function Tone_Warn_Beep() {
    music.play(music.tonePlayable(262, music.beat(BeatFraction.Quarter)), music.PlaybackMode.UntilDone)
}

function Tone_Error_Siren() {
    music.play(music.createSoundExpression(WaveShape.Sine, 5000, 5000, 255, 255, 5000, SoundExpressionEffect.None, InterpolationCurve.Linear), music.PlaybackMode.UntilDone)
}

function Tone_Static_Burst() {
    music.play(music.createSoundExpression(WaveShape.Noise, 2955, 276, 255, 255, 2000, SoundExpressionEffect.None, InterpolationCurve.Linear), music.PlaybackMode.UntilDone)
}

function Tone_Halt_Alert() {
    music.play(music.createSoundExpression(WaveShape.Sine, 3500, 1200, 255, 255, 1200, SoundExpressionEffect.None, InterpolationCurve.Linear), music.PlaybackMode.UntilDone)
}

//  ------------------------------------------------------------------------------
//  LOGGING & SERIAL / EXTENSION HOOKS
//  ------------------------------------------------------------------------------
function Record_Event(tag: string, detail: string) {
    
    Log_Counter += 1
}

//  Uncomment when datalogger is active:
//  datalogger.log(datalogger.create_cv("event", tag), datalogger.create_cv("detail", detail), datalogger.create_cv("count", Log_Counter))
function Broadcast_Serial_Line(line: string) {
    //  Uncomment when bluetooth is active:
    //  bluetooth.uart_write_line(line)
    
}

function Init_Subsystems_v1() {
    
    Bluetooth_Enabled = 0
    Datalogger_Enabled = 0
    Record_Event("SUBSYS_INIT", "v1.0 flags checked")
    Broadcast_Serial_Line("[v1.0] Subsystems initialized")
}

//  ------------------------------------------------------------------------------
//  ERROR HANDLERS
//  ------------------------------------------------------------------------------
function Show_Error_Screen(code: number, title: string, detail: string, fix_msg: string, icon: number, siren: boolean) {
    
    Error_Count += 1
    Last_Error_Code = code
    Record_Event("ERR_" + ("" + code), detail)
    Broadcast_Serial_Line("ERR " + ("" + code) + ": " + detail)
    if (siren) {
        Tone_Error_Siren()
    } else {
        Tone_Warn_Beep()
    }
    
    basic.showIcon(icon)
    basic.showString(title)
    basic.pause(500)
    basic.clearScreen()
    basic.showString(detail)
    basic.pause(500)
    basic.clearScreen()
    basic.showString(fix_msg)
    basic.pause(500)
    basic.clearScreen()
}

function Error_2_users_logged_in_at_the_same_time() {
    Show_Error_Screen(101, "Error has been detected", "Error: 2 Users are logged in", "Please restart the MicroBIT and Log IN with only one user", IconNames.Sad, true)
}

function Error_Root_User_Login() {
    
    Error_Count += 1
    Last_Error_Code = 102
    Record_Event("ERR_102", "Root required for easter egg")
    Broadcast_Serial_Line("ERR 102: Root privilege required")
    Tone_Warn_Beep()
    basic.showString("Please login as a Root user for this easter egg because it needs Root level acces ")
}

function User_system_glitched() {
    Show_Error_Screen(103, "Error has been detected", "Error: The user system has glitched! No users found!", "Please restart or reset the MicroBIT", IconNames.Sad, true)
}

function Error_Virus() {
    Show_Error_Screen(104, "Virus has been detected", "DATA may be irrecoverable", "Please Reset ur microbit to factory settings so u wont expose ur data or try restarting", IconNames.Sad, true)
}

function Error_Reflash_Required() {
    
    Error_Count += 1
    Last_Error_Code = 200
    Reflash_Required = 1
    Record_Event("ERR_200", "Reflash required .hex or web")
    Broadcast_Serial_Line("BOOT HALT 200: Reflash via .HEX or website required")
    Tone_Halt_Alert()
    basic.showIcon(IconNames.No)
    basic.pause(500)
    basic.showString("BOOT HALT: REFLASH REQUIRED")
    basic.pause(400)
    basic.showString("FLASH .HEX OR VIA WEBSITE")
    basic.pause(400)
    while (true) {
        basic.showLeds(`
            # . . . #
            . # . # .
            . . # . .
            . # . # .
            # . . . #
            `)
        basic.pause(600)
        basic.clearScreen()
        basic.pause(300)
    }
}

function Error_Memory_Low() {
    
    Error_Count += 1
    Last_Error_Code = 201
    Record_Event("ERR_201", "Low memory warning")
    Broadcast_Serial_Line("ERR 201: Low RAM/Flash threshold warning")
    Tone_Warn_Beep()
    basic.showIcon(IconNames.Asleep)
    basic.pause(400)
    basic.showString("ERR 201: LOW MEM")
    basic.pause(400)
    basic.clearScreen()
}

function Error_Bluetooth_Link() {
    
    Error_Count += 1
    Last_Error_Code = 202
    Record_Event("ERR_202", "Bluetooth link fault")
    Broadcast_Serial_Line("ERR 202: Bluetooth UART/link unavailable")
    Tone_Warn_Beep()
    basic.showIcon(IconNames.Confused)
    basic.pause(400)
    basic.showString("ERR 202: BT LINK")
    basic.pause(400)
    basic.clearScreen()
}

function Error_Logger_Full() {
    
    Error_Count += 1
    Last_Error_Code = 203
    Record_Event("ERR_203", "Datalogger buffer full")
    Broadcast_Serial_Line("ERR 203: Datalogger storage full")
    Tone_Warn_Beep()
    basic.showIcon(IconNames.Skull)
    basic.pause(400)
    basic.showString("ERR 203: LOG FULL")
    basic.pause(400)
    basic.clearScreen()
}

function Error_Permission_Denied() {
    
    Error_Count += 1
    Last_Error_Code = 204
    Record_Event("ERR_204", "Permission denied")
    Broadcast_Serial_Line("ERR 204: Access denied for current user")
    Tone_Warn_Beep()
    basic.showIcon(IconNames.No)
    basic.pause(400)
    basic.showString("ERR 204: PERM DENIED")
    basic.pause(400)
    basic.clearScreen()
}

function Kernel_Panic_Dump() {
    
    Error_Count += 1
    Last_Error_Code = 999
    Record_Event("PANIC_999", "Kernel panic invoked")
    Broadcast_Serial_Line("KERNEL PANIC 999: Halting non-root/invalid state")
    Tone_Static_Burst()
    basic.showIcon(IconNames.Skull)
    basic.showString("KERNEL PANIC")
    basic.pause(500)
    basic.showString("CODE 999")
    basic.pause(500)
    basic.clearScreen()
}

//  ------------------------------------------------------------------------------
//  USER & SYSTEM FUNCTIONS
//  ------------------------------------------------------------------------------
function Root_Login() {
    
    Root = 1
    Arthur = 0
    User_Session_Id += 1
    Record_Event("LOGIN_ROOT", "Switched to Root")
    Broadcast_Serial_Line("AUTH: User switched to ROOT")
    basic.showString("Logging in")
    basic.clearScreen()
    basic.showString("Logged In")
    basic.clearScreen()
    basic.showString("User Root")
    basic.clearScreen()
    basic.showString("Welcome to MicroBIT OS")
    basic.clearScreen()
    Tone_Login_Chime()
}

function Switch_To_Arthur() {
    
    Root = 0
    Arthur = 1
    User_Session_Id += 1
    Record_Event("LOGIN_ARTHUR", "Switched to Arthur")
    Broadcast_Serial_Line("AUTH: User switched to Arthur")
    basic.showString("Logging in")
    basic.clearScreen()
    basic.showString("User Arthur")
    basic.clearScreen()
    Tone_Ack_Beep()
}

function System_Diagnostics() {
    
    Diagnostic_Mode = 1
    Record_Event("DIAG_RUN", "Diagnostics started")
    Broadcast_Serial_Line("DIAG: Temp, light, errors, user state")
    basic.showString("DIAG")
    basic.pause(300)
    basic.showString("T:" + ("" + input.temperature()) + "C")
    basic.pause(300)
    basic.showString("L:" + ("" + input.lightLevel()))
    basic.pause(300)
    basic.showString("E:" + ("" + Error_Count))
    basic.pause(300)
    if (Root == 1) {
        basic.showString("U:ROOT")
    } else if (Arthur == 1) {
        basic.showString("U:ARTHUR")
    } else {
        basic.showString("U:NONE")
    }
    
    basic.pause(300)
    basic.clearScreen()
    Diagnostic_Mode = 0
}

function Check_Extension_Guard() {
    
    if (Extension_Conflict == 1) {
        Reflash_Required = 1
        Error_Reflash_Required()
    }
    
}

//  ------------------------------------------------------------------------------
//  BOOLEAN CONDITION FUNCTIONS FOR `if`
//  ------------------------------------------------------------------------------
function Is_Dual_User_Conflict() {
    return Arthur == 1 && Root == 1
}

function Is_User_State_Invalid() {
    return Arthur < 0 || Root < 0 || Arthur == 0 && Root == 0
}

function Is_Virus_Condition() {
    return Arthur + Root >= 2 && Error_Count >= 3
}

function Is_Root_Active() {
    return Root == 1
}

function Is_Arthur_Active() {
    return Arthur == 1 && Root == 0
}

function Should_Run_Diagnostics(): boolean {
    return input.logoIsPressed()
}

function Should_Switch_Root(): boolean {
    return input.buttonIsPressed(Button.B)
}

function Should_Trigger_EasterEgg(): boolean {
    return input.buttonIsPressed(Button.AB)
}

//  ------------------------------------------------------------------------------
//  EASTER EGG
//  ------------------------------------------------------------------------------
function EasterEgg() {
    
    Easter_Egg_Unlocked = 1
    Record_Event("EASTER_EGG", "Root EasterEgg executed")
    Broadcast_Serial_Line("EASTER EGG: Root animation unlocked")
    basic.showLeds(`
        . # # # .
        # . . . #
        # # # # #
        # . . . #
        # . . . #
        `)
    basic.showLeds(`
        . # # # #
        # . . . .
        # . # # #
        # . . . #
        . # # # #
        `)
    basic.showLeds(`
        # # # # #
        # . . . .
        # # # # .
        # . . . .
        # # # # #
        `)
    basic.showLeds(`
        # . . . #
        # # . . #
        # . # . #
        # . . # #
        # . . . #
        `)
    basic.showLeds(`
        # # # # #
        . . # . .
        . . # . .
        . . # . .
        . . # . .
        `)
    basic.clearScreen()
    basic.pause(500)
    basic.showLeds(`
        # . . . #
        # . . . #
        # # # # #
        # . . . #
        # . . . #
        `)
    basic.showLeds(`
        # # # # #
        . . # . .
        . . # . .
        . . # . .
        # # # # #
        `)
    basic.showLeds(`
        # # # # #
        . . # . .
        . . # . .
        . . # . .
        # # # # #
        `)
    basic.showLeds(`
        # . . . .
        # . . . .
        # . . . .
        # . . . .
        # # # # #
        `)
    basic.showLeds(`
        # # # # #
        # . . . .
        # # # # .
        # . . . .
        # # # # #
        `)
    basic.showLeds(`
        # # # # .
        # . . . #
        # # # # .
        # . . # .
        # . . . #
        `)
    basic.clearScreen()
    basic.pause(500)
    basic.showLeds(`
        # # # # #
        # . . . .
        # # # # .
        # . . . .
        # . . . .
        `)
    basic.showLeds(`
        # # # # .
        # . . . #
        # # # # .
        # . . . #
        # # # # .
        `)
    basic.showLeds(`
        # # # # #
        . . # . .
        . . # . .
        . . # . .
        # # # # #
        `)
    basic.clearScreen()
    basic.pause(500)
    basic.showLeds(`
        . # # # .
        # . . . #
        # # # # #
        # . . . #
        # . . . #
        `)
    basic.showLeds(`
        # # # # #
        . . # . .
        . . # . .
        . . # . .
        . . # . .
        `)
    basic.clearScreen()
    basic.pause(500)
    basic.showLeds(`
        # # # # .
        # . . . #
        # . . . #
        # . . . #
        # # # # .
        `)
    basic.showLeds(`
        # . . . #
        # . . . #
        # . . . #
        # . . . #
        . # # # .
        `)
    basic.showLeds(`
        # # # # #
        . . # . .
        . . # . .
        . . # . .
        . . # . .
        `)
    basic.showLeds(`
        # . . . #
        . # . # .
        . . # . .
        . . # . .
        . . # . .
        `)
    basic.clearScreen()
    basic.pause(500)
    //  Y
    basic.showLeds(`
        # # # . #
        . . # . #
        # # # # #
        # . # . .
        # . # # #
        `)
    basic.pause(400)
    basic.clearScreen()
}

//  ------------------------------------------------------------------------------
//  BOOT SEQUENCE
//  ------------------------------------------------------------------------------
function Boot_Sequence() {
    
    Root = 0
    Arthur = 0
    music.setBuiltInSpeakerEnabled(true)
    Tone_Boot_Chime()
    basic.showString("Loading Kernel")
    basic.showLeds(`
        # # # # #
        # # # # #
        # # # # #
        # # # # #
        # # # # #
        `)
    basic.showLeds(`
        . . . . .
        . . . . .
        . . . . .
        . . . . .
        . . . . .
        `)
    basic.showLeds(`
        # # # # #
        # # # # #
        # # # # #
        # # # # #
        # # # # #
        `)
    basic.showLeds(`
        . . . . .
        . . . . .
        . . . . .
        . . . . .
        . . . . .
        `)
    basic.showLeds(`
        # # # # #
        # # # # #
        # # # # #
        # # # # #
        # # # # #
        `)
    basic.showLeds(`
        . . . . .
        . . . . .
        . . . . .
        . . . . .
        . . . . .
        `)
    basic.showLeds(`
        # # # # #
        # # # # #
        # # # # #
        # # # # #
        # # # # #
        `)
    basic.showLeds(`
        . . . . .
        . . . . .
        . . . . .
        . . . . .
        . . . . .
        `)
    Tone_Static_Burst()
    basic.showString("101100110110")
    basic.clearScreen()
    basic.pause(500)
    basic.showString("Kernel OK")
    basic.clearScreen()
    basic.pause(500)
    basic.showString("Loading OS")
    basic.showLeds(`
        . # # # .
        # . . . #
        # . . . #
        # . . . #
        . . . . .
        `)
    basic.pause(500)
    basic.showLeds(`
        . # # # .
        # . . . .
        # . . . .
        # . . . .
        . # # # .
        `)
    basic.pause(500)
    basic.showLeds(`
        . . . . .
        # . . . #
        # . . . #
        # . . . #
        . # # # .
        `)
    basic.pause(500)
    basic.showLeds(`
        . # # # .
        . . . . #
        . . . . #
        . . . . #
        . # # # .
        `)
    basic.pause(500)
    basic.showLeds(`
        . # # # .
        # . . . #
        # . . . #
        # . . . #
        . . . . .
        `)
    basic.pause(500)
    basic.clearScreen()
    basic.showString("OS OK")
    basic.pause(500)
    basic.clearScreen()
    basic.showString("Checking Modules")
    basic.pause(500)
    basic.clearScreen()
    Init_Subsystems_v1()
    Check_Extension_Guard()
    basic.showString("Testing Sound")
    Tone_Sound_Test()
    basic.pause(500)
    basic.clearScreen()
    basic.showString("Sound Module OK")
    basic.pause(500)
    basic.clearScreen()
    basic.showString("Testing LEDs")
    basic.showLeds(`
        . # . . #
        # # . . #
        . . . . .
        . . # # .
        . . . . .
        `)
    basic.showLeds(`
        . . . # .
        . # . # #
        . # . . .
        . . . . .
        # # . . .
        `)
    basic.showLeds(`
        # . . . .
        # . . # #
        . . . . .
        # # . . .
        . # . . .
        `)
    basic.showLeds(`
        # # . . .
        . . # . .
        . . # . .
        . . . # #
        . . . # .
        `)
    basic.showLeds(`
        # . . # .
        # # . # .
        # . # . #
        # . . . #
        . # # . .
        `)
    basic.showLeds(`
        . # . # #
        . . . # .
        # # . . .
        # . . # .
        . # # . .
        `)
    basic.showLeds(`
        . . # . #
        . # . . #
        # . . . #
        . # # . .
        # . . . #
        `)
    basic.showLeds(`
        # . # . #
        . . # # .
        . # . # .
        . # . . #
        . . . # .
        `)
    basic.showLeds(`
        # . . . #
        . # . # .
        . . # . .
        . # . # .
        # . . . #
        `)
    basic.showLeds(`
        . . # . #
        . # . . #
        # . # # .
        . # . . .
        . . . # .
        `)
    basic.pause(500)
    basic.clearScreen()
    basic.showString("LEDs OK")
    basic.pause(500)
    basic.clearScreen()
    basic.showString("Testing Buttons A, B")
    basic.pause(500)
    basic.clearScreen()
    basic.showString("Testing connection of A, B")
    basic.pause(500)
    basic.clearScreen()
    basic.showString("Buttons A, B OK")
    basic.pause(500)
    basic.clearScreen()
    basic.showString("Testing compass module")
    basic.pause(500)
    basic.clearScreen()
    basic.showArrow(ArrowNames.North)
    basic.showArrow(ArrowNames.East)
    basic.showArrow(ArrowNames.NorthEast)
    basic.showArrow(ArrowNames.SouthEast)
    basic.showArrow(ArrowNames.West)
    basic.showArrow(ArrowNames.NorthWest)
    basic.showArrow(ArrowNames.SouthWest)
    basic.showArrow(ArrowNames.South)
    basic.pause(500)
    basic.clearScreen()
    basic.showString("Compass module OK")
    basic.pause(500)
    basic.clearScreen()
    basic.showString("Testing bluetooth")
    basic.pause(500)
    basic.clearScreen()
    basic.showString("Testing connection strength")
    basic.pause(500)
    basic.clearScreen()
    basic.showString("Bluetooth OK")
    basic.pause(500)
    basic.clearScreen()
    basic.showString("Modules OK")
    basic.pause(500)
    basic.clearScreen()
    basic.showString("Welcome To MicroBIT Os v1.0")
    basic.pause(500)
    basic.clearScreen()
    basic.showString("Based on linux")
    basic.pause(500)
    basic.clearScreen()
    basic.showString("Loading List of Users")
    basic.pause(500)
    basic.clearScreen()
    basic.showString("Logging in")
    basic.pause(500)
    basic.clearScreen()
    basic.showString("U are logged in as Arthur now")
    basic.pause(500)
    basic.clearScreen()
    basic.showString("Press B to switch to the ROOT user")
    basic.pause(500)
    basic.clearScreen()
    Tone_Ready_Chime()
    Arthur = 1
    Root = 0
    System_Booted = 1
    Record_Event("BOOT_COMPLETE", "Arthur logged in")
    Broadcast_Serial_Line("BOOT COMPLETE: MicroBIT OS v1.0 ready (user=Arthur)")
}

Boot_Sequence()
basic.forever(function on_forever() {
    
    Uptime_Ticks += 1
    Loop_Cycles += 1
    if (Should_Switch_Root()) {
        if (Is_Root_Active()) {
            Switch_To_Arthur()
        } else {
            Root_Login()
        }
        
        basic.pause(250)
    }
    
    if (Should_Trigger_EasterEgg()) {
        if (Is_Root_Active()) {
            EasterEgg()
        } else {
            Error_Root_User_Login()
        }
        
        basic.pause(250)
    }
    
    if (Should_Run_Diagnostics()) {
        System_Diagnostics()
        basic.pause(250)
    }
    
    if (Is_Dual_User_Conflict()) {
        Error_2_users_logged_in_at_the_same_time()
    }
    
    if (Is_User_State_Invalid()) {
        User_system_glitched()
    }
    
    if (Is_Virus_Condition()) {
        Error_Virus()
    }
    
    if (input.buttonIsPressed(Button.A) && !input.buttonIsPressed(Button.B)) {
        if (Is_Root_Active()) {
            basic.showString("ROOT")
        } else if (Is_Arthur_Active()) {
            basic.showString("ARTHUR")
        }
        
        basic.clearScreen()
        basic.pause(200)
    }
    
    if (Loop_Cycles % 500 == 0) {
        Record_Event("HEARTBEAT", "Alive cycle " + ("" + Loop_Cycles))
        Broadcast_Serial_Line("HEARTBEAT cycle=" + ("" + Loop_Cycles))
    }
    
    if (Is_Arthur_Active() || Is_Root_Active()) {
        basic.showIcon(IconNames.Diamond)
    }
    
    basic.pause(50)
})
