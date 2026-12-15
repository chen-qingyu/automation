import subprocess
import sys

# check version
if sys.version_info < (3, 12):
    print('Require Python >= 3.12')
    sys.exit(1)

MIRROR = 'https://mirrors.aliyun.com/pypi/simple/'

# colorize text
try:
    import colorama
except ModuleNotFoundError:
    subprocess.run([sys.executable, '-m', 'pip', 'install', '--upgrade', '-i', MIRROR, 'colorama'], check=True)
    import colorama

colorama.init(autoreset=True)
COLOR_START = colorama.Fore.BLUE + colorama.Style.BRIGHT
COLOR_INFO = colorama.Fore.CYAN + colorama.Style.BRIGHT
COLOR_FINISH = colorama.Fore.GREEN + colorama.Style.BRIGHT
COLOR_ERROR = colorama.Fore.RED + colorama.Style.BRIGHT
