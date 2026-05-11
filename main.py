#!/usr/bin/env python3
import argparse
import os
import sys
from compiler import Compiler
# from pathlib import Path
from logger import Logger
from filemanager import FileManager
from decompiler import Decompiler
parser = argparse.ArgumentParser(
    description="APK processing tool"
)
subparsers = parser.add_subparsers(
    dest="command",
    required=True
)

# =========================
# DECOMPILE
# =========================

decompile_parser = subparsers.add_parser(
    "decompile",
    help="Decompile an APK"
)

decompile_parser.add_argument(
    "--apk",
    # required=True,
    help="Path to APK file"
)
decompile_parser.add_argument(
    "--output",
    default="/tmp/decompiled",
    help="where to decompile the apk"
)
decompile_parser.add_argument(
    "--dump",

    default="/tmp/dumped",

    help="where to dump il2cpp"
)
decompile_parser.add_argument(
    "--workstation",
    default="/tmp/workstation/",
    help="where to keep the important files"
)

# =========================
# RECOMPILE
# =========================

recompile_parser = subparsers.add_parser(
    "recompile",
    help="Recompile a project"
)

recompile_parser.add_argument(
    "--dir",
    # required=True,
    help="Project directory"
)
recompile_parser.add_argument(
    "--apk",
    # required=True,
    help="output apk"
)
recompile_parser.add_argument(
    "--run",
    action="store_true",
    help="upload and run the apk on your emulator (required adb)"
)

# =========================
# PARSE
# =========================

args = parser.parse_args()

# =========================
# HANDLE COMMANDS
# =========================

Logger.header("Il2Cpp hacking toolkit: (android version)")
if args.command == "decompile":
    apk_path = FileManager.get_absolute_path(args.apk)
    # Logger.header("Il2Cpp hacking toolkit: (android version)")

    if not os.path.isfile(apk_path):
        Logger.error(f"File not found: {apk_path}")
        sys.exit(1)
    _FileManager = FileManager(
        output_dir=args.output, dump_dir=args.dump, work_dir=args.workstation)
    Logger.success(f"APK selected: {apk_path}")
    _decompiler = Decompiler(apk_path, _FileManager)
    _decompiler.decompileApk()
    _FileManager.find_files()
    _decompiler.dumpil2cpp()
    _FileManager.setupWorkstation()


elif args.command == "recompile":
    _compiler = Compiler(args.dir, args.apk, args.run)
    _compiler.compile()
# parser.add_argument(
#     "--apk",
#     required=True,
#     help="Path to the APK file"
# )
#
# args = parser.parse_args()
#
# apk_path = FileManager.get_absolute_path(args.apk)
#
# Logger.header("Il2Cpp hacking toolkit: (android version)")
#
# if not os.path.isfile(apk_path):
#     Logger.error(f"File not found: {apk_path}")
#     sys.exit(1)
# _FileManager = FileManager()
# Logger.success(f"APK selected: {apk_path}")
# _decompiler = Decompiler(apk_path, _FileManager)
# _decompiler.decompileApk()
# _FileManager.find_files()
# _decompiler.dumpil2cpp()
# _FileManager.setupWorkstation()
