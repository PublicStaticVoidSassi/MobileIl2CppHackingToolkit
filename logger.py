class Logger:
    RESET = "\033[0m"
    BOLD = "\033[1m"

    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN = "\033[96m"

    @staticmethod
    def info(message):
        print(f"{Logger.BLUE}[*]{Logger.RESET} {message}")

    @staticmethod
    def success(message):
        print(f"{Logger.GREEN}[+]{Logger.RESET} {message}")

    @staticmethod
    def warning(message):
        print(f"{Logger.YELLOW}[!]{Logger.RESET} {message}")

    @staticmethod
    def error(message):
        print(f"{Logger.RED}[-]{Logger.RESET} {message}")

    @staticmethod
    def header(message):
        print(
            f"\n{Logger.BOLD}{Logger.CYAN}"
            f"========== {message} =========="
            f"{Logger.RESET}"
        )

    @staticmethod
    def command(cmd):
        Logger.info(f"executing: {' '.join(cmd)}")

    @staticmethod
    def custom(color, prefix, message):
        print(f"{color}{prefix}{Logger.RESET} {message}")
