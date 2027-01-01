import glob
import re

manifest = "android/app/src/main/AndroidManifest.xml"
with open(manifest, "r", encoding="utf-8") as f:
    content = f.read()

# Ensure INTERNET permission for Three.js / Tailwind CDN
if "android.permission.INTERNET" not in content:
    content = content.replace(
        "<application",
        '<uses-permission android:name="android.permission.INTERNET" />\n\n    <application',
        1,
    )

# Lock MainActivity to sensorLandscape
if "android:screenOrientation=" in content:
    content = re.sub(
        r'android:screenOrientation="[^"]*"',
        'android:screenOrientation="sensorLandscape"',
        content,
    )
else:
    content = content.replace(
        'android:name=".MainActivity"',
        'android:name=".MainActivity"\n            android:screenOrientation="sensorLandscape"',
        1,
    )

with open(manifest, "w", encoding="utf-8") as f:
    f.write(content)

# Enable immersive fullscreen in MainActivity.java
java_files = glob.glob("android/app/src/main/java/**/MainActivity.java", recursive=True)
for jf in java_files:
    with open(jf, "r", encoding="utf-8") as f:
        jcode = f.read()
    if "WindowInsetsControllerCompat" not in jcode:
        pkg_match = re.search(r"(package\s+[^;]+;)", jcode)
        if pkg_match:
            imports = (
                "\nimport android.os.Bundle;"
                "\nimport androidx.core.view.WindowCompat;"
                "\nimport androidx.core.view.WindowInsetsCompat;"
                "\nimport androidx.core.view.WindowInsetsControllerCompat;"
            )
            new_body = (
                "public class MainActivity extends BridgeActivity {\n"
                "    @Override\n"
                "    public void onCreate(Bundle savedInstanceState) {\n"
                "        super.onCreate(savedInstanceState);\n"
                "        applyImmersiveMode();\n"
                "    }\n\n"
                "    @Override\n"
                "    public void onWindowFocusChanged(boolean hasFocus) {\n"
                "        super.onWindowFocusChanged(hasFocus);\n"
                "        if (hasFocus) {\n"
                "            applyImmersiveMode();\n"
                "        }\n"
                "    }\n\n"
                "    private void applyImmersiveMode() {\n"
                "        WindowCompat.setDecorFitsSystemWindows(getWindow(), false);\n"
                "        WindowInsetsControllerCompat controller = WindowCompat.getInsetsController(\n"
                "            getWindow(), getWindow().getDecorView()\n"
                "        );\n"
                "        if (controller != null) {\n"
                "            controller.hide(WindowInsetsCompat.Type.systemBars());\n"
                "            controller.setSystemBarsBehavior(\n"
                "                WindowInsetsControllerCompat.BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE\n"
                "            );\n"
                "        }\n"
                "    }\n"
                "}\n"
            )
            jcode = jcode.replace(pkg_match.group(1), pkg_match.group(1) + imports, 1)
            jcode = re.sub(
                r"public class MainActivity extends BridgeActivity\s*\{[\s\S]*\}",
                new_body,
                jcode,
                count=1,
            )
            with open(jf, "w", encoding="utf-8") as f:
                f.write(jcode)

print("AndroidManifest.xml & MainActivity.java updated successfully.")
