"""
QVLABaseBase binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qvarlengtharray.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QVLABaseBase(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QVLABaseBase: a plain Python object standing in front
  of one C++ QVLABaseBase.

  C++ hands a QVLABaseBase around as a copy, so every C++ QVLABaseBase behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QVLABaseBase that has a ritual and that Python can
  call so far, 4 names in all: 'verify', 'capacity', 'size', 'empty'. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QVLABaseBase that Python can read are attributes, 3 in all: 'a', 's',
  'ptr'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QVLABaseBase::~QVLABaseBase()': the destructor: Python removes its
    C++ QVLABaseBase by it, and has no other use for it.
  - Qt's 'QVLABaseBase::QVLABaseBase(QVLABaseBase &&a0)': takes a type Python
    has no way to hand over yet.
  - Qt's 'QVLABaseBase &QVLABaseBase::operator=(const QVLABaseBase &a0)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QVLABaseBase &QVLABaseBase::operator=(QVLABaseBase &&a0)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'writes the data member void * QVLABaseBase::ptr': a data member of
    a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QVLABaseBase is created by 'QVLABaseBase(...)' at once where it
    is handed a cute object, a list, a map or memory, which Qt reads as it is
    then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QVLABaseBase back gives a copy the ritual made for
    Python, in a new cute QVLABaseBase.
  """

  #  The classes Qt writes inside QVLABaseBase, each a class in here as in
  #  C++.

  class free_deleter(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QVLABaseBase::free_deleter: a plain Python object
    standing in front of one C++ QVLABaseBase::free_deleter.

    C++ hands a QVLABaseBase::free_deleter around as a copy, so every C++
    QVLABaseBase::free_deleter behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QVLABaseBase::free_deleter that has a ritual and
    that Python can call so far, 1 name in all: '__call__'. It can be made
    from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QVLABaseBase::free_deleter::~free_deleter()': the destructor:
      Python removes its C++ QVLABaseBase::free_deleter by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QVLABaseBase::free_deleter is created by
      'QVLABaseBase::free_deleter(...)' at once where it is handed a cute
      object, a list, a map or memory, which Qt reads as it is then, as C++
      does; else at the first use.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QVLABaseBase::free_deleter back gives a copy the
      ritual made for Python, in a new cute QVLABaseBase::free_deleter.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QVLABaseBase::free_deleter'

    #  Qt's '~QVLABaseBase::free_deleter()'. Naming it makes this a value
    #  class: Python owns every C++ QVLABaseBase::free_deleter behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN12QVLABaseBase12free_deleterD1Ev'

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

    def __copy__(self) -> free_deleter:
      """
      Gives a new QVLABaseBase::free_deleter made by Qt's copy constructor: a
      C++ QVLABaseBase::free_deleter of its own, which Python owns, holding
      what this one holds.
      """
      return QVLABaseBase.free_deleter(self)

    def __deepcopy__(self, memo: dict) -> free_deleter:
      """As '__copy__': C++ copies a QVLABaseBase::free_deleter whole."""
      return QVLABaseBase.free_deleter(self)

    @overload(object)
    def __call__(self, p: object) -> None:
      """
      Calls Qt's 'void QVLABaseBase::free_deleter::operator()(void *p)
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qvlabasebase-free_deleter.html#operator()

      Parameters
      ----------

      p : object
        Memory Qt writes: a writable object with the buffer protocol, as a
        bytearray, a writable memoryview or an array.array, as large as Qt
        needs: Python cannot know how much Qt writes there. Qt is handed
        where it begins. An int is taken as an address and passed on as it
        is, and None as no address.
      """
      #  void QVLABaseBase::free_deleter::operator()(void *p) const
      p = self._memoryOf(p, None, True)
      self.uglySide.call('ritual_ZNK12QVLABaseBase12free_deleterclEPv', p[0])

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QVLABaseBase::free_deleter::free_deleter()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qvlabasebase-free_deleter.html#free_deleter
      """
      #  QVLABaseBase::free_deleter::free_deleter()
      self._noteCreation(QVLABaseBase.free_deleter, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN12QVLABaseBase12free_deleterC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QVLABaseBase.free_deleter) -> None:
      """
      Calls Qt's 'QVLABaseBase::free_deleter::free_deleter(const
      QVLABaseBase::free_deleter &other)' at once, as C++ does: Qt reads what
      it is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qvlabasebase-free_deleter.html#free_deleter

      Parameters
      ----------

      other : QVLABaseBase.free_deleter
        Passed on as a value: Qt reads the C++ QVLABaseBase::free_deleter,
        which stays Python's own.
      """
      #  QVLABaseBase::free_deleter::free_deleter(const
      #      QVLABaseBase::free_deleter &other)
      self._noteCreation(QVLABaseBase.free_deleter, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN12QVLABaseBase12free_deleterC1ERKS0_',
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
  __qt_class__ = 'QVLABaseBase'

  #  Qt's '~QVLABaseBase()'. Naming it makes this a value class: Python owns
  #  every C++ QVLABaseBase behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12QVLABaseBaseD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QVLABaseBase, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  a = Field()
  s = Field()
  ptr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @a.GET
  def _getA(self) -> int:
    """
    Reads Qt's data member 'qsizetype QVLABaseBase::a'.
    """
    #  reads the data member qsizetype QVLABaseBase::a
    return self.uglySide.call('ritual_get_12QVLABaseBase1a')

  @s.GET
  def _getS(self) -> int:
    """
    Reads Qt's data member 'qsizetype QVLABaseBase::s'.
    """
    #  reads the data member qsizetype QVLABaseBase::s
    return self.uglySide.call('ritual_get_12QVLABaseBase1s')

  @ptr.GET
  def _getPtr(self) -> Optional[int]:
    """
    Reads Qt's data member 'void * QVLABaseBase::ptr'.
    """
    #  reads the data member void * QVLABaseBase::ptr
    return self.uglySide.call('ritual_get_12QVLABaseBase3ptr')

  def capacity(self) -> int:
    """
    Calls Qt's 'size_type QVLABaseBase::capacity() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvlabasebase.html#capacity
    """
    #  size_type QVLABaseBase::capacity() const
    return self.uglySide.call('ritual_ZNK12QVLABaseBase8capacityEv')

  def size(self) -> int:
    """
    Calls Qt's 'size_type QVLABaseBase::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvlabasebase.html#size
    """
    #  size_type QVLABaseBase::size() const
    return self.uglySide.call('ritual_ZNK12QVLABaseBase4sizeEv')

  def empty(self) -> bool:
    """
    Calls Qt's 'bool QVLABaseBase::empty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvlabasebase.html#empty
    """
    #  bool QVLABaseBase::empty() const
    return self.uglySide.call('ritual_ZNK12QVLABaseBase5emptyEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @a.SET
  def _setA(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QVLABaseBase::a'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('a', value, int)
    #  writes the data member qsizetype QVLABaseBase::a
    self.uglySide.call('ritual_set_12QVLABaseBase1a', value)

  @s.SET
  def _setS(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QVLABaseBase::s'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('s', value, int)
    #  writes the data member qsizetype QVLABaseBase::s
    self.uglySide.call('ritual_set_12QVLABaseBase1s', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QVLABaseBase:
    """
    Gives a new QVLABaseBase made by Qt's copy constructor: a C++
    QVLABaseBase of its own, which Python owns, holding what this one holds.
    """
    return QVLABaseBase(self)

  def __deepcopy__(self, memo: dict) -> QVLABaseBase:
    """As '__copy__': C++ copies a QVLABaseBase whole."""
    return QVLABaseBase(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QVLABaseBase::QVLABaseBase()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qvlabasebase.html#QVLABaseBase
    """
    #  QVLABaseBase::QVLABaseBase()
    self._noteCreation(QVLABaseBase, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN12QVLABaseBaseC1Ev',
    ))

  @overload(THIS)
  def __init__(self, a0: QVLABaseBase) -> None:
    """
    Calls Qt's 'QVLABaseBase::QVLABaseBase(const QVLABaseBase &a0)' at once,
    as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qvlabasebase.html#QVLABaseBase

    Parameters
    ----------

    a0 : QVLABaseBase
      Passed on as a value: Qt reads the C++ QVLABaseBase, which stays
      Python's own.
    """
    #  QVLABaseBase::QVLABaseBase(const QVLABaseBase &a0)
    self._noteCreation(QVLABaseBase, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN12QVLABaseBaseC1ERKS_', self._valueOf(a0),
    ))
    self._getUglySide()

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

  @overload()
  @overload(int)
  @overload(int, int)
  def verify(self, pos: int = 0, n: int = 1) -> None:
    """
    Calls Qt's 'void QVLABaseBase::verify(qsizetype pos, qsizetype n) const'.

    Qt's own words: https://doc.qt.io/qt-6/qvlabasebase.html#verify

    Parameters
    ----------

    pos : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then 1.
    """
    #  void QVLABaseBase::verify(qsizetype pos, qsizetype n) const
    self.uglySide.call('ritual_ZNK12QVLABaseBase6verifyExx', pos, n)
