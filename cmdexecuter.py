import subprocess
from logger import Logger
from pathlib import Path


class CmdExecuter:
    @staticmethod
    def execute(cmd, cwd='.', silent=True):
        Logger.command(cmd)
        if silent:
            proc = subprocess.Popen(cmd, cwd=cwd, stdout=subprocess.DEVNULL)
        else:
            proc = subprocess.Popen(cmd, cwd=cwd)
        proc.communicate(input="\n")
        proc.wait()
        if proc.returncode != 0:
            Logger.error("command failed")
            Logger.error(proc.stderr)
        else:
            Logger.success("command completed successfully")

    @staticmethod
    def apktooldecompile(input, output):
        cmd = [
            "java",
            "-jar",
            str(Path("./deps/apktool/apktool.jar").resolve()),
            "d",
            str(input),
            "-o",
            str(output),
            "-f"
        ]
        CmdExecuter.execute(cmd)

    @staticmethod
    def dumpil2cpp(il2cpp, data, output):
        cmd = [
            str(Path("./deps/il2cppdumper/Il2CppDumper").resolve()),
            str(Path(il2cpp).resolve()),
            str(Path(data).resolve()),
            str(Path(output).resolve())
        ]
        CmdExecuter.execute(cmd)

    @staticmethod
    def ghidrafy(dir):
        cmd = [
            "python",
            str(Path("./deps/il2cppdumper/il2cpp_header_to_ghidra.py").resolve())
        ]
        CmdExecuter.execute(cmd, dir)

    @staticmethod
    def compile(source, output, run=False):
        cmd = [
            str(Path("./deps/apkHackingHelper/apkHackingHelper").resolve()),
            "-d",
            str(Path(source).resolve()),
            "-o",
            str(Path(output).resolve())
        ]
        if run:
            cmd.append("-r")
        CmdExecuter.execute(cmd, silent=False)
