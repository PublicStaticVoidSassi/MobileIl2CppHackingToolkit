from pathlib import Path
from cmdexecuter import CmdExecuter
from logger import Logger
import os
import sys
import shutil


class FileManager:
    output_dir: Path = Path("/tmp/hax").resolve()
    dump_dir: Path = Path("/tmp/il2cppdump").resolve()
    work_dir = Path("/tmp/workstation").resolve()
    # il2cpp_path = None
    # metadata_path = None

    def __init__(self, output_dir="/tmp/hax", dump_dir="/tmp/il2cppdump", work_dir="/tmp/workstation") -> None:
        self.output_dir = Path(output_dir).resolve()
        self.dump_dir = Path(dump_dir).resolve()
        self.work_dir = Path(work_dir).resolve()
        try:
            shutil.rmtree(self.output_dir)
            shutil.rmtree(self.dump_dir)
            shutil.rmtree(self.work_dir)
        except:
            pass
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.dump_dir.mkdir(parents=True, exist_ok=True)
        self.work_dir.mkdir(parents=True, exist_ok=True)

    def find_files(self):
        il2cpp_paths = [
            "lib/armeabi-v7a/libil2cpp.so",
            "lib/x86-x64/libil2cpp.so",
        ]
        metadata_paths = [
            "assets/bin/Data/Managed/Metadata/global-metadata.dat"
        ]
        Logger.info("searching for libil2cpp.so")
        for p in il2cpp_paths:
            checking = self.output_dir.joinpath(Path(p))
            Logger.info(f"checking: {checking}")

            if os.path.exists(checking):
                Logger.success("found it")
                self.il2cpp_path = checking
                break
        Logger.info("searching for global-metadata.dat")
        for p in metadata_paths:
            checking = self.output_dir.joinpath(Path(p))
            Logger.info(f"checking: {checking}")
            if os.path.exists(checking):
                Logger.success("found it")
                self.metadata_path = checking
                break
        if self.il2cpp_path is None or self.metadata_path is None:
            Logger.error("couldnt find all the files needed")
            sys.exit(0)

    @staticmethod
    def get_absolute_path(file):
        return Path(file).resolve()

    def setupWorkstation(self):
        try:
            self.work_dir.joinpath(
                "libil2cpp.so").symlink_to(self.il2cpp_path)
        except FileExistsError:
            self.work_dir.joinpath(
                "libil2cpp.so").unlink()
            self.work_dir.joinpath(
                "libil2cpp.so").symlink_to(self.il2cpp_path)

        files_to_copy = [
            self.dump_dir.joinpath(Path("il2cpp.h")),
            self.dump_dir.joinpath(Path("script.json")),
            Path("./deps/il2cppdumper/ghidra_with_struct.py").resolve()
        ]
        # print(files_to_copy)
        # print(self.dump_dir)
        for file in files_to_copy:
            Logger.info(f"copying {file} to {self.work_dir}")
            shutil.copy2(file, self.work_dir)
        CmdExecuter.ghidrafy(self.work_dir)
        Path(self.work_dir.joinpath("il2cpp.h")).unlink()
        shutil.rmtree(self.dump_dir)
        # move .h .json ghidra.py to it
        # execute ghidra.py in it
        # rm og .h from it
