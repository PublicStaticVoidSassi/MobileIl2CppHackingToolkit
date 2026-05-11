from cmdexecuter import CmdExecuter


class Compiler:
    def __init__(self, source, output, run):
        self.source = source
        self.output = output
        self.run = run

    def compile(self):
        CmdExecuter.compile(self.source, self.output, self.run)
