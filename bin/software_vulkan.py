"""
Runs a Python script in which Qt draws by Vulkan on the processor, with no
display and no graphics card, for a trial of what cutienator has of it.

  python bin/software_vulkan.py SCRIPT [ARGUMENT ...]

It needs Mesa's Vulkan for the processor, which Arch calls
'vulkan-swrast', the compiler 'clang++', Qt's headers and those of Vulkan;
where the latter lie in a folder of their own, CPLUS_INCLUDE_PATH names it,
and where Mesa's driver does, VK_DRIVER_FILES names its '.json' file.

Qt's platform for a machine with no display, 'offscreen', has no Vulkan of
its own. 'dev_tooling/software_vulkan.cpp' gives it one: it is built into
the folder 'tmp/software_vulkan' of the repository, anew where its text or
the version of Qt changed, and loaded into the program of SCRIPT alone, by
LD_PRELOAD. Nothing is installed, and no package of cutienator knows of
it.

The program of SCRIPT finds cutienator in 'src', sees Mesa's driver and no
other, and no display: DISPLAY and WAYLAND_DISPLAY are taken out. Qt's
warnings go to the standard error. This script ends with the code SCRIPT
ends with, or, where a signal ended it, with 128 and the number of the
signal, as a shell says it: 139 for a program that crashed.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import subprocess
import sys
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Dict, List

#  The folder of the repository: this file lies in its 'bin'.
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCE = os.path.join(ROOT, 'bin', 'dev_tooling', 'software_vulkan.cpp')
TARGET = os.path.join(ROOT, 'tmp', 'software_vulkan')
#  What tells Vulkan of Mesa's driver for the processor: the file Vulkan's
#  own variable names, for a driver in a folder of its own, or Arch's.
DRIVER = os.environ.get(
    'VK_DRIVER_FILES', '/usr/share/vulkan/icd.d/lvp_icd.json')


def askQt(name: str) -> str:
  """Gives what 'qmake6 -query' says of one property of Qt."""
  done = subprocess.run(
      ['qmake6', '-query', name], stdout=subprocess.PIPE, check=True)
  return done.stdout.decode().strip()


def buildLibrary() -> str:
  """
  Gives where the library is, built for the Qt of this machine where it is
  not there yet or older than its text.

  Raises
  ------

  SystemExit
    The compiler refused it; what it said stands above.
  """
  version, headers = askQt('QT_VERSION'), askQt('QT_INSTALL_HEADERS')
  path = os.path.join(TARGET, 'software_vulkan_%s.so' % version)
  if os.path.isfile(path):
    if os.path.getmtime(path) >= os.path.getmtime(SOURCE):
      return path
  os.makedirs(TARGET, exist_ok=True)
  folders = [headers]
  for part in ('QtCore', 'QtGui'):
    folder = os.path.join(headers, part)
    private = os.path.join(folder, version)
    folders.extend((folder, private, os.path.join(private, part)))
  done = subprocess.run([
      'clang++', '-std=gnu++17', '-shared', '-fPIC', '-O1',
      *('-I%s' % folder for folder in folders), '-o', path, SOURCE,
      '-lQt6Gui', '-lQt6Core'])
  if done.returncode:
    raise SystemExit("'%s' does not compile" % SOURCE)
  return path


def getEnvironment(library: str) -> Dict[str, str]:
  """Gives the environment the program of the script runs in."""
  out = {key: value for key, value in os.environ.items()
         if key not in ('DISPLAY', 'WAYLAND_DISPLAY')}
  paths = (os.path.join(ROOT, 'src'), out.get('PYTHONPATH', ''))
  out.update(
      PYTHONPATH=os.pathsep.join(path for path in paths if path),
      QT_QPA_PLATFORM='offscreen', QT_FORCE_STDERR_LOGGING='1',
      VK_DRIVER_FILES=DRIVER, LD_PRELOAD=library)
  return out


def main(args: List[str]) -> int:
  """Builds the library where it has to, and runs the script."""
  if not args:
    raise SystemExit(__doc__.strip())
  if not os.path.isfile(DRIVER):
    raise SystemExit(
        "'%s' is not there: Mesa's Vulkan for the processor is not "
        "installed ('vulkan-swrast' on Arch)" % DRIVER)
  environment = getEnvironment(buildLibrary())
  code = subprocess.run(
      [sys.executable, '-B', *args], env=environment).returncode
  return code if code >= 0 else 128 - code


if __name__ == '__main__':
  sys.exit(main(sys.argv[1:]))
