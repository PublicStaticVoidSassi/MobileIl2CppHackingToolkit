# Il2Cpp Hacking Toolkit

A lightweight Android reverse engineering toolkit focused on Unity IL2CPP games.

This tool automates the annoying parts of the workflow:

* APK decompilation
* IL2CPP dumping
* Ghidra project preparation
* APK recompilation/signing
* Running patched apps directly on Android

Built for Linux power users, reverse engineers, and people who are tired of manually juggling 15 tools every time they open a Unity APK.

---

# Features

## APK Decompilation

Uses Apktool to:

* Extract APK contents
* Decode resources
* Decode manifests
* Prepare projects for patching

---

## IL2CPP Dumping

Uses Il2CppDumper to:

* Extract IL2CPP metadata
* Generate `il2cpp.h`
* Generate `script.json`
* Prepare type information for reverse engineering

---

## Ghidra Integration

Automatically prepares a workspace for:
Ghidra

Features:

* Auto symlink/copy required files
* Generates headers and scripts
* Facilitates structure importing into Ghidra
* Reduces manual setup pain

---

## APK Recompilation

Rebuilds modified APKs using:

* Apktool
* Custom automation scripts

---

## APK Signing

Automatically signs rebuilt APKs so they can be installed on Android devices.

---

## Android Deployment

Can automatically:

* Install APKs through ADB
* Launch applications
* Speed up testing iterations

---

# Toolchain

This toolkit integrates several existing tools into one workflow:

* Apktool
* Il2CppDumper
* Ghidra
* ADB
* Java
* apkHackingHelper (one fo my other projects)

---

# Example Workflow

## Decompile an APK

```bash
python main.py decompile game.apk
```

---

## Dump IL2CPP

```bash
python main.py dump
```

---

## Recompile and sign

```bash
python main.py recompile workspace game.apk --run
```

---

# Philosophy

The goal of this project is not to reinvent existing reverse engineering tools.

The goal is to glue them together into a fast, reproducible workflow that minimizes repetitive manual work during Android IL2CPP reversing sessions.

---

# Requirements

* Python
* Java
* ADB
* Apktool
* Ghidra
* apksigner
* zipalign

---

# Disclaimer

This project is intended for:

* educational purposes
* reverse engineering research
* modding experimentation
* interoperability analysis

Do not use it to violate laws, terms of service, or distribute unauthorized modifications.

---

# Future Plans

* ARM patch automation
* Smali patch helpers
* Automatic Unity version detection

---

# Author

Created by Sassy Amen
