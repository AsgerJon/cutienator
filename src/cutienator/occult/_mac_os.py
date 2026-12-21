"""MacOS says how ritual files are compiled and opened on macOS."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import os

from typing import TYPE_CHECKING

from . import System

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Tuple

  Paths = Tuple[str, ...]


class MacOS(System):
  """
  Answers for macOS what 'System' asks of every system, on Apple
  silicon and on Intel chips alike.

  You do not make one: 'System.getHere()' gives it when Python runs on
  macOS, and 'Summon', 'Rituals' and the judge of the trials ask it.

  What macOS is like
  ------------------

  - Qt keeps each of its parts in a folder of its own, called a
    framework, as 'QtCore.framework'. The shared object lies inside it
    and has no ending: 'QtCore.framework/Versions/A/QtCore'. The same
    file serves both kinds of chip.
  - The headers of a part lie inside its framework as well. Qt's header
    folder holds only a stand-in for each, one line long, that sends
    the compiler on to the header of that name in a framework. So the
    compiler has to be told the folder of the frameworks too.
  - A built file can carry the folder of the Qt it was built against,
    as on Linux, so nothing has to be done in Python before the file is
    opened.
  - 'clang++' is Apple's own there, and its linker has other words for
    some things than the one on Linux.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  What 'sys.platform' is on macOS.
  __platform_name__ = 'darwin'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getQtFileName(self, part: str) -> str:
    """
    Gives the shared object of one part of Qt, which on macOS lies inside
    the framework of the part: 'QtCore.framework/Versions/A/QtCore' for
    'QtCore'.
    """
    return '%s.framework/Versions/A/%s' % (part, part)

  def getQtStaticFileName(self, part: str) -> str:
    """Gives the static library of one part of Qt, which on macOS is
    no framework: 'libQt6AxContainer.a' for 'QtAxContainer'."""
    return 'lib%s.a' % part.replace('Qt', 'Qt6', 1)

  def getQtPrlFileName(self, part: str) -> str:
    """Gives the '.prl' file of one part of Qt, as 'libQt6Core.prl'
    for 'QtCore', beside the frameworks."""
    return 'lib%s.prl' % part.replace('Qt', 'Qt6', 1)

  def getCompilerFlags(self, qtFolder: str) -> Paths:
    """
    Gives what 'clang++' is told on macOS: what it is told on Linux, and
    where the frameworks are.

    Returns
    -------

    Paths
      '-fPIC', so the code can sit at any address;
      '-fvisibility=hidden' and '-fvisibility-inlines-hidden', so the
      built file offers only the rituals, and nothing of Qt's own;
      '-F' with the folder of Qt's shared objects, which on macOS is the
      folder of the frameworks, so that 'QtCore/qobject.h' is found
      inside 'QtCore.framework'. Without it the compiler finds only the
      stand-in of that name in Qt's header folder, which sends it on to
      the framework and nowhere else.
    """
    return (
        '-fPIC', '-fvisibility=hidden', '-fvisibility-inlines-hidden',
        '-F%s' % qtFolder,
    )

  def getPrivateFolders(
      self,
      headerFolder: str,
      qtFolder: str,
      version: str,
      part: str,
  ) -> Paths:
    """
    Gives the folders 'clang++' has to look in for the headers of one
    part of Qt that Qt calls private. On macOS they lie inside the
    framework of the part, as
    'QtCore.framework/Headers/6.12.0/QtCore/private'. A part Qt builds
    as a static library has no framework: its headers lie in Qt's
    header folder, as they do on Linux and Windows, as those of
    'QtFreetype', FreeType as Qt carries it, in 'include/QtFreetype'.
    """
    partFolder = os.path.join(
        qtFolder, '%s.framework' % part, 'Headers')
    if not os.path.isdir(partFolder):
      return System.getPrivateFolders(
          self, headerFolder, qtFolder, version, part)
    own = System._findPartVersion(partFolder, version)
    inner = os.path.join(partFolder, own, part)
    return (
        partFolder, os.path.join(partFolder, own), inner,
        os.path.join(inner, 'private'),
    )

  def buildsObjectiveC(self) -> bool:
    """Yes: 'clang++' on macOS compiles Objective-C++."""
    return True

  def getLinkerFlags(self, qtFolder: str) -> Paths:
    """
    Gives what the linker is told on macOS.

    Returns
    -------

    Paths
      '-Wl,-rpath,' with the folder of Qt's shared objects, so the built
      file opens the Qt it was built against. Qt's shared objects on macOS
      name themselves from that folder on, as
      'QtCore.framework/Versions/A/QtCore', so it is that folder and not
      the framework that the built file has to carry.

    Then Apple's frameworks a ritual file of Objective-C++ calls, the
    runtime of Objective-C ('-lobjc'), the system's zlib ('-lz'), which
    Qt for macOS uses as its own, and CUPS ('-lcups'), which Qt's
    printing on macOS calls. Nothing more: Apple's linker
    refuses a function no Qt shared object
    offers by itself, what '-Wl,--no-undefined' asks on Linux, and
    warns that its own word for it, '-undefined error', is deprecated.
    """
    #  A ritual file of Objective-C++ calls Apple's own frameworks and
    #  the runtime of Objective-C, which no Qt shared object offers for
    #  it. Code taken from Qt's source for macOS calls some more:
    #  Security, as 'getProxyAuth' of qnetworkaccessmanager.cpp does,
    #  and CoreServices, whose FSEvents qfilesystemwatcher_fsevents.mm
    #  uses. Qt for macOS is built on the system's zlib, which the copy
    #  of qdecompresshelper.cpp calls ('inflate'). The copies of printing
    #  call CoreGraphics, ApplicationServices' PrintCore (PMSession...)
    #  and CUPS (ppdOpenFile, '-lcups'), as QtPrintSupport does; those of
    #  Core Audio call AudioToolbox and CoreAudio, as QtMultimedia does;
    #  and CoreFoundation is named for the CF functions of all of them.
    apple = (
        '-framework', 'Foundation', '-framework', 'AppKit',
        '-framework', 'Metal', '-framework', 'QuartzCore',
        '-framework', 'Security', '-framework', 'CoreServices',
        '-framework', 'CoreFoundation', '-framework', 'CoreGraphics',
        '-framework', 'ApplicationServices', '-framework', 'AudioToolbox',
        '-framework', 'CoreAudio', '-lobjc', '-lz', '-lcups')
    return ('-Wl,-rpath,%s' % qtFolder, *apple)

  def readOutsideLibraries(self, qtFile: str) -> Paths:
    """
    Gives none. Qt's own build for macOS calls into no library outside
    Qt but Apple's own frameworks, of which 'getLinkerFlags' names those
    code taken from Qt's source calls so far: it is built without
    ICU, zstd and Brotli, whose switches its 'qtcore-config.h' and
    'qtnetwork-config.h' set to -1 (seen in Qt 6.12.0), and the code
    taken from Qt's source that calls them stands under those switches.
    """
    return ()

  def prepareOpening(self, *qtFiles: str) -> None:
    """
    Opens the Qt shared object of the part, and of each part it sees
    first, by its full path, before the built file is opened. The built
    file carries the folder of the Qt it was built against, which on
    another machine is not there. macOS gives a built file a framework
    that is open already when its name fits, so it uses this Qt,
    wherever it is. A static library is passed over.
    """
    for qtFile in qtFiles:
      if not qtFile.endswith('.a'):
        ctypes.CDLL(qtFile, mode=ctypes.RTLD_GLOBAL)

  def getOpeningMode(self, *qtFiles: str) -> int:
    """
    Gives the usual mode of 'ctypes'. macOS notes, for each name a built
    file calls, the framework it was joined against, and looks the name
    up there alone: the built file of QtGraphs calls the 'QLineSeries'
    of QtGraphs, whatever else the process has open.
    """
    return ctypes.DEFAULT_MODE

  def getUsualQtFolders(self) -> Paths:
    """
    Gives where a usual install of Qt keeps its frameworks on macOS:
    under '~/Qt', as Qt's own installer puts it, the newest version
    first, as '~/Qt/6.12.0/macos/lib'; then where Homebrew puts it,
    '/opt/homebrew/opt/qt/lib' on Apple silicon and
    '/usr/local/opt/qt/lib' on an Intel Mac.
    """
    found = [
        os.path.join(folder, 'lib')
        for folder in self._findInstallerFolders('macos', '~/Qt')]
    found.extend(('/opt/homebrew/opt/qt/lib', '/usr/local/opt/qt/lib'))
    return (*(f for f in found if os.path.isdir(f)),)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
