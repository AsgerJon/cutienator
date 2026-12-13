"""
QNativeInterface::QWaylandScreen binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qscreen_platform.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ...cute import AbstractCute, CuteMixin, MetaCute
from ...occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QWaylandScreen(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QNativeInterface::QWaylandScreen: a plain Python
  object standing in front of one C++ QNativeInterface::QWaylandScreen.

  What exists
  -----------

  Every function of Qt's QNativeInterface::QWaylandScreen that has a ritual
  and that Python can call so far, 1 name in all: 'output'. It can be made
  from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QNativeInterface::QWaylandScreen::~QWaylandScreen()': the
    destructor: Python never removes a C++ QNativeInterface::QWaylandScreen.

  What has no ritual
  ------------------

  4 of the 7 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QNativeInterface::QWaylandScreen is created at the first use, not
    by 'QNativeInterface::QWaylandScreen(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QNativeInterface::QWaylandScreen.
  - A class of a program built on QNativeInterface::QWaylandScreen writes a
    function of '__virtual_functions__' in the shape of the cute function of
    its name. Where Qt hands text as C has it, it is handed a 'str'; where Qt
    hands memory, an address as a whole number, bytes as 'bytes', or memory
    to fill as a memoryview for the call alone; a number Qt takes back
    through its address it gives back after its result. See
    'CuteMixin._turnHanded'.
  """

  #  The classes Qt writes inside QNativeInterface::QWaylandScreen, each a
  #  class in here as in C++.

  class TypeInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QNativeInterface::QWaylandScreen::TypeInfo: a plain
    Python object standing in front of one C++
    QNativeInterface::QWaylandScreen::TypeInfo.

    C++ hands a QNativeInterface::QWaylandScreen::TypeInfo around as a copy,
    so every C++ QNativeInterface::QWaylandScreen::TypeInfo behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QNativeInterface::QWaylandScreen::TypeInfo yet. It
    can be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QNativeInterface::QWaylandScreen::TypeInfo::~TypeInfo()': the
      destructor: Python removes its C++
      QNativeInterface::QWaylandScreen::TypeInfo by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QNativeInterface::QWaylandScreen::TypeInfo is created by
      'QNativeInterface::QWaylandScreen::TypeInfo(...)' at once where it is
      handed a cute object, a list, a map or memory, which Qt reads as it is
      then, as C++ does; else at the first use.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QNativeInterface::QWaylandScreen::TypeInfo back
      gives a copy the ritual made for Python, in a new cute
      QNativeInterface::QWaylandScreen::TypeInfo.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QNativeInterface::QWaylandScreen::TypeInfo'

    #  Qt's '~QNativeInterface::QWaylandScreen::TypeInfo()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QNativeInterface::QWaylandScreen::TypeInfo behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN16QNativeInterface14QWaylandScreen8TypeInfoD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TypeInfo:
      """
      Gives a new QNativeInterface::QWaylandScreen::TypeInfo made by Qt's
      copy constructor: a C++ QNativeInterface::QWaylandScreen::TypeInfo of
      its own, which Python owns, holding what this one holds.
      """
      return QWaylandScreen.TypeInfo(self)

    def __deepcopy__(self, memo: dict) -> TypeInfo:
      """As '__copy__': C++ copies a QNativeInterface::QWaylandScreen::TypeInfo whole."""
      return QWaylandScreen.TypeInfo(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QNativeInterface::QWaylandScreen::TypeInfo::TypeInfo()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qnativeinterface-qwaylandscreen-typeinfo.html
      """
      #  QNativeInterface::QWaylandScreen::TypeInfo::TypeInfo()
      self._noteCreation(QWaylandScreen.TypeInfo, lambda: Rituals.callFrom(
          'QtGui',
          'ritual_ZN16QNativeInterface14QWaylandScreen8TypeInfoC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QWaylandScreen.TypeInfo) -> None:
      """
      Calls Qt's 'QNativeInterface::QWaylandScreen::TypeInfo::TypeInfo(const
      QNativeInterface::QWaylandScreen::TypeInfo &other)' at once, as C++
      does: Qt reads what it is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qnativeinterface-qwaylandscreen-typeinfo.html

      Parameters
      ----------

      other : QWaylandScreen.TypeInfo
        Passed on as a value: Qt reads the C++
        QNativeInterface::QWaylandScreen::TypeInfo, which stays Python's own.
      """
      #  QNativeInterface::QWaylandScreen::TypeInfo::TypeInfo(const
      #      QNativeInterface::QWaylandScreen::TypeInfo &other)
      self._noteCreation(QWaylandScreen.TypeInfo, lambda: Rituals.callFrom(
          'QtGui',
          'ritual_ZN16QNativeInterface14QWaylandScreen8TypeInfoC1ERKS1_',
          self._valueOf(other),
      ))
      self._getUglySide()

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QNativeInterface::QWaylandScreen'

  #  A C++ QNativeInterface::QWaylandScreen Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QNativeInterface_QWaylandScreen'

  #  The functions Qt calls itself that QNativeInterface::QWaylandScreen is
  #  the first to declare. A class of a program built on it can write one
  #  anew, and Qt then calls that. For each name: the key C++ knows the
  #  function by, what it gives, and what it takes.
  __virtual_functions__ = {
      'output': (
          ('_ZNK16QNativeInterface14QWaylandScreen6outputEv',
           ('address', 'memory', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @AbstractCute
  def output(self) -> Optional[int]:
    """
    Qt's 'wl_output *QNativeInterface::QWaylandScreen::output() const', an
    abstract method: a class built on QWaylandScreen writes it, and Qt calls
    what it wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-qwaylandscreen.html#output

    Returns
    -------

    Optional[int]
      The address to give Qt, a whole number, or None for no address.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QWaylandScreen, as
      'super().output()': Qt has no 'output' of its own to run.
    """
    #  wl_output *QNativeInterface::QWaylandScreen::output() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QNativeInterface::QWaylandScreen has no 'output'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK16QNativeInterface14QWaylandScreen6outputEv',
    )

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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QNativeInterface::QWaylandScreen::QWaylandScreen()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-qwaylandscreen.html
    """
    #  QNativeInterface::QWaylandScreen::QWaylandScreen()
    self._noteCreation(QWaylandScreen, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN16QNativeInterface14QWaylandScreenC1Ev',
    ))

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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
