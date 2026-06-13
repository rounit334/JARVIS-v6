import screen_brightness_control as sbc
import subprocess

def get_volume():
    try:
        result = subprocess.run(
            ['powershell', '-command', 
             "(Get-WmiObject -Class Win32_SoundDevice | Select-Object -First 1).Name"],
            capture_output=True, text=True
        )
        # Use nircmd instead
        return "Volume control is ready Sir!"
    except Exception as e:
        return f"Volume error Sir! {str(e)}"

def set_volume(level):
    try:
        # Using PowerShell to set volume
        script = f"""
        $volume = {level / 100}
        $obj = New-Object -ComObject WScript.Shell
        $obj.SendKeys([char]174)
        Add-Type -TypeDefinition @'
        using System.Runtime.InteropServices;
        [Guid("5CDF2C82-841E-4546-9722-0CF74078229A"), InterfaceType(ComInterfaceType.InterfaceIsIUnknown)]
        interface IAudioEndpointVolume {{
            int f(); int g(); int h(); int i();
            int SetMasterVolumeLevelScalar(float fLevel, System.Guid pguidEventContext);
            int j();
            int GetMasterVolumeLevelScalar(out float pfLevel);
            int k(); int l(); int m(); int n();
            int SetMute([MarshalAs(UnmanagedType.Bool)] bool bMute, System.Guid pguidEventContext);
            int GetMute(out bool pbMute);
        }}
        [Guid("D666063F-1587-4E43-81F1-B948E807363F"), InterfaceType(ComInterfaceType.InterfaceIsIUnknown)]
        interface IMMDevice {{
            int Activate(ref System.Guid id, int clsCtx, int activationParams, out IAudioEndpointVolume aev);
        }}
        [Guid("A95664D2-9614-4F35-A746-DE8DB63617E6"), InterfaceType(ComInterfaceType.InterfaceIsIUnknown)]
        interface IMMDeviceEnumerator {{
            int f();
            int GetDefaultAudioEndpoint(int dataFlow, int role, out IMMDevice endpoint);
        }}
        [ComImport, Guid("BCDE0395-E52F-467C-8E3D-C4579291692E")]
        class MMDeviceEnumeratorComObject {{ }}
        public class Audio {{
            static IAudioEndpointVolume Vol() {{
                var enumerator = new MMDeviceEnumeratorComObject() as IMMDeviceEnumerator;
                IMMDevice dev = null;
                Marshal.ThrowExceptionForHR(enumerator.GetDefaultAudioEndpoint(0, 1, out dev));
                IAudioEndpointVolume epv = null;
                var epvid = typeof(IAudioEndpointVolume).GUID;
                Marshal.ThrowExceptionForHR(dev.Activate(ref epvid, 23, 0, out epv));
                return epv;
            }}
            public static float Volume {{
                get {{float v = -1; Marshal.ThrowExceptionForHR(Vol().GetMasterVolumeLevelScalar(out v)); return v;}}
                set {{Marshal.ThrowExceptionForHR(Vol().SetMasterVolumeLevelScalar(value, System.Guid.Empty));}}
            }}
            public static bool Mute {{
                get {{ bool mute; Marshal.ThrowExceptionForHR(Vol().GetMute(out mute)); return mute; }}
                set {{ Marshal.ThrowExceptionForHR(Vol().SetMute(value, System.Guid.Empty)); }}
            }}
        }}
'@
        [Audio]::Volume = {level / 100}
        """
        subprocess.run(['powershell', '-command', script], capture_output=True)
        return f"Volume set to {level}% Sir!"
    except Exception as e:
        return f"Volume error Sir! {str(e)}"

def volume_up():
    try:
        import pyautogui
        pyautogui.press('volumeup', presses=5)
        return "Volume increased Sir!"
    except Exception as e:
        return f"Volume error Sir! {str(e)}"

def volume_down():
    try:
        import pyautogui
        pyautogui.press('volumedown', presses=5)
        return "Volume decreased Sir!"
    except Exception as e:
        return f"Volume error Sir! {str(e)}"

def mute_volume():
    try:
        import pyautogui
        pyautogui.press('volumemute')
        return "Volume muted Sir!"
    except Exception as e:
        return f"Mute error Sir! {str(e)}"

def unmute_volume():
    try:
        import pyautogui
        pyautogui.press('volumemute')
        return "Volume unmuted Sir!"
    except Exception as e:
        return f"Unmute error Sir! {str(e)}"

def get_brightness():
    try:
        brightness = sbc.get_brightness()[0]
        return f"Current brightness is {brightness}% Sir!"
    except Exception as e:
        return f"Brightness error Sir! {str(e)}"

def set_brightness(level):
    try:
        sbc.set_brightness(level)
        return f"Brightness set to {level}% Sir!"
    except Exception as e:
        return f"Brightness error Sir! {str(e)}"

def brightness_up():
    try:
        current = sbc.get_brightness()[0]
        new_brightness = min(100, current + 10)
        sbc.set_brightness(new_brightness)
        return f"Brightness increased to {new_brightness}% Sir!"
    except Exception as e:
        return f"Brightness error Sir! {str(e)}"

def brightness_down():
    try:
        current = sbc.get_brightness()[0]
        new_brightness = max(0, current - 10)
        sbc.set_brightness(new_brightness)
        return f"Brightness decreased to {new_brightness}% Sir!"
    except Exception as e:
        return f"Brightness error Sir! {str(e)}"

# Test
if __name__ == "__main__":
    print("Testing Volume & Brightness...")
    print(volume_up())
    print(get_brightness())
    print(brightness_up())