"""
QNativeInterface::QWaylandApplication binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qguiapplication_platform.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ...cute import AbstractCute, CuteMixin, MetaCute
from ...occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QWaylandApplication(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QNativeInterface::QWaylandApplication: a plain Python
  object standing in front of one C++ QNativeInterface::QWaylandApplication.

  What exists
  -----------

  Every function of Qt's QNativeInterface::QWaylandApplication that has a
  ritual and that Python can call so far, 9 names in all: 'display',
  'compositor', 'seat', 'keyboard', 'pointer', 'touch', 'lastInputSerial',
  'lastInputSeat', 'xkbContext'. It can be made from Python, in 1 way; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QNativeInterface::QWaylandApplication::~QWaylandApplication()': the
    destructor: Python never removes a C++
    QNativeInterface::QWaylandApplication.

  What has no ritual
  ------------------

  4 of the 15 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QNativeInterface::QWaylandApplication is created at the first
    use, not by 'QNativeInterface::QWaylandApplication(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QNativeInterface::QWaylandApplication.
  - A class of a program built on QNativeInterface::QWaylandApplication
    writes a function of '__virtual_functions__' in the shape of the cute
    function of its name. Where Qt hands text as C has it, it is handed a
    'str'; where Qt hands memory, an address as a whole number, bytes as
    'bytes', or memory to fill as a memoryview for the call alone; a number
    Qt takes back through its address it gives back after its result. See
    'CuteMixin._turnHanded'.
  """

  #  The classes Qt writes inside QNativeInterface::QWaylandApplication, each
  #  a class in here as in C++.

  class TypeInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QNativeInterface::QWaylandApplication::TypeInfo: a
    plain Python object standing in front of one C++
    QNativeInterface::QWaylandApplication::TypeInfo.

    C++ hands a QNativeInterface::QWaylandApplication::TypeInfo around as a
    copy, so every C++ QNativeInterface::QWaylandApplication::TypeInfo behind
    a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QNativeInterface::QWaylandApplication::TypeInfo yet.
    It can be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QNativeInterface::QWaylandApplication::TypeInfo::~TypeInfo()':
      the destructor: Python removes its C++
      QNativeInterface::QWaylandApplication::TypeInfo by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ QNativeInterface::QWaylandApplication::TypeInfo is created by
      'QNativeInterface::QWaylandApplication::TypeInfo(...)' at once where it
      is handed a cute object, a list, a map or memory, which Qt reads as it
      is then, as C++ does; else at the first use.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QNativeInterface::QWaylandApplication::TypeInfo
      back gives a copy the ritual made for Python, in a new cute
      QNativeInterface::QWaylandApplication::TypeInfo.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QNativeInterface::QWaylandApplication::TypeInfo'

    #  Qt's '~QNativeInterface::QWaylandApplication::TypeInfo()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QNativeInterface::QWaylandApplication::TypeInfo behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN16QNativeInterface19QWaylandApplication8TypeInfoD1Ev')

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
      Gives a new QNativeInterface::QWaylandApplication::TypeInfo made by
      Qt's copy constructor: a C++
      QNativeInterface::QWaylandApplication::TypeInfo of its own, which
      Python owns, holding what this one holds.
      """
      return QWaylandApplication.TypeInfo(self)

    def __deepcopy__(self, memo: dict) -> TypeInfo:
      """As '__copy__': C++ copies a QNativeInterface::QWaylandApplication::TypeInfo whole."""
      return QWaylandApplication.TypeInfo(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QNativeInterface::QWaylandApplication::TypeInfo::TypeInfo()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qnativeinterface-qwaylandapplication-typeinfo.html
      """
      #  QNativeInterface::QWaylandApplication::TypeInfo::TypeInfo()
      self._noteCreation(
          QWaylandApplication.TypeInfo, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN16QNativeInterface19QWaylandApplication8TypeInfoC1E'
              'v',
          ))

    @overload(THIS)
    def __init__(self, other: QWaylandApplication.TypeInfo) -> None:
      """
      Calls Qt's
      'QNativeInterface::QWaylandApplication::TypeInfo::TypeInfo(const
      QNativeInterface::QWaylandApplication::TypeInfo &other)' at once, as
      C++ does: Qt reads what it is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qnativeinterface-qwaylandapplication-typeinfo.html

      Parameters
      ----------

      other : QWaylandApplication.TypeInfo
        Passed on as a value: Qt reads the C++
        QNativeInterface::QWaylandApplication::TypeInfo, which stays Python's
        own.
      """
      #  QNativeInterface::QWaylandApplication::TypeInfo::TypeInfo(const
      #      QNativeInterface::QWaylandApplication::TypeInfo &other)
      self._noteCreation(
          QWaylandApplication.TypeInfo, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN16QNativeInterface19QWaylandApplication8TypeInfoC1E'
              'RKS1_',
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
  __qt_class__ = 'QNativeInterface::QWaylandApplication'

  #  A C++ QNativeInterface::QWaylandApplication Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QNativeInterface_QWaylandApplication'

  #  The functions Qt calls itself that QNativeInterface::QWaylandApplication
  #  is the first to declare. A class of a program built on it can write one
  #  anew, and Qt then calls that. For each name: the key C++ knows the
  #  function by, what it gives, and what it takes.
  __virtual_functions__ = {
      'display': (
          ('_ZNK16QNativeInterface19QWaylandApplication7displayEv',
           ('address', 'memory', ''),
           ()),
      ),
      'compositor': (
          ('_ZNK16QNativeInterface19QWaylandApplication10compositorEv',
           ('address', 'memory', ''),
           ()),
      ),
      'seat': (
          ('_ZNK16QNativeInterface19QWaylandApplication4seatEv',
           ('address', 'memory', ''),
           ()),
      ),
      'keyboard': (
          ('_ZNK16QNativeInterface19QWaylandApplication8keyboardEv',
           ('address', 'memory', ''),
           ()),
      ),
      'pointer': (
          ('_ZNK16QNativeInterface19QWaylandApplication7pointerEv',
           ('address', 'memory', ''),
           ()),
      ),
      'touch': (
          ('_ZNK16QNativeInterface19QWaylandApplication5touchEv',
           ('address', 'memory', ''),
           ()),
      ),
      'lastInputSerial': (
          ('_ZNK16QNativeInterface19QWaylandApplication15lastInputSerialEv',
           ('unsigned int', 'number', ''),
           ()),
      ),
      'lastInputSeat': (
          ('_ZNK16QNativeInterface19QWaylandApplication13lastInputSeatEv',
           ('address', 'memory', ''),
           ()),
      ),
      'xkbContext': (
          ('_ZNK16QNativeInterface19QWaylandApplication10xkbContextEv',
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
  def display(self) -> Optional[int]:
    """
    Qt's 'wl_display *QNativeInterface::QWaylandApplication::display()
    const', an abstract method: a class built on QWaylandApplication writes
    it, and Qt calls what it wrote. No object is made of a class that leaves
    it unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt
    made of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-qwaylandapplication.html#display

    Returns
    -------

    Optional[int]
      The address to give Qt, a whole number, or None for no address.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QWaylandApplication, as 'super().display()': Qt has no 'display' of its
      own to run.
    """
    #  wl_display *QNativeInterface::QWaylandApplication::display() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QNativeInterface::QWaylandApplication has no
      'display' of its own: it is an abstract method, which '%s' writes
      itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK16QNativeInterface19QWaylandApplication7displayEv',
    )

  @AbstractCute
  def compositor(self) -> Optional[int]:
    """
    Qt's 'wl_compositor *QNativeInterface::QWaylandApplication::compositor()
    const', an abstract method: a class built on QWaylandApplication writes
    it, and Qt calls what it wrote. No object is made of a class that leaves
    it unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt
    made of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-qwaylandapplication.html

    Returns
    -------

    Optional[int]
      The address to give Qt, a whole number, or None for no address.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QWaylandApplication, as 'super().compositor()': Qt has no 'compositor'
      of its own to run.
    """
    #  wl_compositor *QNativeInterface::QWaylandApplication::compositor()
    #      const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QNativeInterface::QWaylandApplication has no
      'compositor' of its own: it is an abstract method, which '%s' writes
      itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK16QNativeInterface19QWaylandApplication10compositorEv',
    )

  @AbstractCute
  def seat(self) -> Optional[int]:
    """
    Qt's 'wl_seat *QNativeInterface::QWaylandApplication::seat() const', an
    abstract method: a class built on QWaylandApplication writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-qwaylandapplication.html#seat

    Returns
    -------

    Optional[int]
      The address to give Qt, a whole number, or None for no address.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QWaylandApplication, as 'super().seat()': Qt has no 'seat' of its own
      to run.
    """
    #  wl_seat *QNativeInterface::QWaylandApplication::seat() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QNativeInterface::QWaylandApplication has no
      'seat' of its own: it is an abstract method, which '%s' writes
      itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK16QNativeInterface19QWaylandApplication4seatEv',
    )

  @AbstractCute
  def keyboard(self) -> Optional[int]:
    """
    Qt's 'wl_keyboard *QNativeInterface::QWaylandApplication::keyboard()
    const', an abstract method: a class built on QWaylandApplication writes
    it, and Qt calls what it wrote. No object is made of a class that leaves
    it unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt
    made of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-qwaylandapplication.html#keyboard

    Returns
    -------

    Optional[int]
      The address to give Qt, a whole number, or None for no address.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QWaylandApplication, as 'super().keyboard()': Qt has no 'keyboard' of
      its own to run.
    """
    #  wl_keyboard *QNativeInterface::QWaylandApplication::keyboard() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QNativeInterface::QWaylandApplication has no
      'keyboard' of its own: it is an abstract method, which '%s' writes
      itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK16QNativeInterface19QWaylandApplication8keyboardEv',
    )

  @AbstractCute
  def pointer(self) -> Optional[int]:
    """
    Qt's 'wl_pointer *QNativeInterface::QWaylandApplication::pointer()
    const', an abstract method: a class built on QWaylandApplication writes
    it, and Qt calls what it wrote. No object is made of a class that leaves
    it unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt
    made of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-qwaylandapplication.html#pointer

    Returns
    -------

    Optional[int]
      The address to give Qt, a whole number, or None for no address.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QWaylandApplication, as 'super().pointer()': Qt has no 'pointer' of its
      own to run.
    """
    #  wl_pointer *QNativeInterface::QWaylandApplication::pointer() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QNativeInterface::QWaylandApplication has no
      'pointer' of its own: it is an abstract method, which '%s' writes
      itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK16QNativeInterface19QWaylandApplication7pointerEv',
    )

  @AbstractCute
  def touch(self) -> Optional[int]:
    """
    Qt's 'wl_touch *QNativeInterface::QWaylandApplication::touch() const', an
    abstract method: a class built on QWaylandApplication writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-qwaylandapplication.html#touch

    Returns
    -------

    Optional[int]
      The address to give Qt, a whole number, or None for no address.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QWaylandApplication, as 'super().touch()': Qt has no 'touch' of its own
      to run.
    """
    #  wl_touch *QNativeInterface::QWaylandApplication::touch() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QNativeInterface::QWaylandApplication has no
      'touch' of its own: it is an abstract method, which '%s' writes
      itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK16QNativeInterface19QWaylandApplication5touchEv',
    )

  @AbstractCute
  def lastInputSerial(self) -> int:
    """
    Qt's 'uint QNativeInterface::QWaylandApplication::lastInputSerial()
    const', an abstract method: a class built on QWaylandApplication writes
    it, and Qt calls what it wrote. No object is made of a class that leaves
    it unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt
    made of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-qwaylandapplication.html

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QWaylandApplication, as 'super().lastInputSerial()': Qt has no
      'lastInputSerial' of its own to run.
    """
    #  uint QNativeInterface::QWaylandApplication::lastInputSerial() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QNativeInterface::QWaylandApplication has no
      'lastInputSerial' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK16QNativeInterface19QWaylandApplication15lastInputSerial'
        'Ev',
    )

  @AbstractCute
  def lastInputSeat(self) -> Optional[int]:
    """
    Qt's 'wl_seat *QNativeInterface::QWaylandApplication::lastInputSeat()
    const', an abstract method: a class built on QWaylandApplication writes
    it, and Qt calls what it wrote. No object is made of a class that leaves
    it unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt
    made of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-qwaylandapplication.html

    Returns
    -------

    Optional[int]
      The address to give Qt, a whole number, or None for no address.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QWaylandApplication, as 'super().lastInputSeat()': Qt has no
      'lastInputSeat' of its own to run.
    """
    #  wl_seat *QNativeInterface::QWaylandApplication::lastInputSeat() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QNativeInterface::QWaylandApplication has no
      'lastInputSeat' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK16QNativeInterface19QWaylandApplication13lastInputSeatEv',
    )

  @AbstractCute
  def xkbContext(self) -> Optional[int]:
    """
    Qt's 'xkb_context *QNativeInterface::QWaylandApplication::xkbContext()
    const', an abstract method: a class built on QWaylandApplication writes
    it, and Qt calls what it wrote. No object is made of a class that leaves
    it unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt
    made of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-qwaylandapplication.html

    Returns
    -------

    Optional[int]
      The address to give Qt, a whole number, or None for no address.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QWaylandApplication, as 'super().xkbContext()': Qt has no 'xkbContext'
      of its own to run.
    """
    #  xkb_context *QNativeInterface::QWaylandApplication::xkbContext() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QNativeInterface::QWaylandApplication has no
      'xkbContext' of its own: it is an abstract method, which '%s' writes
      itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK16QNativeInterface19QWaylandApplication10xkbContextEv',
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
    'QNativeInterface::QWaylandApplication::QWaylandApplication()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-qwaylandapplication.html
    """
    #  QNativeInterface::QWaylandApplication::QWaylandApplication()
    self._noteCreation(QWaylandApplication, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN16QNativeInterface19QWaylandApplicationC1Ev',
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
