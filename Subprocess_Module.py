import subprocess

subprocess.Popen(
    [
        "cmd",
        "/k",
        "adb devices & adb shell cat /etc/os-release & adb shell cat /proc/meminfo"
    ]
)
