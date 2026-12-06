"""Rituals opens cutienator's own shared objects and runs their
rituals."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import glob
import json
import os
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException

from . import Summon, System

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, FrozenSet, List, Optional, Set, Tuple

  Paths = Tuple[str, ...]
  Sigil = Tuple[str, ...]


class Rituals:
  """
  Runs the rituals of cutienator's own shared objects, one for each
  part of Qt. Everything is called on the class, since a program has
  one such shared object for each part.

    Rituals.summon()        # after a ritual file changed
    Rituals.callFrom('QtCore', 'ritual_ZNK7QObject6parentEv', address)
    Rituals.callFrom('QtGraphs', 'ritual_ZNK10QBarSeries5countEv', address)

  Terms
  -----

  - A ritual is one function of ours that Python can call, and that
    calls one Qt function. It is named 'ritual' followed by the
    compiler's own name for that Qt function, which has the types it
    takes packed into it: 'ritual_ZNK7QObject6parentEv' calls
    'QObject::parent()'. Its ritual file and its sigil file name it.
  - A ritual file is a C++ file holding rituals, in the ritual folder.
  - The sigil file of a ritual file lies beside it, under the same name
    with the ending '.json'. It holds one sigil for each ritual: one word
    for what comes back from it, then one word for each thing that goes
    into it. 'q_object.json' goes with 'q_object.cpp'.
  - The target file of a part is the shared object built from the
    ritual files of that part, as 'libcutienator_QtCore.so' from those
    of 'QtCoreRituals'.
  - Two parts may each have a class by one name, as QtCharts and
    QtGraphs each a 'QBarSeries', and so rituals by one name: each
    lies in the target file of its own part, which is joined to the
    shared object of that part of Qt first and opened by itself, so
    the one never sees the other. So a ritual is run only as a part
    sees it, with 'callFrom': its own, else that of the first part in
    its order; see 'getPartOrder'. No ritual is run by its name alone.
  - The sigil files of a part whose own header files would find
    another part's file by a bare name, as QtGraphs those of QtCharts,
    say under 'parts first' the parts that part sees first: itself,
    then the parts it needs, the nearest first. Its ritual files were
    made and checked that way, so its target file is built that way.

  You provide
  -----------

  Nothing at run time. To add rituals, put a ritual file and its sigil
  file into the ritual folder, then call 'summon'. The program
  'dev_tooling.RitualGenerator' writes the two together, from one plan,
  so they agree.

  Found for you
  -------------

  - 'getRitualFolder': the folder 'rituals' beside this module.
  - 'getRitualFiles': every C++ and Objective-C++ file in that folder.
  - 'getSigilFiles': the sigil file of each of them.
  - 'getSigils': every sigil of the sigil files of a part, under the name
    of its ritual.
  - 'getPartsOf': the parts whose sigil files list a ritual.
  - 'getPartOrder': the order a part sees the parts in.
  - 'getJoinedParts': the parts whose files of Qt the target file of a
    part is joined to.
  - 'getTargetFile': 'libcutienator_QtCore.so' beside that folder for
    'QtCore', and the same for each part.
  - 'getQtSharedObjects': the Qt shared objects the rituals call into.

  The words of a sigil
  ------------------

  - 'nothing': nothing comes back.
  - 'address': where a C++ object is. It crosses as an 'int', or as
    'None' for no object.
  - 'text': Qt's QString. It crosses as a plain 'str', both ways. For
    the call a C++ QString is made from the 'str', and removed again
    when the ritual has run. A QString coming back is read into a 'str'
    and removed.
  - 'chars': text as C has it. It goes in as 'bytes', or 'None'. It
    comes back as the address of its first character, an 'int', or
    'None' for no address, since C's text may hold zero bytes and only
    the cute function knows how long it is: it reads the bytes with
    'ctypes.string_at', to the end of the text or for the size it has.
  - A number goes by the name C++ has for it, as 'int', 'bool' and
    'long long', and 'size_t' for the number of that name.

  What to expect
  --------------

  - Nothing is compiled unless 'summon' is called. 'callFrom' refuses to
    run when the target file of the part is missing.
  - The target file of a part is opened at the first ritual of that
    part that is called, once.
  - A ritual that no sigil file lists raises 'LookupError' naming it,
    and so does one that several parts list and the part it is seen
    from sees none of.
  - A ritual a sigil file lists and the target file of its part does
    not offer is one the Qt of this machine has no function for: its
    ritual file has it between Qt's own '#if' lines, and they do not
    hold here. The target file opens all the same, and 'callFrom' raises
    'NotImplementedError' for that ritual alone, when it is called. See
    'getMissing'. So does a ritual 'summon' left out because the
    compiler or the linker refused it on this machine, with what they
    said; see 'getLeftOut'.
  - Anything but a 'str' in the place of text is refused here, with
    'TypeException'. No other wrong argument is caught here. C++ takes
    what it is given, and a wrong address ends the whole program.
  - Qt calls some functions itself while a ritual runs, as 'paintEvent'
    while 'app.exec()' runs, and such a function may be one a class of
    a program wrote in Python. An exception raised in it cannot travel
    up through C++. It is kept and raised by 'callFrom' as soon as the
    ritual Python was in returns. See 'keepException'.

  This class stands in for the metaclass that is planned to collect the
  shared objects.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  What each word of a sigil is to 'ctypes', which does the calling.
  #  'ctypes.c_void_p' means a number as wide as an address, and nothing
  #  more: it checks nothing and knows nothing of what the number is for.
  #  Text crosses as the address of a QString.
  #  Text as C has it comes back as its address, which 'c_char_p' would
  #  read into 'bytes' at once, cut at the first zero byte.
  __chars_given__ = ctypes.c_void_p
  __sigil_words__ = {
      'nothing': None,
      'address': ctypes.c_void_p,
      'text': ctypes.c_void_p,
      'chars': ctypes.c_char_p,
      'bool': ctypes.c_bool,
      'char': ctypes.c_char,
      'signed char': ctypes.c_byte,
      'unsigned char': ctypes.c_ubyte,
      'short': ctypes.c_short,
      'unsigned short': ctypes.c_ushort,
      'int': ctypes.c_int,
      'unsigned int': ctypes.c_uint,
      'long': ctypes.c_long,
      'unsigned long': ctypes.c_ulong,
      'long long': ctypes.c_longlong,
      'unsigned long long': ctypes.c_ulonglong,
      'size_t': ctypes.c_size_t,
      'float': ctypes.c_float,
      'double': ctypes.c_double,
  }  # type: Dict[str, Any]

  #  The four rituals of Qt's QString that a 'str' crosses by: the one
  #  making a QString from letters, the two reading one, and the one
  #  removing it.
  __text_make_ritual__ = 'ritual_ZN7QStringC1EPK5QCharx'
  __text_size_ritual__ = 'ritual_ZNK7QString4sizeEv'
  __text_data_ritual__ = 'ritual_ZNK7QString9constDataEv'
  __text_drop_ritual__ = 'ritual_ZN7QStringD1Ev'
  #  The ritual writing a text into a C++ QString that stays Qt's; see
  #  'writeText'.
  __text_assign_ritual__ = 'ritual_ZN7QString6assignE14QAnyStringView'

  #  How a QString keeps its letters: two bytes for each, in the order
  #  the machine keeps the bytes of a number.
  __text_encoding__ = dict(
      little='utf-16-le', big='utf-16-be',
  )[sys.byteorder]

  #  The parts of Qt that have cute classes, each a package of
  #  cutienator, found the first time they are asked for; see
  #  'getComponents'. The rituals call into more parts: see
  #  'getRitualParts'.
  __cute_parts__ = None  # type: Optional[Paths]

  #  The ritual of Qt's 'QCoreApplication::exit(int)', which tells the
  #  loop of events to stop. See 'keepException'.
  __loop_stop_ritual__ = 'ritual_ZN16QCoreApplication4exitEi'
  #  Qt's 'QThread::currentThread()' and 'QThread::loopLevel()', asking
  #  whether a loop runs before it is told to stop.
  __thread_ritual__ = 'ritual_ZN7QThread13currentThreadEv'
  __loop_level_ritual__ = 'ritual_ZNK7QThread9loopLevelEv'

  #  The exception a Python function raised while Qt was calling it,
  #  until it is raised where Python was. Kept on 'Rituals' itself and
  #  read off it by name, since a program has one. See 'keepException'.
  __kept_exception__ = None  # type: Optional[BaseException]

  #  What a Python function called by Qt gave back last. See 'keepGiven'.
  __kept_given__ = None  # type: Any

  #  Where the bytes go that rituals are handed while a cute object
  #  makes its C++ object, so that they live as long as that object; or
  #  None while no cute object is making one. See 'keepBytesIn'.
  __bytes_keeper__ = None  # type: Optional[List[Any]]

  #  The sigils of the sigil files of each part, under the name of each
  #  ritual, or None until they are read; the parts whose sigil files
  #  list each ritual; and what the sigil files of each part say under
  #  'parts first'. See '_createSigils'.
  __ritual_sigils__ = None  # type: Optional[Dict[str, Dict[str, Sigil]]]
  __ritual_parts__ = None  # type: Optional[Dict[str, Paths]]
  __parts_first__ = None  # type: Optional[Dict[str, Paths]]
  #  The ritual file that writes each ritual, by part and name.
  __ritual_files__ = None  # type: Optional[Dict[Tuple[str, str], str]]
  #  The parts each part of Qt needs, as Qt's own files name them; see
  #  'getQtDependencies'.
  __qt_dependencies__ = None  # type: Optional[Dict[str, Paths]]

  #  The key of the sigil files that names the parts a part sees first.
  __parts_first_key__ = 'parts first'

  #  The part of Qt whose target file has the rituals text crosses by,
  #  and the one that stops the loop of events.
  __text_part__ = 'QtCore'

  #  The opened target file of each part, once opened.
  __opened_targets__ = dict()  # type: Dict[str, ctypes.CDLL]
  #  For each opened part, the rituals its sigil files list and its
  #  target file does not offer; see 'getMissing'.
  __missing_rituals__ = dict()  # type: Dict[str, FrozenSet[str]]
  #  For each opened part, each ritual 'summon' left out of its target
  #  file, with the function it calls and why; see 'getLeftOut'.
  __left_out_rituals__ = dict()  # type: Dict[str, Dict[str, Any]]
  #  The part 'callFrom' found for a ritual several parts list, under
  #  the part it was seen from and the name of the ritual.
  __seen_parts__ = dict()  # type: Dict[Tuple[str, str], str]

  #  The texts a program was started with, each time they were handed to
  #  Qt, kept so that Python never removes them.
  __start_texts__ = []  # type: List[Any]

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def getRitualFolder(cls) -> str:
    """
    Gives the folder holding the ritual files.

    Found for you: it is the folder 'rituals' beside this module. The
    ritual files of each part of Qt lie in a folder of their own in it,
    named after the part, as 'QtCoreRituals' and 'QtNetworkRituals'.
    See 'getPartFolder' and 'getRitualParts'.
    """
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, 'rituals')

  @classmethod
  def getPartFolder(cls, partName: str) -> str:
    """
    Gives the folder holding the ritual files of one part of Qt.

    Parameters
    ----------

    partName : str
      The part of Qt, as 'QtCore'.

    Returns
    -------

    str
      The full path, ending in 'rituals/QtCoreRituals' for 'QtCore'.
      Having the path does not mean the folder is there.
    """
    return os.path.join(cls.getRitualFolder(), '%sRituals' % partName)

  @classmethod
  def getRitualFiles(cls) -> Paths:
    """
    Gives every ritual file of the package. 'summon' compiles those of
    the parts the Qt of this machine has; see 'getBuiltRitualFiles'.

    Found for you: every file ending in '.cpp', and in '.mm' for one of
    Objective-C++, in the folder of a part of Qt in the ritual folder,
    in alphabetical order. Putting a file there is all it takes. One of
    Objective-C++ is compiled only where 'System.buildsObjectiveC'
    says so; its sigils are read everywhere.

    Returns
    -------

    Paths
      A 'Tuple[str, ...]' of full paths.
    """
    folder = os.path.join(cls.getRitualFolder(), '*Rituals')
    found = [
        *glob.glob(os.path.join(folder, '*.cpp')),
        *glob.glob(os.path.join(folder, '*.mm'))]
    return (*sorted(found),)

  @classmethod
  def getBuiltRitualFiles(cls) -> Paths:
    """
    Gives the ritual files that 'summon' compiles: those of
    'getRitualFiles' of the parts the Qt of this machine has, as
    'getInstalledParts' finds them. Those of a part it lacks, as Qt3D
    where it is not installed, are left out, and their rituals raise
    when called; see 'callFrom'.
    """
    installed = {*cls.getInstalledParts()}
    return (*(
        path for path in cls.getRitualFiles()
        if cls._getPartOf(path) in installed),)

  @classmethod
  def getPartRitualFiles(cls, partName: str) -> Paths:
    """Gives the ritual files of one part of Qt, as those of
    'getRitualFiles' in the folder 'QtCoreRituals' for 'QtCore', in
    alphabetical order. A part with no such folder has none."""
    folder = cls.getPartFolder(partName)
    found = [
        *glob.glob(os.path.join(folder, '*.cpp')),
        *glob.glob(os.path.join(folder, '*.mm'))]
    return (*sorted(found),)

  @classmethod
  def getPartCompiledFiles(cls, partName: str) -> Paths:
    """Gives the ritual files of one part that this machine compiles:
    those of 'getPartRitualFiles', but for those of Objective-C++ where
    the system builds none; see 'System.buildsObjectiveC'."""
    objective = System.getHere().buildsObjectiveC()
    return (*(
        path for path in cls.getPartRitualFiles(partName)
        if objective or not path.endswith('.mm')),)

  @staticmethod
  def _getPartOf(ritualFile: str) -> str:
    """Gives the part of Qt a ritual file is of, as 'QtCore' for
    '.../QtCoreRituals/q_object.cpp'."""
    return os.path.basename(os.path.dirname(ritualFile))[:-len('Rituals')]

  @classmethod
  def getTargetFile(cls, partName: str) -> str:
    """
    Gives the path of cutienator's own shared object of one part of
    Qt, built from the ritual files of that part.

    Found for you: 'libcutienator_QtCore.so' beside the ritual folder
    for 'QtCore', so that nothing built lies among the ritual files.
    Having the path does not mean the file is there; 'summon' makes it.

    Raises
    ------

    TypeException
      'partName' is not a 'str'.
    """
    if not isinstance(partName, str):
      raise TypeException('partName', partName, str)
    here = os.path.dirname(cls.getRitualFolder())
    return os.path.join(here, 'libcutienator_%s.so' % partName)

  @classmethod
  def getTargetFiles(cls) -> Paths:
    """Gives the target file of each part 'summon' builds one for: each
    part of 'getInstalledParts' that has ritual files, in that
    order."""
    return (*(cls.getTargetFile(part) for part in cls.getBuiltParts()),)

  @classmethod
  def getBuiltParts(cls) -> Paths:
    """Gives the parts of 'getInstalledParts' that have ritual files,
    in that order: those 'summon' builds a target file for."""
    built = {cls._getPartOf(path) for path in cls.getBuiltRitualFiles()}
    return (*(part for part in cls.getInstalledParts() if part in built),)

  @classmethod
  def getComponents(cls) -> Paths:
    """
    Gives the parts of Qt that have cute classes, as 'QtCore', in
    alphabetical order. Each is a package of cutienator, holding the
    cute classes of that part. The rituals may call into more parts;
    see 'getRitualParts'.

    Found for you, the first time it is asked for: each folder of the
    package 'cutienator' named after a part of Qt, as 'QtCore' or
    'Qt3DCore', that is a package itself, with its '__init__.py'. So a
    part whose package the dev tooling wrote counts at once, and nobody
    lists the parts by hand.
    """
    if cls.__cute_parts__ is None:
      here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
      cls.__cute_parts__ = (*(
          name for name in sorted(os.listdir(here))
          if name.startswith('Qt')
          and os.path.isfile(os.path.join(here, name, '__init__.py'))),)
    return cls.__cute_parts__

  @classmethod
  def getRitualParts(cls) -> Paths:
    """
    Gives the parts of Qt the rituals call into, as 'QtCore', in
    alphabetical order.

    Found for you: one for each folder of the ritual folder named
    after a part, as 'QtNetworkRituals' for 'QtNetwork'. The shared
    object of each is linked to cutienator's own; see
    'getQtSharedObjects'.
    """
    pattern = os.path.join(cls.getRitualFolder(), 'Qt*Rituals')
    found = []  # type: List[str]
    for folder in glob.glob(pattern):
      if os.path.isdir(folder):
        found.append(os.path.basename(folder)[:-len('Rituals')])
    #  By the names of the parts, as the dev tooling orders them:
    #  'QtCharts' before 'QtChartsQml', whose folders are the other way.
    return (*sorted(found),)

  @classmethod
  def getInstalledParts(cls) -> Paths:
    """
    Gives the parts of 'getRitualParts' the Qt of this machine has, in
    the same order: its shared object, or its static library for a
    part Qt builds as one, as ActiveQt's 'QtAxContainer', is in the
    folder where Qt keeps them, or, for a part of header files alone
    as QtUiPlugin, its folder of header files is in Qt's header folder.
    The ritual files of the others are not built here.
    """
    try:
      headers = Summon.getQtHeaderFolder()
    except FileNotFoundError:
      #  No 'qmake6', so no development files of Qt: a part of header
      #  files alone, which only a build needs, does not count.
      headers = None
    found = []  # type: List[str]
    for part in cls.getRitualParts():
      if cls._findQtFile(part) is not None:
        found.append(part)
      elif headers is not None and os.path.isdir(
          os.path.join(headers, part)):
        found.append(part)
    return (*found,)

  @classmethod
  def _findQtFile(cls, part: str) -> Optional[str]:
    """Gives the path of the file of a part of Qt the linker is
    handed: its shared object, else its static library, or None when
    this machine has neither."""
    folder = Summon.getQtSharedObjectFolder()
    system = System.getHere()
    for name in (system.getQtFileName(part),
                 system.getQtStaticFileName(part)):
      path = os.path.join(folder, name)
      if os.path.exists(path):
        return path
    return None

  @staticmethod
  def _findBuiltQtVersion(target: str) -> Optional[str]:
    """
    Gives the version of Qt a target file was built against, as
    '6.12.0', or None when the file does not say.

    Qt names a few of its private functions by its exact version, as
    'QObjectPrivate::QObjectPrivate(QtPrivate_6_12_0)', so that a file
    built against one version of Qt is refused by every other. A target
    file calling one carries that name among the names it needs, on
    every system, and it is read from there.
    """
    with open(target, 'rb') as file:
      found = re.search(rb'QtPrivate_(\d+)_(\d+)_(\d+)', file.read())
    if found is None:
      return None
    return '.'.join(word.decode() for word in found.groups())

  @classmethod
  def _findRunningQtVersion(cls) -> Optional[str]:
    """Gives the version of the Qt of this machine, as '6.12.1', as
    'qVersion' of its QtCore says it, or None when there is no QtCore
    here that can be opened and asked."""
    path = cls._findQtFile('QtCore')
    if path is None:
      return None
    try:
      asked = ctypes.CDLL(path).qVersion
    except (OSError, AttributeError):
      return None
    asked.restype = ctypes.c_char_p
    asked.argtypes = []
    return asked().decode()

  @classmethod
  def getQtSharedObjects(cls) -> Paths:
    """
    Gives the Qt shared objects the rituals call into.

    Found for you: the file of each part of 'getInstalledParts' that
    has one, in the folder where Qt keeps its shared objects. 'System'
    gives the name the file has on the system Python runs on, which on
    Linux is 'libQt6Core.so.6' for 'QtCore'. A part of header files
    alone, as QtUiPlugin, has none.

    Returns
    -------

    Paths
      A 'Tuple[str, ...]' of full paths.
    """
    return cls._findSharedObjects(cls.getInstalledParts())

  @classmethod
  def _findSharedObjects(cls, partNames: Paths) -> Paths:
    """Gives the Qt shared object, or the static library, of each part
    named that has one here, in the order named; see '_findQtFile'."""
    paths = (cls._findQtFile(part) for part in partNames)
    return (*(path for path in paths if path is not None),)

  @classmethod
  def getPartsFirst(cls, partName: str) -> Paths:
    """
    Gives the parts a part of Qt sees first, as the sigil files of its
    ritual files name them under 'parts first': itself, then the parts
    it needs, the nearest first. Only a part whose own header files
    would find another part's file by a bare name has them, as
    QtGraphs, which would find QtCharts' 'qabstractseries_p.h'. For
    any other part it is empty.

    Raises
    ------

    LookupError
      The ritual folder has no folder of that part.
    """
    cls.getSigils(partName)
    return cls.__parts_first__[partName]

  @classmethod
  def getPartOrder(cls, partName: str) -> Paths:
    """
    Gives the order a part of Qt sees the parts in: the part itself,
    then those of 'getPartsFirst', then the other parts of
    'getInstalledParts', in alphabetical order. The target file of the
    part is joined to the files of Qt of 'getJoinedParts' in that
    order, so a function two of them offer by one name is taken from
    the first; and 'callFrom' finds a ritual several parts list by it.

    Raises
    ------

    LookupError
      The ritual folder has no folder of that part.
    """
    order = [partName]
    for part in (*cls.getPartsFirst(partName), *cls.getInstalledParts()):
      if part not in order:
        order.append(part)
    return (*order,)

  @classmethod
  def getJoinedParts(cls, partName: str) -> Paths:
    """
    Gives the parts of Qt whose files the target file of a part is
    joined to, in the order of 'getPartOrder': every part installed here
    that Qt builds as a shared object, and of those Qt builds as a
    static library only the part itself and the parts it needs, those
    of 'getPartsFirst' and 'getQtDependencies'.

    A shared object brings only what the target file takes from it. A
    static library is built into the target file, and may need what
    only a program gives: ActiveQt's 'QtAxServer' on Windows needs
    'qax_instantiate', which a program serving ActiveX writes, and
    which here only the ritual files of 'QtAxServer' write. Joined to
    the target file of any other part, it refused the join.

    Raises
    ------

    LookupError
      The ritual folder has no folder of that part.
    """
    folder = Summon.getQtSharedObjectFolder()
    system = System.getHere()
    needed = (partName, *cls.getPartsFirst(partName),
              *cls.getQtDependencies(partName))
    joined = []  # type: List[str]
    for part in cls.getPartOrder(partName):
      if cls._findQtFile(part) is None:
        continue
      if part not in needed and system.isQtStaticLibrary(folder, part):
        continue
      joined.append(part)
    return (*joined,)

  @classmethod
  def getPartSharedObjects(cls, partName: str) -> Paths:
    """Gives the files of Qt the target file of a part is joined to:
    the shared object, or the static library, of each part of
    'getJoinedParts', in that order."""
    return cls._findSharedObjects(cls.getJoinedParts(partName))

  @classmethod
  def getPartStaticDependencies(cls, partName: str) -> Paths:
    """
    Gives what the target file of a part is joined to beside its files
    of Qt: for each part of 'getJoinedParts' that Qt builds as a static
    library, what its '.prl' file lists, as 'System.
    readStaticDependencies' reads it, each word once, in that order.
    Empty when no such part is joined.
    """
    folder = Summon.getQtSharedObjectFolder()
    system = System.getHere()
    words = []  # type: List[str]
    for part in cls.getJoinedParts(partName):
      for word in system.readStaticDependencies(folder, part):
        if word == '-framework' or word not in words or (
            words and words[-1] == '-framework'):
          words.append(word)
    return (*words,)

  @classmethod
  def getPartOutsideLibraries(cls, partName: str) -> Paths:
    """
    Gives the libraries outside Qt the target file of a part is joined
    to last: for the part itself and each part of 'getQtDependencies',
    whose code its ritual files may carry copies of, what the Qt shared
    object of that part calls into, as 'System.readOutsideLibraries'
    finds it, each library once, in that order. A part Qt builds as a
    static library, or one this machine lacks, gives none.
    """
    system = System.getHere()
    paths = []  # type: List[str]
    for part in (partName, *cls.getQtDependencies(partName)):
      qtFile = cls._findQtFile(part)
      if qtFile is None or qtFile.endswith(
          system.getQtStaticFileName(part)):
        continue
      for path in system.readOutsideLibraries(qtFile):
        if path not in paths:
          paths.append(path)
    return (*paths,)

  @classmethod
  def getPartComponents(cls, partName: str) -> Paths:
    """
    Gives the parts the build of the target file of a part looks in
    the folders of the headers of, in this order, as Qt looks when it
    builds the part itself: the part, then those of 'getPartsFirst',
    then those of 'getQtDependencies', the parts it needs, nearest
    first; then, last, every other folder of Qt's header folder, in
    alphabetical order, so that a header no file of Qt names is found
    all the same.

    Two parts may each have a header of one name. A header names
    another by its name alone, as QtCore's 'qabstractanimation_p.h'
    names '<qabstractanimation.h>', and means the one of its own part
    or of a part it needs: here QtCore's, not the one of that name
    Qt3DAnimation has, which the alphabet would put first. The build
    leaves out a folder that is not there; see
    'Summon.getPrivateIncludeFolders'.
    """
    names = sorted(os.listdir(Summon.getQtHeaderFolder()))
    order = [partName]
    for name in (*cls.getPartsFirst(partName),
                 *cls.getQtDependencies(partName), *names):
      if name not in order:
        order.append(name)
    return (*order,)

  @classmethod
  def getQtDependencies(cls, partName: str) -> Paths:
    """
    Gives the parts a part of Qt needs, nearest first, as the files of
    the Qt of this machine name them: what 'readQtModules' reads of
    'Summon.getQtModuleFolder'. A part Qt names in no such file, as
    one Qt builds as a QML plugin alone, needs none.

    Read at the first call and kept for every part.
    """
    if cls.__qt_dependencies__ is None:
      cls.__qt_dependencies__ = cls.readQtModules(
          Summon.getQtModuleFolder())
    return cls.__qt_dependencies__.get(partName, ())

  @staticmethod
  def readQtModules(folder: str) -> Dict[str, Paths]:
    """
    Reads the files Qt describes its parts in for 'qmake6', each
    'qt_lib_*.pri' of the folder, and gives, for each part, the parts it
    needs, nearest first.

    Each file describes one part, or the private side of one, under a
    name of Qt's own, as 'quick3dutils' and 'quick3dutils_private':

      QT.quick3dutils_private.name = QtQuick3DUtils
      QT.quick3dutils_private.depends = core_private gui_private ...
      QT.quick3dutils.run_depends = ...

    'depends' names what the part's headers need, 'run_depends' what
    the part itself was built with. Both count, the part's own lines
    and those of its private side: the ritual files take its private
    headers too. The parts are walked from the nearest outwards, the
    way 'qmake6' puts the folders of a program's headers in order.

    Parameters
    ----------

    folder : str
      The folder, as 'Summon.getQtModuleFolder' gives it.

    Returns
    -------

    Dict[str, Paths]
      For each part, as 'QtQuick3DUtils', the parts it needs, without
      itself.
    """
    names = dict()  # type: Dict[str, str]
    needs = dict()  # type: Dict[str, List[str]]
    for path in sorted(glob.glob(os.path.join(folder, 'qt_lib_*.pri'))):
      with open(path, encoding='utf-8') as file:
        for line in file:
          key, _, value = line.partition('=')
          words = key.strip().split('.')
          if len(words) != 3 or words[0] != 'QT':
            continue
          module, what = words[1], words[2]
          if what == 'name':
            names[module] = value.strip()
          elif what in ('depends', 'run_depends'):
            needs.setdefault(module, []).extend(value.split())
    found = dict()  # type: Dict[str, Paths]
    for partName in sorted(set(names.values())):
      waiting = [m for m in sorted(names) if names[m] == partName]
      seen, order = set(waiting), []
      while waiting:
        module = waiting.pop(0)
        for need in needs.get(module, ()):
          if need in seen:
            continue
          seen.add(need)
          waiting.append(need)
          #  A name no file describes has no headers to look in.
          name = names.get(need)
          if name is not None and name != partName and name not in order:
            order.append(name)
      found[partName] = (*order,)
    return found

  @classmethod
  def getSigilFiles(cls) -> Paths:
    """
    Gives the sigil file of each ritual file, in the order of
    'getRitualFiles'.

    Found for you: the path of the ritual file with '.json' in the place
    of '.cpp'. Having the path does not mean the file is there.

    Returns
    -------

    Paths
      A 'Tuple[str, ...]' of full paths.
    """
    stems = (os.path.splitext(path)[0] for path in cls.getRitualFiles())
    return (*('%s.json' % stem for stem in stems),)

  @classmethod
  def _createSigils(cls) -> None:
    """
    Reads every sigil file and keeps the sigils, part by part.

    Raises
    ------

    FileNotFoundError
      A ritual file has no sigil file beside it.

    ValueError
      A sigil holds a word that is none of the words of a sigil, two sigil
      files of one part list one ritual, or the sigil files of one part
      do not all say the same under 'parts first'.
    """
    sigils = dict()  # type: Dict[str, Dict[str, Sigil]]
    writtenBy = dict()  # type: Dict[Tuple[str, str], str]
    named = dict()  # type: Dict[str, List[str]]
    partsFirst = dict()  # type: Dict[str, Paths]
    saidBy = dict()  # type: Dict[str, str]
    key = cls.__parts_first_key__
    for partName in cls.getRitualParts():
      sigils[partName] = dict()
      for ritualFile in cls.getPartRitualFiles(partName):
        sigilFile = '%s.json' % os.path.splitext(ritualFile)[0]
        if not os.path.isfile(sigilFile):
          infoSpec = """The ritual file '%s' has no sigil file '%s'
          beside it. 'dev_tooling.RitualGenerator' writes the two
          together."""
          info = infoSpec % (ritualFile, os.path.basename(sigilFile))
          raise FileNotFoundError(' '.join(info.split()))
        with open(sigilFile) as file:
          written = json.load(file)
        said = (*written.get(key, ()),)
        if partName not in partsFirst:
          partsFirst[partName], saidBy[partName] = said, sigilFile
        elif said != partsFirst[partName]:
          infoSpec = """The sigil files '%s' and '%s' of %s say different
          things under '%s': the ritual files of a part are made with
          one order of the parts, and are written again together."""
          info = infoSpec % (saidBy[partName], sigilFile, partName, key)
          raise ValueError(' '.join(info.split()))
        for name, sigil in written['sigils'].items():
          for word in sigil:
            if word not in cls.__sigil_words__:
              infoSpec = """The sigil of '%s' in '%s' holds '%s', which is
              no word of a sigil. The words are: %s."""
              words = ', '.join(cls.__sigil_words__)
              info = infoSpec % (name, sigilFile, word, words)
              raise ValueError(' '.join(info.split()))
          if name in sigils[partName]:
            infoSpec = """The ritual '%s' is listed a second time in %s,
            in '%s'."""
            info = infoSpec % (name, partName, sigilFile)
            raise ValueError(' '.join(info.split()))
          sigils[partName][name] = (*sigil,)
          writtenBy[partName, name] = ritualFile
          named.setdefault(name, []).append(partName)
      partsFirst.setdefault(partName, ())
    cls.__parts_first__ = partsFirst
    cls.__ritual_parts__ = {
        name: (*parts,) for name, parts in named.items()}
    cls.__ritual_sigils__ = sigils
    cls.__ritual_files__ = writtenBy

  @classmethod
  def getSigils(cls, partName: str, **kwargs) -> Dict[str, Sigil]:
    """
    Gives the sigil of every ritual the sigil files of one part of Qt
    list, under the name of the ritual.

    Found for you: the sigil files are read at the first call, and the
    sigils are kept. The keyword is for the method's own use.

    Parameters
    ----------

    partName : str
      The part of Qt, as 'QtCore'.

    Returns
    -------

    Dict[str, Sigil]
      A 'Dict[str, Tuple[str, ...]]'. Under
      'ritual_ZN7QObject12blockSignalsEb' the sigils of QtCore hold
      ('bool', 'address', 'bool'): a 'bool' comes back, and the address
      of the object and a 'bool' go in.

    Raises
    ------

    LookupError
      The ritual folder has no folder of that part.

    FileNotFoundError
      A ritual file has no sigil file beside it.

    ValueError
      A sigil file holds a word that is no word of a sigil, or lists a
      ritual another sigil file of its part lists; see '_createSigils'.
    """
    if cls.__ritual_sigils__ is None:
      if kwargs.get('_recursion', False):
        raise RecursionError
      cls._createSigils()
      return cls.getSigils(partName, _recursion=True)
    if partName not in cls.__ritual_sigils__:
      infoSpec = """The ritual folder '%s' has no folder of ritual files
      of a part named '%s'."""
      info = infoSpec % (cls.getRitualFolder(), partName)
      raise LookupError(' '.join(info.split()))
    return cls.__ritual_sigils__[partName]

  @classmethod
  def getPartsOf(cls, ritualName: str) -> Paths:
    """
    Gives the parts of Qt whose sigil files list a ritual, in
    alphabetical order: one for most, as 'QtCore' for
    'ritual_ZNK7QObject6parentEv', two for a ritual of a class two
    parts each have, and none for a name no sigil file lists.
    """
    if cls.__ritual_parts__ is None:
      cls._createSigils()
    return cls.__ritual_parts__.get(ritualName, ())

  @classmethod
  def getRitualFileOf(cls, partName: str, ritualName: str) -> str:
    """
    Gives the ritual file of one part that holds a ritual: the file
    beside the sigil file listing it, as '.../QtCoreRituals/q_object.cpp'
    for 'ritual_ZNK7QObject6parentEv' of 'QtCore'.

    Raises
    ------

    LookupError
      The sigil files of that part list no such ritual.
    """
    if cls.__ritual_files__ is None:
      cls._createSigils()
    ritualFile = cls.__ritual_files__.get((partName, ritualName))
    if ritualFile is None:
      infoSpec = """The sigil files of %s list no ritual named '%s'."""
      raise LookupError(infoSpec % (partName, ritualName))
    return ritualFile

  @classmethod
  def getRitualNames(cls) -> Tuple[str, ...]:
    """Gives the name of every ritual the sigil files list, once each,
    part by part in alphabetical order."""
    if cls.__ritual_parts__ is None:
      cls._createSigils()
    return (*cls.__ritual_parts__,)

  @classmethod
  def isStale(cls) -> bool:
    """
    Says whether 'summon' has to be called before every ritual can run.

    Returns
    -------

    bool
      True when the target file of a part of 'getBuiltParts' is
      missing, or when a ritual file of that part was changed after
      its target file was made.
    """
    for partName in cls.getBuiltParts():
      target = cls.getTargetFile(partName)
      if not os.path.isfile(target):
        return True
      made = os.path.getmtime(target)
      for ritualFile in cls.getPartCompiledFiles(partName):
        if os.path.getmtime(ritualFile) > made:
          return True
    return False

  @classmethod
  def _checkTextRituals(cls, partName: str) -> None:
    """
    Makes sure text can cross for the rituals of a part: when one of
    them takes or gives text, the four rituals of Qt's QString that
    text crosses by must be listed in the sigil files of QtCore, whose
    target file runs them. Without them a 'str' could be handed to
    C++ and never be made into a QString.

    Raises
    ------

    LookupError
      A ritual of the part takes or gives text, and one of the four is
      not listed for QtCore.
    """
    sigils = cls.getSigils(partName)
    if not any('text' in sigil for sigil in sigils.values()):
      return
    textPart = cls.__text_part__
    for name in cls._getTextRituals():
      if textPart not in cls.getPartsOf(name):
        infoSpec = """A ritual of %s takes or gives text, and the ritual
        '%s' that text crosses by is listed in no sigil file of %s. The
        ritual file of Qt's QString is missing from '%s'."""
        info = infoSpec % (
            partName, name, textPart, cls.getPartFolder(textPart))
        raise LookupError(' '.join(info.split()))

  @classmethod
  def _createOpened(cls, partName: str) -> None:
    """Opens the target file of a part and readies every ritual its
    sigil files list."""
    sigils = cls.getSigils(partName)
    cls._checkTextRituals(partName)
    if partName not in cls.getInstalledParts():
      infoSpec = """%s is not installed here, so there is no target file
      of it to open, and its rituals cannot run."""
      raise LookupError(' '.join((infoSpec % partName).split()))
    target = cls.getTargetFile(partName)
    if not os.path.isfile(target):
      infoSpec = """The shared object '%s' is missing. Call
      'Rituals.summon()' first."""
      raise FileNotFoundError(' '.join((infoSpec % target).split()))
    #  The Qt of this machine is opened first, where it is: the shared
    #  object of the part and of each part it sees first. Each of them
    #  finds what it needs itself.
    seen = (*cls.getPartsFirst(partName), partName)
    qtFiles = cls._findSharedObjects(seen)
    System.getHere().prepareOpening(*dict.fromkeys(qtFiles))
    try:
      opened = ctypes.CDLL(target)
    except OSError as refusal:
      #  Qt names a few private functions by its exact version, so a
      #  target file built against another version is refused. Then it
      #  is said so, as the system's words do not say it, and on
      #  Windows do not even name the function.
      built = cls._findBuiltQtVersion(target)
      running = None if built is None else cls._findRunningQtVersion()
      if running is None or running == built:
        raise
      infoSpec = """The target file '%s' was built against Qt %s, and
      this machine runs Qt %s. Qt names some of its private functions
      by its exact version, so a target file built against one version
      opens with no other. Build it again here, by 'Rituals.summon()',
      or by 'python bin/check_summon.py REPORT_FILE %s'. Opening it,
      the system said: %s"""
      info = infoSpec % (target, built, running, partName, refusal)
      raise OSError(' '.join(info.split())) from refusal
    words = cls.__sigil_words__
    missing = set()  # type: Set[str]
    for name, (gives, *takes) in sigils.items():
      try:
        ritual = getattr(opened, name)
      except AttributeError:
        #  Its ritual file has it between Qt's own '#if' lines, which
        #  do not hold for the Qt of this machine. It raises when
        #  called.
        missing.add(name)
        continue
      if gives == 'chars':
        ritual.restype = cls.__chars_given__
      else:
        ritual.restype = words[gives]
      ritual.argtypes = [words[take] for take in takes]
    if partName == cls.__text_part__:
      for name in cls._getTextRituals():
        if name in missing:
          infoSpec = """The ritual '%s', by which text crosses, is listed
          in a sigil file, and '%s' does not offer it."""
          info = infoSpec % (name, target)
          raise LookupError(' '.join(info.split()))
    cls.__missing_rituals__[partName] = frozenset(missing)
    cls.__left_out_rituals__[partName] = cls.getLeftOut(partName)
    cls.__opened_targets__[partName] = opened

  @classmethod
  def _getTextRituals(cls) -> Tuple[str, ...]:
    """Gives the names of the four rituals that text crosses by."""
    return (
        cls.__text_make_ritual__, cls.__text_size_ritual__,
        cls.__text_data_ritual__, cls.__text_drop_ritual__,
    )

  @classmethod
  def getOpened(cls, partName: str, **kwargs) -> ctypes.CDLL:
    """
    Gives the opened target file of one part of Qt.

    Found for you: it is opened at the first call for that part and
    kept. The keyword is for the method's own use. 'callFrom' is the
    usual way in, and this is here for what 'callFrom' does not cover.

    Parameters
    ----------

    partName : str
      The part of Qt, as 'QtCore'.

    Raises
    ------

    FileNotFoundError
      The target file is missing.

    OSError
      The system refused to open the target file. When it was built
      against another version of Qt than this machine runs, as after an
      update of Qt, it says so, and how to build it again.

    LookupError
      The ritual folder has no folder of that part, or the part is not
      installed here; or text is taken or given and the rituals of Qt's
      QString are not listed for QtCore, or not offered by its target
      file.
    """
    opened = cls.__opened_targets__.get(partName, None)
    if opened is None:
      if kwargs.get('_recursion', False):
        raise RecursionError
      cls._createOpened(partName)
      return cls.getOpened(partName, _recursion=True)
    return opened

  @classmethod
  def getMissing(cls, partName: str) -> FrozenSet[str]:
    """
    Gives the name of every ritual the sigil files of one part of Qt
    list and the Qt of this machine has no function for. For a part
    not installed here, which 'summon' leaves out, that is every one of
    them. For one installed, those its target file does not offer:
    their ritual files have them between Qt's own '#if' lines, which
    do not hold here, so 'summon' compiled them out; or the compiler or
    the linker refused them here, and 'summon' left them out, as
    'getLeftOut' says.

    Found for you: for an installed part, when its target file is
    opened, as 'getOpened' does.

    Raises
    ------

    LookupError
      The ritual folder has no folder of that part.
    """
    sigils = cls.getSigils(partName)
    if partName not in cls.getInstalledParts():
      return frozenset(sigils)
    cls.getOpened(partName)
    return cls.__missing_rituals__[partName]

  @classmethod
  def getLeftOut(cls, partName: str) -> Dict[str, Tuple[str, str]]:
    """
    Gives each ritual of one part of Qt that 'summon' left out of its
    target file on this machine, because the compiler or the linker
    refused it here: its name, with the function it calls and what the
    compiler or the linker said. Each raises 'NotImplementedError' when
    called; every other ritual of its ritual file runs. Read from the
    left-out file beside the target file, which 'Summon' writes; empty
    when there is none.
    """
    target = cls.getTargetFile(partName)
    return Summon.readLeftOut(Summon.getLeftOutFileOf(target))

  @classmethod
  def hasKeptException(cls) -> bool:
    """
    Says whether an exception is kept that is still to be raised.

    Found for you: 'keepException' keeps one, and 'callFrom' raises it and
    keeps it no more. While one is kept, no further Python function is
    asked by Qt.
    """
    return False if Rituals.__kept_exception__ is None else True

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

  @classmethod
  def keepStartTexts(cls, texts: Any) -> Tuple[int, int]:
    """
    Gives what Qt takes for the texts a program was started with, as
    'sys.argv': the address of their count, and the address of the
    first of them as C has text.

    Qt's application reads both for as long as it lives, and may change
    them. So they are kept here for as long as Python runs.

    Parameters
    ----------

    texts : Any
      A list or tuple of 'str'.

    Returns
    -------

    Tuple[int, int]
      The two addresses, in the order Qt takes them.

    Raises
    ------

    TypeException
      'texts' is no list or tuple, or one of them is not a 'str'.
    """
    if not isinstance(texts, (list, tuple)):
      raise TypeException('texts', texts, list, tuple)
    encoded = []
    for text in texts:
      if not isinstance(text, str):
        raise TypeException('text', text, str)
      encoded.append(text.encode())
    count = ctypes.c_int(len(encoded))
    #  C ends such a sigil of texts with one that is nowhere.
    sigil = (ctypes.c_char_p * (len(encoded) + 1))(*encoded, None)
    cls.__start_texts__.append((count, sigil))
    return ctypes.addressof(count), ctypes.addressof(sigil)

  @classmethod
  def _makeText(cls, text: Any) -> int:
    """
    Makes a C++ QString holding the letters of a 'str', and gives its
    address. Whoever calls this removes the QString with '_dropText'.

    Every 'str' can be made into one, also one holding half of a pair
    of surrogates, which a QString may hold as well.

    Raises
    ------

    TypeException
      'text' is not a 'str'.
    """
    if not isinstance(text, str):
      raise TypeException('text', text, str)
    letters = text.encode(cls.__text_encoding__, 'surrogatepass')
    make = getattr(
        cls.getOpened(cls.__text_part__), cls.__text_make_ritual__)
    return make(letters, len(letters) // 2)

  @classmethod
  def _readText(cls, address: int) -> str:
    """Gives the letters of the C++ QString at an address as a 'str'."""
    opened = cls.getOpened(cls.__text_part__)
    size = getattr(opened, cls.__text_size_ritual__)(address)
    data = getattr(opened, cls.__text_data_ritual__)(address)
    letters = ctypes.string_at(data, 2 * size)
    return letters.decode(cls.__text_encoding__, 'surrogatepass')

  @classmethod
  def _dropText(cls, address: int) -> None:
    """Removes the C++ QString at an address, which '_makeText' or a
    ritual giving text made for this one call."""
    drop = cls.__text_drop_ritual__
    getattr(cls.getOpened(cls.__text_part__), drop)(address)

  @classmethod
  def _callWithText(cls, ritual: Any, sigil: Sigil, args: Tuple) -> Any:
    """
    Runs a ritual that takes or gives text.

    A QString is made from each 'str' standing where the sigil says
    'text'. The ritual then runs. A QString it gives back is read into
    a 'str'. Every QString made for the call, the one given back
    included, is removed before this returns, also when something
    raises on the way.

    Parameters
    ----------

    ritual : Any
      The ritual, as the opened target file gives it.

    sigil : Sigil
      Its sigil.

    args : Tuple
      What goes into it, a 'str' in each place of text.
    """
    gives, takes = sigil[0], sigil[1:]
    made = []  # type: List[int]
    try:
      passed = []
      for index, arg in enumerate(args):
        if index < len(takes) and takes[index] == 'text':
          arg = cls._makeText(arg)
          made.append(arg)
        passed.append(arg)
      back = ritual(*passed)
      if gives != 'text':
        return back
      made.append(back)
      return cls._readText(back)
    finally:
      for address in made:
        cls._dropText(address)

  @classmethod
  def createCall(
      cls,
      gives: str,
      takes: Tuple[str, ...],
      function: Any,
  ) -> Any:
    """
    Makes of a Python function something C++ can call: a function of C
    that 'ctypes' builds around it. 'CuteMixin' hands one to C++ for
    each function of Qt that a class of a program wrote anew.

    Parameters
    ----------

    gives : str
      The word of what the function gives back, as a sigil has it:
      'nothing', 'address', 'int', 'bool' and so on.

    takes : Tuple[str, ...]
      The word of each thing C++ hands it after the address of the
      object.

    function : Any
      The Python function. C++ calls it with the address of the object,
      then what 'takes' says, and last a place holding the number 0,
      into which the function writes 1 when it took the call. When it
      leaves the 0, C++ runs Qt's own function.

    Returns
    -------

    Any
      The function of C. Whoever asked keeps it for as long as C++ may
      call it: C++ holds only its address.

    Raises
    ------

    ValueError
      'gives' or one of 'takes' is no word of a sigil, or is 'text',
      which no Python function called by Qt takes or gives yet.

    LookupError
      No sigil file lists the ritual 'keepException' stops Qt's loop of
      events by. Without it an exception raised in the function could
      not be raised where Python was.
    """
    words = cls.__sigil_words__
    for word in (gives, *takes):
      if word not in words or word == 'text':
        infoSpec = """A Python function called by Qt cannot take or give
        '%s'. The words are: %s."""
        known = ', '.join(word for word in words if word != 'text')
        raise ValueError(' '.join((infoSpec % (word, known)).split()))
    textPart = cls.__text_part__
    if textPart not in cls.getPartsOf(cls.__loop_stop_ritual__):
      infoSpec = """No sigil file in '%s' lists the ritual '%s', by which
      Qt's loop of events is stopped when a Python function called by Qt
      raises. The ritual file of Qt's QCoreApplication is missing."""
      info = infoSpec % (
          cls.getPartFolder(textPart), cls.__loop_stop_ritual__)
      raise LookupError(' '.join(info.split()))
    shape = ctypes.CFUNCTYPE(
        words[gives], ctypes.c_void_p, *(words[take] for take in takes),
        ctypes.POINTER(ctypes.c_int),
    )
    return shape(function)

  @classmethod
  def takeText(cls, address: int) -> str:
    """
    Gives the letters of a text of Qt that C++ hands a Python function
    it calls, as the 'QString' Qt hands 'highlightBlock'.

    The text stays Qt's own: it is read, and neither kept nor removed.

    Parameters
    ----------

    address : int
      Where the C++ QString is.
    """
    return cls._readText(address)

  @classmethod
  def giveText(cls, text: str) -> int:
    """
    Makes a text of Qt from what a Python function called by Qt gave
    back, as the 'str' a program gives from 'textFromValue', and gives
    its address.

    The Cute++ class that asked copies the QString and removes
    it, so nothing of Python removes it.

    Parameters
    ----------

    text : str
      What the Python function gave back.

    Raises
    ------

    TypeException
      'text' is not a 'str'.
    """
    return cls._makeText(text)

  @classmethod
  def writeText(cls, address: int, text: str) -> None:
    """
    Writes a 'str' into a text of Qt that stays Qt's own, as the
    'QString &' Qt hands 'QValidator::validate' for the function to
    change: what a Python function called by Qt gave back for it.

    Parameters
    ----------

    address : int
      Where the C++ QString is.

    text : str
      The letters it holds from now on.

    Raises
    ------

    TypeError
      'text' is not a 'str'.
    """
    if not isinstance(text, str):
      raise TypeError('A text of Qt is written from a str, not %r.' % (
          text,))
    cls.callFrom('QtCore', cls.__text_assign_ritual__, address, text)

  @classmethod
  def holdText(cls, text: str) -> int:
    """
    Makes a text of Qt from a 'str' for one call of a ritual that takes
    text Qt may change, as 'QString &', and gives its address. After the
    call 'releaseText' gives the text as Qt left it, and removes it.

    Parameters
    ----------

    text : str
      The text handed to Qt.

    Raises
    ------

    TypeException
      'text' is not a 'str'.
    """
    return cls._makeText(text)

  @classmethod
  def releaseText(cls, address: int) -> str:
    """
    Gives the letters of a text of Qt that 'holdText' made, as Qt left
    them, and removes it.

    Parameters
    ----------

    address : int
      Where the C++ QString is, as 'holdText' gave it.
    """
    try:
      return cls._readText(address)
    finally:
      cls._dropText(address)

  @classmethod
  def keepException(cls, exception: BaseException) -> None:
    """
    Keeps an exception that a Python function raised while Qt was
    calling it, and has it raised where Python was.

    Qt calls such a function from C++, as 'paintEvent', and an
    exception cannot travel up through C++. So it is neither dropped
    nor only printed:

    1. It is kept here.
    2. While it is kept, no further Python function is asked by Qt: Qt
       runs its own in the place of each.
    3. Qt's loop of events is told to stop, by 'QCoreApplication::exit'
       with the number 1, when one runs in this thread. Without one it is
       not: 'exit' then leaves a mark in Qt that ends every loop started
       later at once, and the exception is raised as the call returns
       anyway.
    4. 'callFrom' raises it as soon as the ritual Python was in returns, as
       'app.exec()' or 'widget.grab()', and keeps it no more.

    Parameters
    ----------

    exception : BaseException
      What the Python function raised. When one is kept already, that
      one stays and this one is let go: the first is the one raised.
    """
    if Rituals.__kept_exception__ is not None:
      return
    #  Asked before the exception is kept, as the stop is, straight from
    #  the target file of QtCore.
    runs = cls._loopRuns()
    Rituals.__kept_exception__ = exception
    if not runs:
      return
    stop = cls.__loop_stop_ritual__
    getattr(cls.getOpened(cls.__text_part__), stop)(1)

  @classmethod
  def _loopRuns(cls) -> bool:
    """Says whether a loop of events of Qt runs in this thread: the
    'exec' of an application, of a QEventLoop or of a dialog. Calls
    from Python to 'processEvents' are none."""
    opened = cls.getOpened(cls.__text_part__)
    current = getattr(opened, cls.__thread_ritual__)
    current.restype = ctypes.c_void_p
    level = getattr(opened, cls.__loop_level_ritual__)
    level.restype = ctypes.c_int
    level.argtypes = (ctypes.c_void_p,)
    thread = current()
    return bool(thread) and level(thread) > 0

  @classmethod
  def _raiseKept(cls) -> None:
    """Raises the exception 'keepException' kept, when there is one,
    and keeps it no more."""
    exception = Rituals.__kept_exception__
    if exception is not None:
      Rituals.__kept_exception__ = None
      raise exception

  @classmethod
  def keepGiven(cls, given: Any) -> None:
    """
    Keeps what a Python function called by Qt gave back, until the next
    one gives something.

    Such a function may give a value back, as a 'QSize' from
    'sizeHint'. C++ is handed the address of the C++ object behind it
    and copies it right as the function returns. The cute object would
    be gone by then, and its C++ object with it, were it not kept here.

    Parameters
    ----------

    given : Any
      The cute object the function gave back.
    """
    Rituals.__kept_given__ = given

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def summon(cls) -> Paths:
    """
    Compiles the ritual files of each part of 'getBuiltParts' into the
    target file of that part.

    Call it after adding or changing a ritual file, in a Python that has
    not run a ritual yet: a shared object that is already open cannot be
    swapped for a new one. Each part has a 'Summon' of its own; see
    'createPartSummon'. Each
    ritual file is compiled by itself, and only when it changed since
    the last build; see 'Summon'. The builds of the parts run at the
    same time, and no more programs at once than the machine has
    processors.

    A gap of this machine fails where it is used, not here. What
    'clang++' refuses costs only the rituals that fail: each is left out
    of its target file, and raises 'NotImplementedError' when called,
    with what the compiler or the linker said; the left-out file beside
    the target file says the same, as 'getLeftOut' gives it. Whatever
    stops one part from being built at all, as a file of Qt this machine
    lacks or no 'clang++', costs that part alone: the other parts are
    built, and a ritual of that part raises 'NotImplementedError' when
    called, naming what stopped it. Nothing of this is raised here.

    Returns
    -------

    Paths
      The full path of each target file built, which now exists, in the
      order of 'getBuiltParts'. A part that could not be built has
      none.

    Raises
    ------

    RuntimeError
      A target file is already open in this Python, so none can be
      swapped for a new one.

    FileNotFoundError
      There is no ritual file of a part of Qt this machine has, or
      'qmake6' is not installed.
    """
    if cls.__opened_targets__:
      infoSpec = """The shared objects of %s are already open in this
      Python and cannot be swapped. Build in a Python that has run no
      ritual."""
      info = infoSpec % ', '.join(sorted(cls.__opened_targets__))
      raise RuntimeError(' '.join(info.split()))
    partNames = cls.getBuiltParts()
    if not partNames:
      infoSpec = """There is no ritual file in '%s' of a part of Qt this
      machine has."""
      info = infoSpec % cls.getRitualFolder()
      raise FileNotFoundError(' '.join(info.split()))
    def summonPart(partName: str) -> Optional[str]:
      try:
        return cls._summonPart(partName)
      except Exception as exception:
        #  Whatever stops one part, as a file of Qt the machine lacks,
        #  costs that part alone. Its placeholder, the left-out file
        #  saying why, is put where the target file goes, and each of
        #  its rituals raises with that reason when called.
        said = ' '.join(str(exception).split())
        if not isinstance(exception, RuntimeError):
          said = '%s: %s' % (type(exception).__name__, said)
        Summon.writeNotBuilt(
            Summon.getLeftOutFileOf(cls.getTargetFile(partName)), said)
        return None

    jobCount = os.cpu_count() or 1
    with ThreadPoolExecutor(max_workers=jobCount) as pool:
      targets = (*pool.map(summonPart, partNames),)
    return (*(target for target in targets if target is not None),)

  @classmethod
  def createPartSummon(cls, partName: str) -> Summon:
    """
    Gives the 'Summon' of the target file of one part, told what
    'summon' tells it, without running it: the ritual files of the part,
    its target file, the Qt shared objects of 'getPartSharedObjects',
    what 'getPartStaticDependencies' and 'getPartOutsideLibraries' give,
    and the parts of 'getPartComponents'.

    Raises
    ------

    ValueError
      The part has no ritual files.
    """
    build = Summon()
    build.setRitualFiles(*cls.getPartCompiledFiles(partName))
    build.setTargetFile(cls.getTargetFile(partName))
    build.setQtSharedObjects(*cls.getPartSharedObjects(partName))
    build.setStaticDependencies(*cls.getPartStaticDependencies(partName))
    build.setOutsideLibraries(*cls.getPartOutsideLibraries(partName))
    build.setComponents(*cls.getPartComponents(partName))
    return build

  @classmethod
  def _summonPart(cls, partName: str) -> str:
    """Builds the target file of one part, as 'summon' tells, and gives
    its path."""
    build = cls.createPartSummon(partName)
    try:
      return build.run()
    except RuntimeError as runtimeError:
      info = 'The target file of %s was not built.' % partName
      raise RuntimeError('%s %s' % (info, runtimeError)) from runtimeError

  @classmethod
  def _findPart(cls, ritualName: str, partName: Optional[str]) -> str:
    """
    Gives the part whose target file runs a ritual, seen from a part:
    the one part whose sigil files list it; or, when several do, the
    first of them in the order of 'getPartOrder' of the part it is
    seen from. Seen from no part, only a ritual one part lists is
    found.

    Raises
    ------

    NotImplementedError
      No sigil file lists the ritual: cutienator ships no ritual of that
      name, and the function calling it is a gap, said where it is
      used.

    LookupError
      Several parts list the ritual, and it is seen from no part, or
      from one that sees none of them.
    """
    parts = cls.getPartsOf(ritualName)
    if len(parts) == 1:
      return parts[0]
    if not parts:
      infoSpec = """The ritual '%s' cannot be called: no sigil file in
      '%s' lists it, so cutienator ships no ritual of that name."""
      info = infoSpec % (ritualName, cls.getRitualFolder())
      raise NotImplementedError(' '.join(info.split()))
    if partName is not None:
      key = (partName, ritualName)
      found = cls.__seen_parts__.get(key, None)
      if found is not None:
        return found
      for part in cls.getPartOrder(partName):
        if part in parts:
          cls.__seen_parts__[key] = part
          return part
      infoSpec = """The ritual '%s' is listed by %s, and %s sees none of
      them: none is installed here."""
      info = infoSpec % (ritualName, ' and '.join(parts), partName)
      raise LookupError(' '.join(info.split()))
    infoSpec = """The ritual '%s' is listed by %s, one for each: say
    which part it is seen from, with 'callFrom'."""
    info = infoSpec % (ritualName, ' and '.join(parts))
    raise LookupError(' '.join(info.split()))

  @classmethod
  def _runIn(cls, partName: str, ritualName: str, args: Tuple) -> Any:
    """
    Runs a ritual in the target file of a part, as 'callFrom' does once
    it found the part.
    """
    opened = cls.__opened_targets__.get(partName, None)
    if opened is None:
      if partName not in cls.getInstalledParts():
        infoSpec = """The ritual '%s' calls a function the Qt of this
        machine does not have: its ritual file is of %s, which is not
        installed here."""
        info = infoSpec % (ritualName, partName)
        raise NotImplementedError(' '.join(info.split()))
      target = cls.getTargetFile(partName)
      if not os.path.isfile(target):
        #  The part is a gap on this machine as a whole, and that is
        #  said when one of its rituals is called, not before.
        why = Summon.readNotBuilt(Summon.getLeftOutFileOf(target))
        if why is None:
          why = ('it has not been summoned here; Rituals.summon() '
                 'builds it')
        infoSpec = """The ritual '%s' cannot be called on this machine:
        the target file of %s, '%s', was not built here: %s."""
        info = infoSpec % (ritualName, partName, target, why)
        raise NotImplementedError(' '.join(info.split()))
      opened = cls.getOpened(partName)
    if ritualName in cls.__missing_rituals__[partName]:
      leftOut = cls.__left_out_rituals__.get(partName, {}).get(ritualName)
      if leftOut is not None:
        infoSpec = """'%s' cannot be called on this machine: its ritual
        '%s' was left out of '%s', because %s. Every other ritual of its
        ritual file is there."""
        info = infoSpec % (
            leftOut[0], ritualName, cls.getTargetFile(partName),
            leftOut[1])
        raise NotImplementedError(' '.join(info.split()))
      target = cls.getTargetFile(partName)
      ritualFile = cls.__ritual_files__[partName, ritualName]
      if os.path.getmtime(target) < os.path.getmtime(ritualFile):
        #  The same test 'Summon.getStaleRitualFiles' makes.
        infoSpec = """The ritual '%s' is not offered by '%s', which was
        built before its ritual file '%s' last changed. Rituals.summon()
        builds it again."""
        info = infoSpec % (ritualName, target, ritualFile)
        raise NotImplementedError(' '.join(info.split()))
      infoSpec = """The ritual '%s' calls a function the Qt of this
      machine does not have: its ritual file has it between Qt's own
      '#if' lines, which do not hold here, so '%s' does not offer it."""
      info = infoSpec % (ritualName, cls.getTargetFile(partName))
      raise NotImplementedError(' '.join(info.split()))
    sigil = cls.__ritual_sigils__[partName][ritualName]
    ritual = getattr(opened, ritualName)
    try:
      if 'text' in sigil:
        return cls._callWithText(ritual, sigil, args)
      return ritual(*args)
    finally:
      #  Qt may have called a Python function meanwhile, and that one
      #  may have raised. Python is back here now, so here it is raised.
      cls._raiseKept()

  @classmethod
  def callFrom(cls, partName: str, name: str, *args: Any) -> Any:
    """
    Runs one ritual as a part of Qt sees it, and gives what comes back:
    in the target file of the one part whose sigil files list it, or,
    when several do, of the first of them in the order of
    'getPartOrder' of that part, which is the part itself when it
    lists the ritual. It is the one way a ritual is run: two parts may
    have a class of one name, as 'QBarSeries' of QtCharts and of
    QtGraphs, and so rituals of one name, and only the part tells them
    apart. A cute object runs its rituals this way through its 'Ugly'.

    Parameters
    ----------

    partName : str
      The part the ritual is seen from, as 'QtGraphs': the part of the
      class whose ritual file holds it, or one that sees that part.

    name : str
      The name of the ritual, as its ritual file has it:
      'ritual_ZNK7QObject6parentEv'. A sigil file must list it.

    *args : Any
      What goes into the ritual, in the order the ritual file declares.
      For a ritual on an object, the address of the object comes first.
      An address is an 'int', or 'None' for nowhere. Text is a 'str'.

    Returns
    -------

    Any
      What the ritual returns. An address comes back as an 'int', or as
      'None' when C++ answered nowhere. Text comes back as a 'str'.

    Raises
    ------

    TypeException
      'partName' is not a 'str'. Or something that is no 'str' stands
      where the ritual takes text.

    LookupError
      Several parts list the ritual and none of them is installed here.
      Also when the ritual folder has no folder of the part it is seen
      from, and several parts list the ritual.

    NotImplementedError
      No sigil file lists a ritual of that name, so cutienator ships
      none. Or the Qt of this machine has no function for the ritual,
      or 'summon' left it out, as the compiler or the linker refused it
      here; see 'getMissing' and 'getLeftOut'.

    FileNotFoundError
      The target file of the part is missing.

    BaseException
      Whatever a Python function raised that Qt called while the ritual
      ran, as a 'paintEvent' a class of a program wrote. See
      'keepException'.
    """
    if not isinstance(partName, str):
      raise TypeException('partName', partName, str)
    keeper = Rituals.__bytes_keeper__
    if keeper is not None:
      keeper.extend(
          arg for arg in args if isinstance(arg, (bytes, bytearray)))
    return cls._runIn(cls._findPart(name, partName), name, args)

  @classmethod
  def keepBytesIn(cls, keeper: Optional[List[Any]]) -> Optional[List[Any]]:
    """
    Has every 'bytes' or 'bytearray' that 'callFrom' hands a ritual go
    into 'keeper' as well, until it is called again, and gives the list
    that was there before, so that the caller can put it back.

    Text as C has it, 'const char *', crosses as bytes Python makes for
    the call. Qt's QLatin1String, QLoggingCategory, QMessageLogger and
    others keep the address of such text, not a copy, as C++ does with
    text written in the program, which lives as long as the program.
    Python frees bytes made for one call when the call returns, and
    such an object would then read freed memory. A cute object keeps
    the bytes its constructor ritual was handed, for as long as it
    lives; see 'CuteMixin._createUglySide'.

    Parameters
    ----------

    keeper : Optional[List[Any]]
      The list the bytes go into, or None for nowhere.

    Returns
    -------

    Optional[List[Any]]
      The list the bytes went into before, or None.
    """
    if keeper is not None and not isinstance(keeper, list):
      raise TypeException('keeper', keeper, list)
    before = Rituals.__bytes_keeper__
    Rituals.__bytes_keeper__ = keeper
    return before
