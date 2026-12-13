"""Linux says how ritual files are compiled and opened on Linux."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import os
import struct

from typing import TYPE_CHECKING

from . import System

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Dict, Optional, Tuple

  Paths = Tuple[str, ...]


class Linux(System):
  """
  Answers for Linux what 'System' asks of every system.

  You do not make one: 'System.getHere()' gives it when Python runs on
  Linux, and 'Summon', 'Rituals' and the judge of the trials ask it.

  What Linux is like
  ------------------

  - Qt keeps each of its parts in one shared object, named as
    'libQt6Core.so.6' for 'QtCore'.
  - A built file can carry the folder of the Qt it was built against.
    The linker writes it in, so nothing has to be done in Python before
    the file is opened.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def readDynamicNames(path: str) -> Tuple[Paths, Optional[str]]:
    """
    Reads the names a shared object gives in its dynamic section: the
    name of each shared object it needs, as 'libzstd.so.1', in the order
    it lists them, and its own name, as the loader knows it, for
    'libzstd.so.1.5.7' 'libzstd.so.1'. This is what 'readelf -d' shows
    as 'NEEDED' and 'SONAME', read here in Python, since 'readelf' is
    not on every machine.

    Parameters
    ----------

    path : str
      The shared object.

    Returns
    -------

    Tuple[Paths, Optional[str]]
      The names it needs, and its own name, or None when it gives none.

    Raises
    ------

    ValueError
      The file is no ELF file, or has no dynamic section.
    """
    with open(path, 'rb') as file:
      ident = file.read(16)
      if len(ident) < 16 or ident[:4] != b'\x7fELF':
        raise ValueError("'%s' is no ELF file" % path)
      order = '<' if ident[5] == 1 else '>'
      #  64 bits or 32: the layout of the header, of a segment's entry
      #  and of an entry of the dynamic section, and where in a segment's
      #  entry its kind, offset, address and size in the file stand.
      if ident[4] == 2:
        header, segment, entry = 'HHIQQQIHHHHHH', 'IIQQQQQQ', 'qQ'
        places = (0, 2, 3, 5)
      else:
        header, segment, entry = 'HHIIIIIHHHHHH', 'IIIIIIII', 'iI'
        places = (0, 1, 2, 4)
      fields = struct.unpack(order + header,
                             file.read(struct.calcsize(order + header)))
      tableOffset, segmentSize = fields[4], fields[8]
      segmentCount = fields[9]
      loads, dynamic = [], None
      for index in range(segmentCount):
        file.seek(tableOffset + index * segmentSize)
        raw = file.read(struct.calcsize(order + segment))
        values = struct.unpack(order + segment, raw)
        kind, offset, address, size = (values[place] for place in places)
        if kind == 1:
          loads.append((address, offset, size))
        elif kind == 2:
          dynamic = (offset, size)
      if dynamic is None:
        raise ValueError("'%s' has no dynamic section" % path)
      entrySize = struct.calcsize(order + entry)
      file.seek(dynamic[0])
      body = file.read(dynamic[1])
      needed, ownName, strings = [], None, None
      for start in range(0, len(body) - entrySize + 1, entrySize):
        tag, value = struct.unpack(order + entry,
                                   body[start:start + entrySize])
        if tag == 0:
          break
        if tag == 1:
          needed.append(value)
        elif tag == 14:
          ownName = value
        elif tag == 5:
          strings = value
      if strings is None:
        raise ValueError("'%s' has no table of names" % path)
      #  The table is given by its address once loaded; the segment
      #  loaded there says where in the file it lies.
      for address, offset, size in loads:
        if address <= strings < address + size:
          strings = strings - address + offset
          break

      def readName(index: int) -> str:
        file.seek(strings + index)
        return file.read(4096).split(b'\0', 1)[0].decode()

      names = (*(readName(index) for index in needed),)
      return names, None if ownName is None else readName(ownName)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  What 'sys.platform' is on Linux.
  __platform_name__ = 'linux'
  #  The runtime of C and C++, which 'clang++' joins a target file to by
  #  itself, from its own folders: 'readOutsideLibraries' leaves out a
  #  library whose name starts so.
  __runtime_names__ = (
      'libc.so.', 'libm.so.', 'libstdc++.so.', 'libgcc_s.so.', 'ld-linux',
      'libc++.so.', 'libc++abi.so.', 'libunwind.so.', 'libpthread.so.',
      'libdl.so.', 'librt.so.')
  #  The parts of Qt whose shared object defines names of the same
  #  spelling as that of another part. Measured on Qt 6.12.0, on the
  #  names each of the 172 shared objects of Qt's own kit defines for
  #  others to call: QtGraphs defines 389 names QtCharts defines too, as
  #  those of 'QLineSeries', and 675 QtDataVisualization defines too, as
  #  those of 'QBar3DSeries'; no other two share one. See
  #  'getOpeningMode'.
  __name_sharing_parts__ = ('QtCharts', 'QtDataVisualization', 'QtGraphs')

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
    Gives the shared object of one part of Qt, as 'libQt6Core.so.6' for
    'QtCore'. It lies right in the folder where Qt keeps its shared
    objects.
    """
    return 'lib%s.so.6' % part.replace('Qt', 'Qt6', 1)

  def getQtStaticFileName(self, part: str) -> str:
    """Gives the static library of one part of Qt, as
    'libQt6AxContainer.a' for 'QtAxContainer'."""
    return 'lib%s.a' % part.replace('Qt', 'Qt6', 1)

  def getQtPrlFileName(self, part: str) -> str:
    """Gives the '.prl' file of one part of Qt, as 'libQt6Core.prl'
    for 'QtCore'."""
    return 'lib%s.prl' % part.replace('Qt', 'Qt6', 1)

  def getCompilerFlags(self, qtFolder: str) -> Paths:
    """
    Gives what 'clang++' is told on Linux. The folder of Qt's shared
    objects is of no use for it.

    Returns
    -------

    Paths
      '-fPIC', so the code can sit at any address;
      '-fvisibility=hidden', so the built file offers only what is
      marked for it, which is the rituals. Without it the functions
      the compiler makes from Qt's patterns leave their scrambled
      names in the file;
      '-fvisibility-inlines-hidden', so Qt's inline code leaves none
      either. The first flag does not reach it: Qt marks its classes
      as offered, and that mark covers their inline functions.
    """
    return ('-fPIC', '-fvisibility=hidden', '-fvisibility-inlines-hidden',)

  def buildsObjectiveC(self) -> bool:
    """No: Objective-C++ is for Apple's systems."""
    return False

  def getLinkerFlags(self, qtFolder: str) -> Paths:
    """
    Gives what the linker is told on Linux.

    Returns
    -------

    Paths
      '-Wl,--no-undefined', so a ritual calling a function that no Qt
      shared object offers stops the build, and not the first program
      that opens the built file;
      '-Wl,-rpath,' with the folder of Qt's shared objects, so the built
      file opens the Qt it was built against. Without it the built file
      looks only where the machine keeps its own shared objects, as
      '/usr/lib': a Qt installed elsewhere is not found there, and
      another Qt that is there would be opened instead;
      '-Wl,--version-script=' with the file 'linux_offers.map' beside
      this module, so the built file offers its rituals and nothing
      else. The C++ library of Linux marks some of its own functions to
      be offered whatever '-fvisibility=hidden' says, as those of
      'std::map' that a ritual file holding a QMap makes the compiler
      write out. On macOS and on Windows nothing of the kind gets out,
      and with this file nothing does here;
      '-Wl,--as-needed', so the built file names only the Qt shared
      objects it calls into. A function two of them offer by one name,
      as 'QBarSeries::count()' of QtCharts and of QtGraphs, is taken
      from the first one given, and the other is not named at all: the
      target file of a part gives its own part's shared object first.
    """
    here = os.path.dirname(os.path.abspath(__file__))
    offers = os.path.join(here, 'linux_offers.map')
    return (
        '-Wl,--no-undefined', '-Wl,-rpath,%s' % qtFolder,
        '-Wl,--version-script=%s' % offers, '-Wl,--as-needed',
    )

  def getKeptLibraries(self, outsideLibraries: Paths) -> Paths:
    """
    Gives zlib among the libraries outside Qt, as the line joining a
    built file names it before the Qt shared objects, between
    '-Wl,--no-as-needed' and '-Wl,--as-needed', so the built file names
    it whatever its own code calls; nothing when it is not among them.

    QtCore calls zlib, as 'uncompress', and so does QtNetwork. Qt's own
    installer builds QtGrpc with a copy of zlib in it, which offers
    'uncompress' and 'inflate' too. Under '-Wl,--as-needed' the linker
    lets go of zlib, which only Qt's shared objects call, and takes
    those functions from QtGrpc, so every built file named QtGrpc and
    no program could open one where QtGrpc is not installed. Named
    first and kept, zlib is where the linker finds them.
    """
    zlib = [path for path in outsideLibraries
            if os.path.basename(path).startswith('libz.so')]
    if not zlib:
      return ()
    return ('-Wl,--no-as-needed', zlib[0], '-Wl,--as-needed')

  def readOutsideLibraries(self, qtFile: str) -> Paths:
    """
    Gives the shared objects outside Qt that one Qt shared object needs,
    as its dynamic section names them, but the runtime of C and C++,
    which 'clang++' joins to by itself, by the full path the loader of
    this machine finds each at. The Qt shared object is opened for it,
    and the loader finds them as it would for a program: by the folders
    the Qt shared object names, where Qt's own installer puts ICU beside
    Qt, then by the folders of the machine. Each is then found among the
    files this process has open, by the name it gives itself.

    A full path, and not a '-l' flag, since the linker looks only in its
    own folders, which need not be those of the loader. Each is handed
    to the linker after '-Wl,--as-needed', so the target file names only
    those it calls into.

    Raises
    ------

    OSError
      The Qt shared object cannot be opened here.

    LookupError
      A shared object it needs is open under no file of that name.
    """
    needed, _ = self.readDynamicNames(qtFile)
    outside = [
        name for name in needed if not name.startswith(
            ('libQt6', *self.__runtime_names__))]
    if not outside:
      return ()
    ctypes.CDLL(qtFile)
    found = {}  # type: Dict[str, str]
    seen = set()
    with open('/proc/self/maps') as file:
      for line in file:
        #  A file is mapped in several pieces, one line each.
        fields = line.split(None, 5)
        path = fields[5].strip() if len(fields) == 6 else ''
        if not path.startswith('/') or path in seen:
          continue
        seen.add(path)
        try:
          _, ownName = self.readDynamicNames(path)
        except (OSError, ValueError, struct.error):
          #  This branch is reached by the following:
          #  - A file this process has open that is no shared object, as a
          #    file of the locale, or one gone since it was opened
          continue
        if ownName in outside and ownName not in found:
          found[ownName] = path
    for name in outside:
      if name not in found:
        infoSpec = """'%s' needs '%s', which this process has open under
        no file of that name."""
        raise LookupError(' '.join((infoSpec % (qtFile, name)).split()))
    return (*(found[name] for name in outside),)

  def prepareOpening(self, *qtFiles: str) -> None:
    """
    Opens the Qt shared object of the part, and of each part it sees
    first, by its full path, before the built file is opened. The built
    file carries the folder of the Qt it was built against, which on
    another machine is not there. Linux gives a built file what is open
    already when the name fits, so it uses this Qt, wherever it is.
    Each Qt shared object finds what it needs itself, in its own folder.
    A static library is joined into the built file, and is passed over.
    """
    for qtFile in qtFiles:
      if qtFile.endswith('.a'):
        continue
      mode = ctypes.RTLD_GLOBAL
      if self._sharesNames(qtFile):
        #  Its own names first: see 'getOpeningMode'.
        mode |= getattr(os, 'RTLD_DEEPBIND', 0)
      ctypes.CDLL(qtFile, mode=mode)

  def _sharesNames(self, qtFile: str) -> bool:
    """
    Says whether a Qt shared object is that of a part of
    '__name_sharing_parts__', or names one of them as needed, as that
    of QtGraphsWidgets names that of QtGraphs: it calls names another
    shared object of Qt defines too. A file that cannot be read as a
    shared object shares none.
    """
    sharing = {
        self.getQtFileName(part) for part in self.__name_sharing_parts__}
    try:
      needed, ownName = self.readDynamicNames(qtFile)
    except (OSError, ValueError, struct.error):
      return False
    return ownName in sharing or any(name in sharing for name in needed)

  def getOpeningMode(self, *qtFiles: str) -> int:
    """
    Gives 'os.RTLD_DEEPBIND' for the built file of a part that has one
    of '__name_sharing_parts__' among its Qt shared objects, and the
    usual mode of 'ctypes' for every other. A file opened with
    'RTLD_DEEPBIND' looks each name it calls up in itself and in the
    shared objects it names as needed, before it asks what else the
    process has open.

    QtCharts and QtGraphs each define 'QLineSeries', and QtGraphs and
    QtDataVisualization each define 'QBar3DSeries'. Linux has one list
    of names for the whole process, and 'prepareOpening' opens each Qt
    shared object for all of it, so a file gets the first of a name the
    process opened. With QtCharts opened first, the rituals of QtGraphs
    ran the code of QtCharts on objects of QtGraphs, and the program
    ended in a crash. The shared objects of Qt's own kit look their own
    tables up the same way, the table of the functions of a class and
    its list of methods: an object of QtGraphs then called through the
    table of QtCharts. So 'prepareOpening' opens the Qt shared objects
    of those parts with 'RTLD_DEEPBIND' as well, and each calls itself.
    Every other part is opened as it always was.

    What cutienator does not open, it does not mend: a QML plugin of one
    of these parts, which Qt opens itself, may still meet the other.

    A Python built against a C library that has no such mode, as musl,
    has no 'os.RTLD_DEEPBIND': the mode is then the usual one of
    'ctypes', and two such parts in one process stay as they were.

    Parameters
    ----------

    *qtFiles : str
      What 'prepareOpening' was handed for the same part.
    """
    if any(self._sharesNames(qtFile) for qtFile in qtFiles
           if not qtFile.endswith('.a')):
      return getattr(os, 'RTLD_DEEPBIND', ctypes.DEFAULT_MODE)
    return ctypes.DEFAULT_MODE

  def getUsualQtFolders(self) -> Paths:
    """
    Gives where a usual install of Qt keeps its shared objects on
    Linux: under '~/Qt' and '/opt/Qt', as Qt's own installer puts it,
    the newest version first, as '~/Qt/6.12.0/gcc_64/lib'; then, when
    none of those holds 'libQt6Core.so.6', the folder of it as the
    system's own search finds it, which is where a distribution installs
    it, as '/usr/lib'.

    The search opens that QtCore in this Python, and Linux then gives
    it to every file opened later that needs a QtCore, as the QtGui of
    another Qt. So it is made only when no folder of Qt's installer
    holds QtCore, and the folder found is the one taken: the first
    holding QtCore, as 'Summon.getQtSharedObjectFolder' takes it.
    """
    coreName = self.getQtFileName('QtCore')
    found = [
        os.path.join(folder, 'lib') for folder in self._findInstallerFolders(
            'gcc_64', '~/Qt', '/opt/Qt')]
    if any(os.path.exists(os.path.join(f, coreName)) for f in found):
      return (*(f for f in found if os.path.isdir(f)),)
    try:
      ctypes.CDLL(coreName)
    except OSError:
      return (*(f for f in found if os.path.isdir(f)),)
    #  The system's search opened it: its path is in the map of what
    #  this process has open, as the file the name leads to, as
    #  'libQt6Core.so.6.12.0' for 'libQt6Core.so.6'.
    with open('/proc/self/maps') as file:
      for line in file:
        path = line.split()[-1] if line.strip() else ''
        if os.path.basename(path).startswith(coreName):
          found.append(os.path.dirname(path))
          break
    return (*(f for f in found if os.path.isdir(f)),)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getQmlPluginFileName(self, pluginName: str) -> str:
    """Gives the file of a QML plugin of Qt, by the name its 'qmldir'
    gives after 'plugin', as 'libwaylandcompositorqtshellplugin.so' for
    'waylandcompositorqtshellplugin'. It lies in the plugin's folder in
    Qt's QML folder, beside its 'qmldir'."""
    return 'lib%s.so' % pluginName

  def getQmlPluginLinkWords(self, pluginFile: str) -> Paths:
    """
    Gives what the line joining a built file is told for a part of Qt
    that Qt builds as a QML plugin alone, as QtWaylandCompositorQtShell:
    the plugin, which offers the functions of the classes the part
    exports, as 'libwaylandcompositorqtshellplugin.so'.

    A plugin gives itself no name the loader knows it by: its dynamic
    section has no 'SONAME'. Handed by its full path, as a Qt shared
    object is, the built file would name it by that full path, which
    is not there on another machine. So it is named by its file name,
    which the built file then names, and found by its folder.

    Parameters
    ----------

    pluginFile : str
      The full path of the plugin.

    Returns
    -------

    Paths
      '-L' with the folder of the plugin, where the linker finds it;
      '-l:' with its file name, so the linker takes that very file and
      the built file names it by that name alone;
      '-Wl,-rpath,' with the folder of the plugin, where the built file
      finds it when opened. 'Rituals' opens the plugin first, as it
      opens the Qt shared objects; see 'prepareOpening'.
    """
    folder = os.path.dirname(os.path.abspath(pluginFile))
    return (
        '-L%s' % folder, '-l:%s' % os.path.basename(pluginFile),
        '-Wl,-rpath,%s' % folder,
    )
