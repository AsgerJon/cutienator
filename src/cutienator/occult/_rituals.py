"""Rituals opens cutienator's own shared objects and runs their
rituals."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import atexit
import ctypes
import glob
import json
import os
import re
import sys
import threading
import weakref
from concurrent.futures import ThreadPoolExecutor
from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException

from . import AppGuard, HalfAddress, Linux, NoText, RaisedElsewhere
from . import Summon, System

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, FrozenSet, List, Optional
  from typing import Sequence, Set, Tuple

  Paths = Tuple[str, ...]
  Sigil = Tuple[str, ...]
  #  Each place of a ritual taking a whole number: its index among the
  #  arguments, its word, and the lowest and highest number it takes.
  NumberChecks = Tuple[Tuple[int, str, int, int], ...]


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
  - 'getQtQmlFolder': where Qt keeps its QML modules, where the plugin
    of a part Qt builds as a QML plugin alone is found.
  - 'getQtSharedObjects': the Qt shared objects the rituals call into.

  The words of a sigil
  ------------------

  - 'nothing': nothing comes back.
  - 'address': where a C++ object is. It crosses as an 'int', or as
    'None' for no object.
  - 'text': Qt's QString. It crosses as a plain 'str', both ways. For
    the call a C++ QString is made from the 'str', and removed again
    when the ritual has run. A QString coming back is read into a 'str'
    and removed. It also goes in as 'None', for the null QString of
    Qt's own 'QString()': what a cute function hands on for text left
    out where Qt's default is a null QString, which Qt tells apart from
    the empty text '', as 'QTranslator::load' does.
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
    run when the target file of the part is missing, with
    'NotImplementedError' saying why it was not built.
  - The target file of a part is opened at the first ritual of that
    part that is called, once.
  - A ritual that no sigil file lists raises 'NotImplementedError'
    naming it: cutienator ships none of that name. One that several
    parts list and the part it is seen from sees none of raises
    'LookupError'.
  - A ritual a sigil file lists and the target file of its part does
    not offer is one the Qt of this machine has no function for: its
    ritual file has it between Qt's own '#if' lines, and they do not
    hold here. The target file opens all the same, and 'callFrom' raises
    'NotImplementedError' for that ritual alone, when it is called. See
    'getMissing'. So does a ritual 'summon' left out because the
    compiler or the linker refused it on this machine, with what they
    said; see 'getLeftOut'.
  - Anything but a 'str' or 'None' in the place of text is refused
    here, with 'TypeException'. A whole number in the place of a number
    C++ keeps in fewer bits than it needs, as 2 ** 32 + 7 for an 'int',
    is refused with 'OverflowError', where 'ctypes' would cut it down
    without a word; see '_checkNumbers'. No other wrong argument is
    caught here. C++ takes what it is given, and a wrong address ends
    the whole program.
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
  #  The words of a sigil for whole numbers, which 'ctypes' cuts down to
  #  the bits C++ keeps them in without a word. See '_checkNumbers'.
  __whole_words__ = (
      'signed char', 'unsigned char', 'short', 'unsigned short', 'int',
      'unsigned int', 'long', 'unsigned long', 'long long',
      'unsigned long long', 'size_t',
  )
  #  For each of them, the lowest and the highest number it takes, or
  #  None until first asked for. See '_getWholeBounds'.
  __whole_bounds__ = None  # type: Optional[Dict[str, Tuple[int, int]]]
  #  For each ritual run, under its part and its name: the places its
  #  sigil takes a whole number in, with their bounds, worked out at its
  #  first call and kept, so that a call looks them up and no more. See
  #  '_createNumberChecks'.
  __number_checks__ = dict()  # type: Dict[Tuple[str, str], NumberChecks]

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

  #  The rituals 'keepException' and '_takeKept' tell the loops of Qt
  #  by that an exception is on its way, and that it goes on where Python
  #  was; see 'cute_loops.cpp'.
  __raise_kept_ritual__ = 'ritual_cute_raise_kept'
  __raise_goes_ritual__ = 'ritual_cute_raise_goes'
  #  Each exception a Python function raised while Qt was calling it, until
  #  it is raised where Python was: with what the first of the two rituals
  #  gave. By the number of the thread it was raised in, which raises it; one
  #  of a thread Qt runs itself is a 'RaisedElsewhere'. See '_isRaisedHere'
  #  and 'keepException'. Kept on 'Rituals' itself, since a program has one.
  __kept_exceptions__ = dict()  # type: Dict[int, List[Any]]
  #  The one of a thread that is set aside for a call; see 'setAside'.
  __set_aside__ = dict()  # type: Dict[int, List[Any]]
  #  Held while an exception is kept or taken, so that two threads never both
  #  find none kept and keep one each.
  __kept_lock__ = threading.RLock()
  #  Whether the exception kept is raised as Python ends, when Python
  #  never came back from a ritual to raise it; see 'keepException'.
  __kept_at_exit__ = False
  #  What was told of exceptions Python can raise nowhere before 'Rituals'
  #  heard of them itself; see '_hearLost'. None until then.
  __lost_before__ = None  # type: Any
  #  What C++ is asked to forget the answers of the program to 'operator<'
  #  by, under the number of each thread in which it remembers some, one
  #  function for each part; see 'forgetOrders'.
  __kept_orders__ = dict()  # type: Dict[int, List[Any]]
  #  The parts with items Qt sorts, and the function each was handed to tell
  #  that it remembers one; see 'startOrders'.
  __order_parts__ = ('QtGui', 'QtWidgets')
  __order_calls__ = dict()  # type: Dict[str, Any]
  #  The code a 'weakref.finalize' runs as it calls back, and that of
  #  each function Python's collector calls back; see 'noteFinalizer'. A
  #  ritual one of them calls, as a delete ritual, does not raise the
  #  exception kept: Python would only print it there, and drop it. See
  #  '_raiseKept'.
  __finalizer_codes__ = [weakref.finalize.__call__.__code__]

  #  What a Python function called by Qt gave back last in each thread,
  #  under the number 'threading.get_ident' gives that thread. See
  #  'keepGiven'.
  __kept_given__ = dict()  # type: Dict[int, Any]
  #  Of those threads, each one Python started, under its number: when
  #  it has ended, what it gave is let go of. See '_dropEndedGiven'.
  __given_threads__ = dict()  # type: Dict[int, threading.Thread]
  #  Held while a value is kept, and those of ended threads let go of,
  #  so that a thread letting go of what an ended thread gave never lets
  #  go of what a new thread of the same number gave meanwhile. It is not
  #  held while a value is let go of, as the value's finalizer may wait
  #  for another thread that gives one. One the thread holding it may
  #  take again: Python may collect garbage at any line, and run there a
  #  finalizer that calls a ritual, and Qt a Python function giving a
  #  value.
  __given_lock__ = threading.RLock()

  #  For each thread in which a cute object makes its C++ object, under
  #  the number 'threading.get_ident' gives it: where the bytes go that
  #  rituals are handed meanwhile, so that they live as long as that
  #  object. A thread making none has no entry. See 'keepBytesIn'.
  __bytes_keepers__ = dict()  # type: Dict[int, List[Any]]
  #  Every object that is no QObject and is handed to Qt by a call that has
  #  not run yet, by its address; see 'Ugly.handOver', which notes them, and
  #  'callFrom', which forgets them.
  __handed_loose__ = dict()  # type: Dict[int, Tuple[int, Any]]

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
  #  The folder where Qt keeps its QML modules, or None until first asked
  #  for; and, of each part Qt builds as a QML plugin alone, the plugin
  #  found there, or None until first asked for. See '_findQmlPlugin'.
  __qt_qml_folder__ = None  # type: Optional[str]
  __qml_plugins__ = None  # type: Optional[Dict[str, str]]

  #  The key of the sigil files that names the parts a part sees first.
  __parts_first_key__ = 'parts first'

  #  The part of Qt whose target file has the rituals text crosses by,
  #  and the one that stops the loop of events.
  __text_part__ = 'QtCore'

  #  The opened target file of each part, once opened.
  __opened_targets__ = dict()  # type: Dict[str, ctypes.CDLL]
  #  What is told the name of each part as its target file was opened; see
  #  'hearOpening'.
  __opening_functions__ = []  # type: List[Callable[[str], None]]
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
    as QtUiPlugin, its folder of header files is in Qt's header folder;
    or, for a part Qt builds as a QML plugin alone, as
    QtWaylandCompositorQtShell, its plugin is in Qt's QML folder; see
    '_findQmlPlugin'. The ritual files of the others are not built here.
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
      elif cls._findQmlPlugin(part) is not None:
        found.append(part)
      elif headers is not None and os.path.isdir(
          os.path.join(headers, part)):
        found.append(part)
    return (*found,)

  @classmethod
  def _findQtFile(cls, part: str) -> Optional[str]:
    """Gives the path of the file of a part of Qt the linker is
    handed: its shared object, else its static library, or None when
    this machine has neither. A part Qt builds as a QML plugin alone has
    neither: its plugin is joined otherwise; see '_findQmlPlugin'."""
    folder = Summon.getQtSharedObjectFolder()
    system = System.getHere()
    for name in (system.getQtFileName(part),
                 system.getQtStaticFileName(part)):
      path = os.path.join(folder, name)
      if os.path.exists(path):
        return path
    return None

  @classmethod
  def getQtQmlFolder(cls) -> str:
    """
    Gives the folder where Qt keeps its QML modules, as
    '/usr/lib/qt6/qml', each in a folder of its own with its 'qmldir'.

    Found for you, the first time it is asked for: 'qmake6' says it, as
    'QT_INSTALL_QML'. Where 'qmake6' is not there, as on a machine with
    Qt and without its development files, it is the folder 'qml' beside
    the folder of Qt's shared objects, where Qt's own installer puts it,
    as '~/Qt/6.12.0/gcc_64/qml'; that folder need not be there.

    Raises
    ------

    FileNotFoundError
      No Qt is found here; see 'Summon.getQtSharedObjectFolder'.

    RuntimeError
      'qmake6' ran and reported a failure; its message is included.
    """
    if cls.__qt_qml_folder__ is None:
      try:
        answer = Summon._run('qmake6', '-query', 'QT_INSTALL_QML').strip()
      except FileNotFoundError:
        answer = os.path.join(os.path.dirname(
            Summon.getQtSharedObjectFolder()), 'qml')
      cls.__qt_qml_folder__ = answer
    return cls.__qt_qml_folder__

  @classmethod
  def _findQmlPlugin(cls, part: str) -> Optional[str]:
    """
    Gives the path of the QML plugin of a part Qt builds as a QML plugin
    alone, or None for any other part, as one with a shared object or a
    static library here (see '_findQtFile'), and where this machine has
    none.
    For QtWaylandCompositorQtShell it is, in Qt's QML folder,
    'QtWayland/Compositor/QtShell/libwaylandcompositorqtshellplugin.so'.

    Qt builds such a part as the plugin of its QML module and nothing
    else: no shared object, no header files. The plugin offers the
    functions of the classes the part exports, and the target file of
    the part is joined to it; see 'getPartPluginWords'. Its 'qmldir'
    names the part after 'linktarget', as 'Qt6::WaylandCompositorQtShell',
    and the plugin after 'plugin' (or 'optional plugin'), as
    'waylandcompositorqtshellplugin'; 'Linux.getQmlPluginFileName' gives
    its file.

    Linux alone: no Qt of macOS or Windows has QtWayland, the one such
    part with cute classes, and there 'System' says nothing of QML
    plugins.

    Every 'qmldir' of 'getQtQmlFolder' is read at the first call, and
    what is found kept.
    """
    system = System.getHere()
    if not isinstance(system, Linux) or cls._findQtFile(part) is not None:
      return None
    if cls.__qml_plugins__ is None:
      found = dict()  # type: Dict[str, str]
      top = cls.getQtQmlFolder()
      for here, folders, names in os.walk(top):
        folders.sort()
        if 'qmldir' not in names:
          continue
        target, plugin = None, None  # type: Optional[str], Optional[str]
        with open(os.path.join(here, 'qmldir'), errors='replace') as file:
          for line in file:
            words = line.split()
            if words[:1] == ['linktarget'] and len(words) == 2:
              target = words[1].split('::')[-1]
            elif words[:1] == ['optional']:
              words = words[1:]
            if words[:1] == ['plugin'] and len(words) >= 2:
              plugin = words[1]
        if target is None or plugin is None:
          continue
        path = os.path.join(here, system.getQmlPluginFileName(plugin))
        if os.path.isfile(path):
          found.setdefault('Qt%s' % target, path)
      cls.__qml_plugins__ = found
    return cls.__qml_plugins__.get(part, None)

  @staticmethod
  def _findBuiltQtVersion(target: str) -> Optional[str]:
    """
    Gives the version of Qt a target file was built against, as '6.12',
    or None when the file does not say.

    Every file built with the headers of Qt needs a name QtCore offers
    for each version from its own on, so that no older QtCore opens it:
    on Linux 'qt_version_tag' as of the version 'Qt_6.12', on macOS and
    Windows 'qt_version_tag_6_12'. Qt's 'qversiontagging.h' says so. The
    target file carries that name among the names it needs, and it is
    read from there. A Qt built as static libraries leaves it out.
    """
    with open(target, 'rb') as file:
      found = re.search(
          rb'(?:Qt_|qt_version_tag_)(\d+)[._](\d+)(?!\d)', file.read())
    if found is None:
      return None
    return '.'.join(word.decode() for word in found.groups())

  @classmethod
  def _findRunningQtVersion(cls) -> Optional[str]:
    """Gives the version of the Qt of this machine, as '6.12.1', as
    'qVersion' of its QtCore says it, or None when there is no QtCore
    here that can be opened and asked. On Windows the file the linker
    is handed, 'Qt6Core.lib', is no DLL: the DLL of the same name lies
    with Qt's programs, and that one is asked; None also when 'qmake6',
    asked where they lie, is missing or fails. It is asked only to
    explain why a target file was refused, and None has the refusal
    raised as the system said it."""
    path = cls._findQtFile('QtCore')
    if path is None:
      return None
    try:
      if path.lower().endswith('.lib'):
        name = os.path.splitext(os.path.basename(path))[0]
        path = os.path.join(Summon.getQtProgramFolder(), name + '.dll')
      asked = ctypes.CDLL(path).qVersion
    except (OSError, AttributeError, RuntimeError):
      return None
    asked.restype = ctypes.c_char_p
    asked.argtypes = []
    return asked().decode()

  @staticmethod
  def _isOlderQt(running: str, built: str) -> bool:
    """Says whether the Qt running, as '6.11.2', is earlier than the
    one a target file was built against, as '6.12', by their first two
    numbers, which are all a target file names. False when either says
    no such numbers."""
    numbers = [re.match(r'(\d+)\.(\d+)', text) for text in (running, built)]
    if None in numbers:
      return False
    run, made = ((int(n.group(1)), int(n.group(2))) for n in numbers)
    return run < made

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

    A part Qt builds as a QML plugin alone, as QtWaylandCompositorQtShell,
    has no file of these: its plugin is joined by the words of
    'getPartPluginWords', for the part itself and the parts it needs.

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
  def getPartPluginWords(cls, partName: str) -> Paths:
    """
    Gives what the target file of a part is joined to for each part Qt
    builds as a QML plugin alone among the part itself and the parts it
    needs, those of 'getPartsFirst' and 'getQtDependencies': the words
    'Linux.getQmlPluginLinkWords' gives for its plugin, each word once,
    in that order. Empty where there is none; see '_findQmlPlugin'.
    """
    words = []  # type: List[str]
    for part in (partName, *cls.getPartsFirst(partName),
                 *cls.getQtDependencies(partName)):
      plugin = cls._findQmlPlugin(part)
      if plugin is None:
        continue
      for word in System.getHere().getQmlPluginLinkWords(plugin):
        if word not in words:
          words.append(word)
    return (*words,)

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
    object of that part calls into, or its QML plugin for a part Qt
    builds as one alone (see '_findQmlPlugin'), as
    'System.readOutsideLibraries' finds it, each library once, in that
    order. A part Qt builds as a static library, or one this machine
    lacks, gives none.
    """
    system = System.getHere()
    paths = []  # type: List[str]
    for part in (partName, *cls.getQtDependencies(partName)):
      qtFile = cls._findQtFile(part) or cls._findQmlPlugin(part)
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
    #  The number checks were worked out from the sigils read before;
    #  each is worked out again from these at its next call.
    cls.__number_checks__ = dict()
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
    qtFiles = (*cls._findSharedObjects(seen),
               *(cls._findQmlPlugin(part) for part in seen
                 if cls._findQmlPlugin(part) is not None))
    here = System.getHere()
    qtFiles = (*dict.fromkeys(qtFiles),)
    here.prepareOpening(*qtFiles)
    try:
      #  Opened so that it calls the Qt shared object of its own part,
      #  where another part defines a class of the same name.
      opened = ctypes.CDLL(target, mode=here.getOpeningMode(*qtFiles))
    except OSError as refusal:
      #  A target file built against a later Qt than this machine runs
      #  needs a name its QtCore lacks, so it is refused. Then it is said
      #  so, as the system's words do not say it, and on Windows do not
      #  even name what is missing.
      built = cls._findBuiltQtVersion(target)
      running = None if built is None else cls._findRunningQtVersion()
      if running is None or not cls._isOlderQt(running, built):
        raise
      infoSpec = """The target file '%s' was built against Qt %s, and
      this machine runs Qt %s. A target file opens with the Qt it was
      built against and with later ones, never with an earlier one.
      Build it again here, by 'Rituals.summon()', or by 'python
      bin/check_summon.py REPORT_FILE %s'. Opening it, the system said:
      %s"""
      info = infoSpec % (target, built, running, partName, refusal)
      raise OSError(' '.join(info.split())) from refusal
    cls._hearLost()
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
    for function in (*cls.__opening_functions__,):
      function(partName)

  @classmethod
  def hearOpening(cls, function: Callable[[str], None]) -> None:
    """
    Has a function told the name of each part of Qt as its target file was
    opened, and now of each that is open: for what one part has to know of
    another only where a program uses both (by hand on 2026-12-23, the
    ledger's P253).
    """
    cls.__opening_functions__.append(function)
    for partName in (*cls.__opened_targets__,):
      function(partName)

  @classmethod
  def _getTextRituals(cls) -> Tuple[str, ...]:
    """Gives the names of the four rituals that text crosses by."""
    return (
        cls.__text_make_ritual__, cls.__text_size_ritual__,
        cls.__text_data_ritual__, cls.__text_drop_ritual__,
    )

  @classmethod
  def _getLoopRituals(cls) -> Tuple[str, ...]:
    """Gives the names of the rituals of QtCore 'keepException' stops a
    loop of events of Qt by, see '_stopLoop', and those one of another
    thread is raised by, see 'RaisedElsewhere'."""
    return (cls.__raise_kept_ritual__, cls.__raise_goes_ritual__,
            *RaisedElsewhere.__needed_rituals__)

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
      against a later version of Qt than this machine runs, as on
      another machine, it says so, and how to build it again; see
      '_findBuiltQtVersion'.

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
      #  That of QtCore first: from then on it is told of each QObject as
      #  that comes, and of the application (by hand on 2026-12-23, the
      #  ledger's P245).
      core = cls.__text_part__
      if partName != core and core not in cls.__opened_targets__ and (
          os.path.isfile(cls.getTargetFile(core))):
        cls.getOpened(core)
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
    Says whether an exception is kept that was raised in this thread and is
    still to be raised in it.

    Found for you: 'keepException' keeps one, and 'callFrom' raises it and
    keeps it no more. While one is kept, no further Python function is
    asked by Qt; one that is for another thread is no matter of this one,
    nor is one that a thread of Qt's own raised, see 'RaisedElsewhere'.
    """
    kept = Rituals.__kept_exceptions__
    return True if kept and threading.get_ident() in kept else False

  @classmethod
  def setAside(cls) -> bool:
    """
    Sets the exception kept in this thread aside for one call of a function
    of the program, until 'putBack', and says whether there was one.

    Qt has nothing of its own to run in the place of an abstract method, and
    where that gives an object, as
    'QDesignerFormWindowToolInterface::editor', Qt reads what it got without a look: so such a one is asked while an
    exception is kept as well. What is raised meanwhile is let go, as the
    first is the one raised. Written by hand on 2026-12-26 (the ledger's
    P362).
    """
    kept, here = Rituals.__kept_exceptions__, threading.get_ident()
    with cls.__kept_lock__:
      if here not in kept:
        return False
      Rituals.__set_aside__[here] = kept.pop(here)
    return True

  @classmethod
  def putBack(cls) -> None:
    """Keeps the exception 'setAside' took again."""
    here = threading.get_ident()
    with cls.__kept_lock__:
      Rituals.__kept_exceptions__[here] = Rituals.__set_aside__.pop(here)

  @classmethod
  def getBytesKeeper(cls) -> Optional[List[Any]]:
    """Gives the list the bytes 'callFrom' hands a ritual go into in
    this thread, as 'keepBytesIn' set it, or None when it set none."""
    return Rituals.__bytes_keepers__.get(threading.get_ident(), None)

  @classmethod
  def _getWholeBounds(cls) -> Dict[str, Tuple[int, int]]:
    """
    Gives, for each word of a sigil for a whole number, the lowest and
    the highest number 'callFrom' hands a ritual in its place: those
    the bits C++ keeps it in hold, read with a sign or without. For a
    word with a sign both count, as 'int' also stands for the 32 bits
    of an enum or of flags whose numbers have no sign, as
    'Qt.InputMethodQuery.ImQueryAll', 0xffffffff: C++ reads the same
    bits. A word without a sign takes no number below 0. Made at the
    first call and kept.
    """
    if cls.__whole_bounds__ is None:
      bounds = dict()  # type: Dict[str, Tuple[int, int]]
      for word in cls.__whole_words__:
        kind = cls.__sigil_words__[word]
        bits = 8 * ctypes.sizeof(kind)
        low = -(1 << (bits - 1)) if kind(-1).value < 0 else 0
        bounds[word] = (low, (1 << bits) - 1)
      cls.__whole_bounds__ = bounds
    return cls.__whole_bounds__

  @classmethod
  def _createNumberChecks(
      cls, partName: str, ritualName: str, sigil: Sigil) -> NumberChecks:
    """
    Works out, from its sigil, each place a ritual of a part takes a
    whole number in, in the order of its arguments: the index of the
    argument, the word of its sigil, and the lowest and the highest
    number of '_getWholeBounds'. Keeps them under the part and the name
    of the ritual, where '_runIn' looks them up at each later call, and
    gives them.
    """
    bounds = cls._getWholeBounds()
    checks = tuple(
        (index, word, *bounds[word])
        for index, word in enumerate(sigil[1:]) if word in bounds)
    cls.__number_checks__[partName, ritualName] = checks
    return checks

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
  def _makeNullText(cls) -> int:
    """
    Makes a null C++ QString, as Qt's own 'QString()', and gives its
    address. Whoever calls this removes it with '_dropText'.

    Qt tells it apart from the empty text '_makeText' makes of '': a
    function of Qt given it where it takes text does what it does with
    that text left out, as 'QTranslator::load' then looks for '.qm'
    files, and given the empty text for files with no ending. Qt's
    'QString(const QChar *, qsizetype)' makes it, handed no letters.
    """
    make = getattr(
        cls.getOpened(cls.__text_part__), cls.__text_make_ritual__)
    return make(None, 0)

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
    'text', and a null QString, as Qt's own 'QString()', for each None
    there; see '_makeNullText'. The ritual then runs. A QString it gives
    back is read into a 'str'. Every QString made for the call, the one
    given back included, is removed before this returns, also when
    something raises on the way.

    Parameters
    ----------

    ritual : Any
      The ritual, as the opened target file gives it.

    sigil : Sigil
      Its sigil.

    args : Tuple
      What goes into it, a 'str' or None in each place of text.

    Raises
    ------

    TypeException
      Something that is neither a 'str' nor None stands in a place of
      text. The ritual does not run then.
    """
    gives, takes = sigil[0], sigil[1:]
    made = []  # type: List[int]
    try:
      passed = []
      for index, arg in enumerate(args):
        if index < len(takes) and takes[index] == 'text':
          if arg is None:
            arg = cls._makeNullText()
          elif isinstance(arg, str):
            arg = cls._makeText(arg)
          else:
            raise TypeException('text', arg, str, type(None))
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
      No sigil file of QtCore lists one of the rituals 'keepException'
      stops Qt's loop of events by; see '_getLoopRituals'. Without them
      an exception raised in the function could not be raised where
      Python was.
    """
    words = cls.__sigil_words__
    for word in (gives, *takes):
      if word not in words or word == 'text':
        infoSpec = """A Python function called by Qt cannot take or give
        '%s'. The words are: %s."""
        known = ', '.join(word for word in words if word != 'text')
        raise ValueError(' '.join((infoSpec % (word, known)).split()))
    textPart = cls.__text_part__
    for name in cls._getLoopRituals():
      if textPart not in cls.getPartsOf(name):
        infoSpec = """No sigil file in '%s' lists the ritual '%s', which
        'Rituals.keepException' needs to stop Qt's loop of events when a
        Python function called by Qt raises. The ritual file of Qt's
        QCoreApplication, QThread or QObject is missing."""
        info = infoSpec % (cls.getPartFolder(textPart), name)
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
  def giveText(cls, text: str) -> Optional[int]:
    """
    Makes a text of Qt from what a Python function called by Qt gave
    back, as the 'str' a program gives from 'textFromValue', and gives
    its address, or None for a 'NoText'.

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
    if isinstance(text, NoText):
      return None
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

    TypeException
      'text' is not a 'str'.
    """
    if not isinstance(text, str):
      raise TypeException('text', text, str)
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

    1. It is kept here. Where Python called Qt in the same thread, as by
       'signal.emit()', it is raised there, and in no other thread. What a
       function raises in a thread of Qt's own, as one of 'QThread.create',
       is raised where that thread is waited for, as from 'wait', else in the
       thread of the application; see 'RaisedElsewhere' (by hand on
       2026-12-24, the ledger's P278).
    2. While it is kept, no further Python function is asked by Qt in the
       thread that is to raise it: Qt runs its own in the place of each,
       save where it has none and reads what it is given, see 'setAside'.
       The timers and the posted events of that thread, as queued signals,
       the keys and the clicks of the user and what a file or a socket has
       to say wait until it is raised, and come then, so that a program that
       catches it has lost none; see 'cute_loops.cpp' (by hand on
       2026-12-24, the ledger's P262 and P278).
    3. Where the call Python was in is the 'exec' of a loop of events, that
       loop is told to stop, with the number 1: the innermost one, and no
       other. A call that returns by itself, as 'signal.emit()' or
       'app.processEvents()', raises it, and no loop is told to stop. So
       what a program catches ends nothing: neither the loop outside of the
       'dialog.exec()' it stands around, nor one started later. See
       '_stopLoop' (by hand on 2026-12-23, the ledger's P240).
    4. 'callFrom' raises it as soon as the ritual Python was in returns, as
       'app.exec()' or 'widget.grab()', and keeps it no more. A ritual
       a finalizer calls, as the delete ritual of a QSize that goes,
       or one called as Python's collector calls back, leaves it kept:
       Python would print it there and drop it. The next ritual the
       program calls raises it.
    5. Should Python end with it still kept, it is raised then, as
       Python ends, so that it is never lost unseen.

    Parameters
    ----------

    exception : BaseException
      What the Python function raised. When one is kept already that was
      raised in this thread, that one stays and this one is let go: the
      first is the one raised.
    """
    if not Rituals.__kept_at_exit__:
      Rituals.__kept_at_exit__ = True
      atexit.register(cls._raiseKeptAtExit)
    if not cls._isRaisedHere():
      RaisedElsewhere.keep(exception)
      return
    kept, here = Rituals.__kept_exceptions__, threading.get_ident()
    with cls.__kept_lock__:
      if here in kept or here in Rituals.__set_aside__:
        return
      kept[here] = entry = [exception, None]
    entry[1] = cls._stopLoop()

  @classmethod
  def _hearLost(cls) -> None:
    """
    Has '_keepLost' told of each exception that comes out of a Python
    function called by C++, once in a program.

    Every function of cutienator that C++ calls keeps what is raised in it.
    But Python runs the function that hears Ctrl+C as the next one is
    entered, before the first line of that: what it raises, as
    KeyboardInterrupt, no 'try' in there can catch. 'ctypes' drops it with a
    line on the screen, and the program ran on, in 'app.exec()' as well.
    Python tells 'sys.unraisablehook' of it, from 3.8 on. Written by hand on
    2026-12-23 (the ledger's P224).
    """
    if cls.__lost_before__ is None and hasattr(sys, 'unraisablehook'):
      Rituals.__lost_before__ = sys.unraisablehook
      sys.unraisablehook = cls._keepLost

  @classmethod
  def _keepLost(cls, lost: Any) -> None:
    """Keeps an exception that came out of a function of cutienator C++
    called, see '_hearLost', and hands any other on to what was told of them
    before. The first frame it was raised through is that function."""
    raised = lost.exc_value
    trace = getattr(raised, '__traceback__', None)
    if trace is not None and 'ctypes callback' in (lost.err_msg or ''):
      name = trace.tb_frame.f_globals.get('__name__', '') or ''
      package = __package__.partition('.')[0]
      if name.partition('.')[0] == package and not sys.is_finalizing():
        cls.keepException(raised)
        return
    cls.__lost_before__(lost)

  @classmethod
  def findAddress(cls, partName: str, name: str) -> int:
    """Gives where a ritual is in memory, as a part sees it, for another one
    that calls it; see 'callFrom' and 'Ugly.letGo'."""
    ritual = getattr(cls.getOpened(cls._findPart(name, partName)), name)
    return ctypes.cast(ritual, ctypes.c_void_p).value

  @classmethod
  def _isRaisedHere(cls) -> bool:
    """
    Says whether this thread raises what a function of the program raised in
    it: where a ritual the program called is running in it, the 'try' around
    that is the one it is for; and in the thread of the application the next
    one that comes back raises it. A ritual a finalizer called raises
    nothing. Written by hand on 2026-12-23 (the ledger's P240), and on
    2026-12-24 (P278).
    """
    code, frame = cls._runIn.__func__.__code__, sys._getframe(1)
    finalizers, isHere = cls.__finalizer_codes__, False
    while frame is not None:
      if frame.f_code is code:
        isHere = True
      elif isHere and frame.f_code in finalizers:
        isHere = False
      frame = frame.f_back
    return isHere or RaisedElsewhere.isMain()

  @classmethod
  def _stopLoop(cls) -> Optional[int]:
    """
    Has the innermost loop of events of Qt that runs in this thread told to
    stop, with the number 1, as its events turn with the exception still
    kept: the 'exec' of an application, of a QEventLoop, of a dialog or of a
    QThread. One the exception was not for goes on: 'raise' in a call inside
    of it takes that back. An application that ends so tells of it by
    'aboutToQuit'. See 'cute_loops.cpp'.

    The ritual is called straight from the target file of QtCore, not by
    'callFrom', which would raise the exception kept here.

    Returns
    -------

    Optional[int]
      What '_tellGoes' tells by that the exception goes on.
    """
    kept = getattr(
        cls.getOpened(cls.__text_part__), cls.__raise_kept_ritual__)
    return kept()

  @classmethod
  def _tellGoes(cls, raised: int, isHere: bool) -> None:
    """Tells the loops of Qt that an exception goes on where Python was, in
    this thread: those that run here still go on too. 'isHere' where this is
    the thread it was raised in; the loops of any other end as if it had not,
    as somebody may wait for their thread."""
    goes = getattr(
        cls.getOpened(cls.__text_part__), cls.__raise_goes_ritual__)
    goes(raised, isHere)

  @classmethod
  def _takeKept(cls, call: Optional[Any] = None) -> Optional[BaseException]:
    """Gives the exception 'keepException' kept for this thread, or one of a
    thread of Qt's own that the call which has come back raises, by the frame
    of '_runIn', or None, and keeps it no more; see 'RaisedElsewhere'."""
    with cls.__kept_lock__:
      entry = Rituals.__kept_exceptions__.pop(threading.get_ident(), None)
    if entry is None:
      return RaisedElsewhere.take(call)
    exception, raised = entry
    if raised is not None:
      cls._tellGoes(raised, True)
    return exception

  @classmethod
  def _raiseKept(cls) -> None:
    """Raises the exception 'keepException' kept, when there is one,
    and keeps it no more; unless a finalizer runs, see '_inFinalizer',
    where it stays kept for the next ritual the program calls, or it is for
    another thread."""
    if not (Rituals.__kept_exceptions__ or RaisedElsewhere.__on_their_way__):
      return
    if cls._inFinalizer():
      return
    exception = cls._takeKept(sys._getframe(1))
    if exception is not None:
      raise exception

  @classmethod
  def _inFinalizer(cls) -> bool:
    """Says whether a 'weakref.finalize' is calling back in this thread,
    as the delete ritual of a QSize that goes is called, or a function
    Python's collector calls back; see 'noteFinalizer'. What is raised
    there Python only prints, and drops."""
    codes = cls.__finalizer_codes__
    frame = sys._getframe(1)
    while frame is not None:
      if frame.f_code in codes:
        return True
      frame = frame.f_back
    return False

  @classmethod
  def noteFinalizer(cls, function: Any) -> None:
    """
    Tells that Python calls a function back where what it raises is only
    printed, and dropped, as Python's collector calls each of its
    'gc.callbacks': a ritual called inside it leaves the exception kept
    for the next ritual the program calls; see '_raiseKept'.
    'Ugly._beforeCollect' is one, which calls a ritual before each
    collection.

    Parameters
    ----------

    function : Any
      The function Python calls back.
    """
    code = function.__code__
    if code not in cls.__finalizer_codes__:
      cls.__finalizer_codes__.append(code)

  @classmethod
  def _raiseKeptAtExit(cls) -> None:
    """Raises, as Python ends, the exception 'keepException' kept, when
    Python never came back from a ritual to raise it: that of another thread
    too, which is still in Qt."""
    RaisedElsewhere.stopHearing()
    exception = cls._takeKept()
    if exception is None:
      with cls.__kept_lock__:
        others = [each[0] for each in Rituals.__kept_exceptions__.values()]
        Rituals.__kept_exceptions__.clear()
      if not others:
        return
      exception = others[0]
    infoSpec = """A Python function Qt called raised %s, and Python ended
    before a ritual it called returned to raise it."""
    info = infoSpec % type(exception).__name__
    raise RuntimeError(' '.join(info.split())) from exception

  @classmethod
  def keepGiven(cls, given: Any) -> None:
    """
    Keeps what a Python function called by Qt gave back, until the next
    one called in the same thread gives something.

    Such a function may give a value back, as a 'QSize' from
    'sizeHint'. C++ is handed the address of the C++ object behind it
    and copies it right as the function returns. The cute object would
    be gone by then, and its C++ object with it, were it not kept here.

    It is kept for its thread alone, under the number
    'threading.get_ident' gives the thread. 'ctypes' lets go of
    Python's lock as the function returns, before C++ has copied what
    it gave, so a value kept for every thread could be let go of by
    what a function called in another thread gives meanwhile. Not in a
    'threading.local' either: on a thread Python did not start, as one
    of Qt's own, Python lets go of all a 'threading.local' holds for it
    as each such call returns, again before C++ has copied it.

    It is let go of once its thread has ended, where Python can tell
    that: for a thread Python started, at the first value a thread of
    another number gives, or one of the same number after it ended. Of
    a thread Python did not start, Python cannot tell when it ends, so
    what it gave last stays until a thread of the same number gives
    something. See '_dropEndedGiven'.

    Letting go of a value may run its finalizer, which may wait for
    another thread in which a Python function gives one, so no value is
    let go of while '__given_lock__' is held. The finalizer may also
    have Qt call a Python function in this very thread, whose value
    takes the place of 'given', so 'given' is kept again until it is the
    one that stays.

    Parameters
    ----------

    given : Any
      The cute object the function gave back.
    """
    ident = threading.get_ident()
    dropped = []  # type: List[Any]
    while True:
      with Rituals.__given_lock__:
        known = Rituals.__given_threads__.get(ident, None)
        if known is None or not known.is_alive():
          dropped.extend(cls._dropEndedGiven(ident))
        dropped.append(Rituals.__kept_given__.get(ident, None))
        Rituals.__kept_given__[ident] = given
      #  An ended thread that had this number is among the dropped, and
      #  may hold values of its own: it is let go of here with them, the
      #  lock held no longer, and before the look whether 'given' stayed.
      known = None
      dropped.clear()
      if Rituals.__kept_given__.get(ident, None) is given:
        return

  @classmethod
  def _dropEndedGiven(cls, ident: int) -> List[Any]:
    """
    Keeps no longer what each thread Python started gave, once that
    thread has ended; then notes the thread of the number 'ident', when
    Python started it, so that what it gives is let go of once it ends.

    A thread Python started has ended when its 'is_alive' says so: its
    'run' returned, and with it every ritual it called, so C++ copied
    what it gave long ago. Of a thread Python did not start, as one of
    Qt's own, Python holds an object only for as long as each call from
    C runs, if at all: there is no telling when it ends, and it is
    never noted. Its number may go to a thread Python starts later, so
    'keepGiven' calls this at every value a thread not noted gives.

    'keepGiven' calls it holding '__given_lock__', and lets go of what
    it gives back once it holds the lock no longer.

    Parameters
    ----------

    ident : int
      The number 'threading.get_ident' gives the thread calling.

    Returns
    -------

    List[Any]
      The threads that ended, which may hold values of their own, and
      what each of them gave.
    """
    dropped = []  # type: List[Any]
    threads = Rituals.__given_threads__
    for number, thread in [*threads.items()]:
      if not thread.is_alive():
        dropped.append(threads.pop(number, None))
        dropped.append(Rituals.__kept_given__.pop(number, None))
    for thread in threading.enumerate():
      if thread.ident != ident:
        continue
      #  The object Python makes for a thread it did not start, when
      #  'threading.current_thread' is asked for one there, tells
      #  nothing of when that thread ends.
      if not isinstance(thread, threading._DummyThread):
        threads[ident] = thread
    return dropped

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

    OSError
      The old target file of a part that failed could not be removed,
      as one open in another program on Windows; see
      'Summon.writeNotBuilt'.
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
    what 'getPartStaticDependencies' and 'getPartPluginWords' give, as
    its static dependencies, what 'getPartOutsideLibraries' gives, and
    the parts of 'getPartComponents'.

    Raises
    ------

    ValueError
      The part has no ritual files.
    """
    build = Summon()
    build.setRitualFiles(*cls.getPartCompiledFiles(partName))
    build.setTargetFile(cls.getTargetFile(partName))
    build.setQtSharedObjects(*cls.getPartSharedObjects(partName))
    build.setStaticDependencies(*cls.getPartStaticDependencies(partName),
                                *cls.getPartPluginWords(partName))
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
    it found the part. One that ends the program where there is no
    application raises 'RuntimeError' there; see 'AppGuard'.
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
    checks = cls.__number_checks__.get((partName, ritualName), None)
    if checks is None:
      checks = cls._createNumberChecks(partName, ritualName, sigil)
    if checks:
      cls._checkNumbers(ritualName, checks, args)
    need = AppGuard.__needs__.get(ritualName, None)
    if need is None:
      need = AppGuard.findNeed(ritualName)
    if need and cls._runIn(
        'QtCore', 'ritual_cute_application_there', ()) < need and not (
            AppGuard.isFree(partName, ritualName, args)):
      raise AppGuard.createRefusal(ritualName, need)
    ritual = getattr(opened, ritualName)
    if cls.__kept_orders__:
      cls.forgetOrders()
    try:
      if 'text' in sigil:
        return cls._callWithText(ritual, sigil, args)
      return ritual(*args)
    finally:
      #  Qt may have called a Python function meanwhile, and that one
      #  may have raised. Python is back here now, so here it is raised,
      #  unless a finalizer called this ritual.
      cls._raiseKept()

  @classmethod
  def startOrders(cls, partName: str) -> None:
    """
    Hands the target file of a part the function to tell that an '__lt__' of
    the program, or a 'data', was asked while Qt sorts, and that the answer
    is remembered: the same question gets the same answer as long as the sort
    runs, or it reads past its list. See 'forgetOrders' and
    'cute_item_order.cpp'. Written by hand on 2026-12-23 (the ledger's P227).

    Parameters
    ----------

    partName : str
      One of the parts in '__order_parts__'; nothing is done for another.
    """
    if partName not in cls.__order_parts__:
      return
    if partName in cls.__order_calls__:
      return
    forget = getattr(cls.getOpened(partName), 'ritual_cute_forget_order')

    def told() -> None:
      """Notes in which thread C++ is asked to forget."""
      here = threading.get_ident()
      cls.__kept_orders__.setdefault(here, []).append(forget)

    call = ctypes.CFUNCTYPE(None)(told)
    cls.__order_calls__[partName] = call
    cls.callFrom(partName, 'ritual_cute_tell_order',
                 ctypes.cast(call, ctypes.c_void_p).value)

  @classmethod
  def stopOrders(cls) -> None:
    """Python ends: takes the functions of 'startOrders' back from C++."""
    for partName in cls.__order_calls__:
      cls.callFrom(partName, 'ritual_cute_tell_order', None)

  @classmethod
  def forgetOrders(cls) -> None:
    """
    Has C++ forget what the program answered while Qt sorted: something may
    have changed the order since, and the next sort asks anew. Called where
    '__kept_orders__' holds something, before each ritual and once Qt has
    called a function of the program. Inside of an '__lt__' C++ keeps the
    answers of the sort that runs, and is asked again later. Written by hand
    on 2026-12-23 (the ledger's P227).
    """
    here = threading.get_ident()
    waiting = [forget for forget in cls.__kept_orders__.pop(here, ())
               if not forget()]
    if waiting:
      cls.__kept_orders__.setdefault(here, []).extend(waiting)

  @classmethod
  def _checkNumbers(
      cls, ritualName: str, checks: NumberChecks, args: Tuple) -> None:
    """
    Refuses a whole number handed to a ritual in a place its sigil gives
    a number C++ keeps in fewer bits than the number needs, as 2 ** 32
    + 7 for an 'int': 'ctypes' would cut it down without a word, and Qt
    would be handed 7. The places and their bounds are those
    '_createNumberChecks' worked out for the ritual. What is no 'int'
    is left to 'ctypes', which refuses what it cannot hand C++.

    Raises
    ------

    OverflowError
      A number does not fit the place it is handed in.
    """
    count = len(args)
    for index, word, low, high in checks:
      if index >= count:
        return
      arg = args[index]
      if not isinstance(arg, int) or low <= arg <= high:
        continue
      infoSpec = """The ritual '%s' takes '%s' as its argument %d, which
      holds no number below %d nor above %d, and was handed %d. 'ctypes'
      would cut it down to what fits, without a word."""
      info = infoSpec % (ritualName, word, index + 1, low, high, arg)
      raise OverflowError(' '.join(info.split()))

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
      An address is an 'int', or 'None' for nowhere. Text is a 'str', or
      'None' for Qt's null QString, 'QString()'.

    Returns
    -------

    Any
      What the ritual returns. An address comes back as an 'int', or as
      'None' when C++ answered nowhere. Text comes back as a 'str'.

    Raises
    ------

    TypeException
      'partName' is not a 'str'. Or something that is neither a 'str'
      nor None stands where the ritual takes text.

    LookupError
      Several parts list the ritual and none of them is installed here.
      Also when the ritual folder has no folder of the part it is seen
      from, and several parts list the ritual.

    NotImplementedError
      No sigil file lists a ritual of that name, so cutienator ships
      none. Or the part of the ritual is not installed here, or its
      target file was not built here, saying why. Or the Qt of this
      machine has no function for the ritual, or 'summon' left it out,
      as the compiler or the linker refused it here; see 'getMissing'
      and 'getLeftOut'.

    OverflowError
      A whole number does not fit the place the ritual takes it in; see
      '_checkNumbers'.

    FileNotFoundError
      A ritual file has no sigil file beside it; see 'getSigils'.

    OSError
      The system refused to open the target file; see 'getOpened'.

    BaseException
      Whatever a Python function raised that Qt called while the ritual
      ran, as a 'paintEvent' a class of a program wrote. Not when a
      finalizer calls the ritual: it stays kept for the next one. See
      'keepException'.
    """
    if not isinstance(partName, str):
      raise TypeException('partName', partName, str)
    keepers = Rituals.__bytes_keepers__
    if keepers:
      keeper = keepers.get(threading.get_ident(), None)
      if keeper is not None:
        keeper.extend(
            arg for arg in args if isinstance(arg, (bytes, bytearray)))
    if HalfAddress.__in_use__ and HalfAddress in map(type, args):
      args = HalfAddress.settle(partName, name, args)
    try:
      return cls._runIn(cls._findPart(name, partName), name, args)
    except Exception as exception:
      if cls.wasRefused(exception):
        from . import Ugly
        Ugly.giveBack([*Ugly.takeHanded(*args), *Ugly.takeLoose(*args)])
      raise
    finally:
      if Rituals.__handed_loose__:
        cls.forgetLoose(args)

  @classmethod
  def wasRefused(cls, exception: BaseException) -> bool:
    """
    Says whether a call that raised was refused before its ritual ran, so
    that Qt never saw what it was handed: a whole number did not fit, the
    ritual is not here, or there is no application. False wherever that is
    not certain, as for a Ctrl+C, and where a function of the program that
    Qt called raised. Written by hand on 2026-12-24 (the ledger's P278).

    Parameters
    ----------

    exception : BaseException
      What the call raised, as it was caught around it.
    """
    if not isinstance(exception, Exception):
      return False
    if isinstance(exception, (RecursionError, MemoryError)):
      return False
    raising, last = cls._raiseKept.__func__.__code__, None
    trace = exception.__traceback__
    while trace is not None:
      last = trace.tb_frame.f_code
      if last is raising:
        return False
      trace = trace.tb_next
    return last in (
        cls._runIn.__func__.__code__, cls._checkNumbers.__func__.__code__,
        cls._callWithText.__func__.__code__,
        cls._findPart.__func__.__code__)

  @classmethod
  def forgetLoose(cls, addresses: Sequence[Any]) -> None:
    """
    Forgets the note 'Ugly.handOver' made of an object that is no QObject,
    for each of these addresses that has one. 'Ugly.call' takes the notes
    of its own call before it runs; those of a constructor or of a function
    with no object stayed, and once Qt had removed the object and used its
    memory for something else, the next call to hand that over took the
    note for its own: a QAspectEngine lived on for as long as a cute object
    that has nothing to do with it. Written by hand on 2026-12-24 (the
    ledger's P264).

    Parameters
    ----------

    addresses : Sequence[Any]
      What a ritual was called with; anything but an address is passed over.
    """
    loose = Rituals.__handed_loose__
    for address in addresses:
      if type(address) is int:
        loose.pop(address, None)

  @classmethod
  def keepBytesIn(cls, keeper: Optional[List[Any]]) -> Optional[List[Any]]:
    """
    Has every 'bytes' or 'bytearray' that 'callFrom' hands a ritual in
    this thread go into 'keeper' as well, until it is called again in
    this thread, and gives the list that was there before in this
    thread, so that the caller can put it back. Each thread has a
    keeper of its own, so that what a cute object makes in one thread
    never goes into an object made in another at the same time, nor
    into one made earlier. See 'getBytesKeeper'.

    Text as C has it, 'const char *', crosses as bytes Python makes for
    the call. Qt's QLatin1String, QLoggingCategory, QMessageLogger and
    others keep the address of such text, not a copy, as C++ does with
    text written in the program, which lives as long as the program.
    Python frees bytes made for one call when the call returns, and
    such an object would then read freed memory. A cute object keeps
    the bytes its constructor ritual was handed, for as long as it
    lives; see 'CuteMixin._createUglySide'. Memory 'CuteMixin._memoryOf'
    made or wrapped for the constructor, which reaches 'callFrom' as an
    address alone, as the pixels of 'QImage(data, ...)', is kept there
    as well; see 'CuteMixin._madeMemoryOf'.

    Parameters
    ----------

    keeper : Optional[List[Any]]
      The list the bytes go into, or None for nowhere.

    Returns
    -------

    Optional[List[Any]]
      The list the bytes went into before in this thread, or None.

    Raises
    ------

    TypeException
      'keeper' is neither a list nor None.
    """
    if keeper is not None and not isinstance(keeper, list):
      raise TypeException('keeper', keeper, list)
    keepers = Rituals.__bytes_keepers__
    ident = threading.get_ident()
    before = keepers.get(ident, None)
    if keeper is None:
      keepers.pop(ident, None)
    else:
      keepers[ident] = keeper
    return before
