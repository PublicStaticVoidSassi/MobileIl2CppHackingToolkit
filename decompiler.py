from cmdexecuter import CmdExecuter


class Decompiler:
    def __init__(self, apkfile, fileManager):
        self.apkfile = apkfile
        self._fileManager = fileManager

    def decompileApk(self):
        # get the apk path
        apk = self.apkfile
        # get the output path
        output = self._fileManager.output_dir
        # run apktool cmd
        CmdExecuter.apktooldecompile(apk, output)

    def dumpil2cpp(self):
        il2cpp = self._fileManager.il2cpp_path
        data = self._fileManager.metadata_path
        output = self._fileManager.dump_dir
        CmdExecuter.dumpil2cpp(il2cpp, data, output)
