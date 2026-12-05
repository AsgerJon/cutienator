"""
QV4::MarkStack binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4mmdefs_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QV4::MarkStack to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QDeadlineTimer
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDeadlineTimer = WAIT['QDeadlineTimer']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class MarkStack(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::MarkStack: a plain Python object standing in
  front of one C++ QV4::MarkStack.

  C++ hands a QV4::MarkStack around as a copy, so every C++ QV4::MarkStack
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QV4::MarkStack that has a ritual and that Python can
  call so far, 7 names in all: 'push', 'isEmpty', 'remainingBeforeSoftLimit',
  'engine', 'drain', 'setSoftLimit', 'pop'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QV4::MarkStack that Python
  can read are attributes, 6 in all: 'm_top', 'm_base', 'm_softLimit',
  'm_hardLimit', 'm_engine', 'm_drainRecursion'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::MarkStack::~MarkStack()': the destructor: Python removes its
    C++ QV4::MarkStack by it, and has no other use for it.
  - Qt's 'writes the data member Heap::Base ** QV4::MarkStack::m_top': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member Heap::Base ** QV4::MarkStack::m_base': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member Heap::Base ** QV4::MarkStack::m_softLimit':
    a data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member Heap::Base ** QV4::MarkStack::m_hardLimit':
    a data member of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QV4::MarkStack is created at the first use, not by
    'QV4::MarkStack(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::MarkStack back gives a copy the ritual made for
    Python, in a new cute QV4::MarkStack.
  """

  #  The enums Qt writes inside QV4::MarkStack, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class DrainState(CuteNum, scoped=True):
    """
    The enum 'QV4::MarkStack::DrainState' of Qt, with the 2 names Qt gives in
    it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    Ongoing = Kee[int](0)
    Complete = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::MarkStack'

  #  What C++ makes a QV4::MarkStack of, unasked, where a QV4::MarkStack is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QV4::MarkStack is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QV4.ExecutionEngine',)

  #  Qt's '~QV4::MarkStack()'. Naming it makes this a value class: Python
  #  owns every C++ QV4::MarkStack behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN3QV49MarkStackD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::MarkStack, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_top = Field()
  m_base = Field()
  m_softLimit = Field()
  m_hardLimit = Field()
  m_engine = Field()
  m_drainRecursion = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_top.GET
  def _getM_top(self) -> Optional[int]:
    """
    Reads Qt's data member 'QV4::Heap::Base ** QV4::MarkStack::m_top'.
    """
    #  reads the data member Heap::Base ** QV4::MarkStack::m_top
    return self.uglySide.call('ritual_get_3QV49MarkStack5m_top')

  @m_base.GET
  def _getM_base(self) -> Optional[int]:
    """
    Reads Qt's data member 'QV4::Heap::Base ** QV4::MarkStack::m_base'.
    """
    #  reads the data member Heap::Base ** QV4::MarkStack::m_base
    return self.uglySide.call('ritual_get_3QV49MarkStack6m_base')

  @m_softLimit.GET
  def _getM_softLimit(self) -> Optional[int]:
    """
    Reads Qt's data member 'QV4::Heap::Base ** QV4::MarkStack::m_softLimit'.
    """
    #  reads the data member Heap::Base ** QV4::MarkStack::m_softLimit
    return self.uglySide.call('ritual_get_3QV49MarkStack11m_softLimit')

  @m_hardLimit.GET
  def _getM_hardLimit(self) -> Optional[int]:
    """
    Reads Qt's data member 'QV4::Heap::Base ** QV4::MarkStack::m_hardLimit'.
    """
    #  reads the data member Heap::Base ** QV4::MarkStack::m_hardLimit
    return self.uglySide.call('ritual_get_3QV49MarkStack11m_hardLimit')

  @m_engine.GET
  def _getM_engine(self) -> Optional[QV4.ExecutionEngine]:
    """
    Reads Qt's data member 'QV4::ExecutionEngine * QV4::MarkStack::m_engine'.
    """
    #  reads the data member ExecutionEngine * QV4::MarkStack::m_engine
    address = self.uglySide.call('ritual_get_3QV49MarkStack8m_engine')
    return QV4.ExecutionEngine._cuteAt(address)

  @m_drainRecursion.GET
  def _getM_drainRecursion(self) -> int:
    """
    Reads Qt's data member 'quintptr QV4::MarkStack::m_drainRecursion'.
    """
    #  reads the data member quintptr QV4::MarkStack::m_drainRecursion
    return self.uglySide.call('ritual_get_3QV49MarkStack16m_drainRecursion')

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QV4::MarkStack::isEmpty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-markstack.html#isEmpty
    """
    #  bool QV4::MarkStack::isEmpty() const
    return self.uglySide.call('ritual_ZNK3QV49MarkStack7isEmptyEv')

  def remainingBeforeSoftLimit(self) -> int:
    """
    Calls Qt's 'qptrdiff QV4::MarkStack::remainingBeforeSoftLimit() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-markstack.html#remainingBeforeSoftLimit
    """
    #  qptrdiff QV4::MarkStack::remainingBeforeSoftLimit() const
    return self.uglySide.call(
        'ritual_ZNK3QV49MarkStack24remainingBeforeSoftLimitEv',
    )

  def engine(self) -> Optional[QV4.ExecutionEngine]:
    """
    Calls Qt's 'ExecutionEngine *QV4::MarkStack::engine() const'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-markstack.html#engine

    Returns
    -------

    Optional[QV4.ExecutionEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  ExecutionEngine *QV4::MarkStack::engine() const
    address = self.uglySide.call('ritual_ZNK3QV49MarkStack6engineEv')
    return QV4.ExecutionEngine._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_engine.SET
  def _setM_engine(self, value: QV4.ExecutionEngine) -> None:
    """
    Writes Qt's data member 'QV4::ExecutionEngine *
    QV4::MarkStack::m_engine'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, (QV4.ExecutionEngine, NoneType)):
      raise TypeException('m_engine', value, QV4.ExecutionEngine, NoneType)
    #  writes the data member ExecutionEngine * QV4::MarkStack::m_engine
    self.uglySide.call(
        'ritual_set_3QV49MarkStack8m_engine', self._addressOf(value),
    )

  @m_drainRecursion.SET
  def _setM_drainRecursion(self, value: int) -> None:
    """
    Writes Qt's data member 'quintptr QV4::MarkStack::m_drainRecursion'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_drainRecursion', value, int)
    #  writes the data member quintptr QV4::MarkStack::m_drainRecursion
    self.uglySide.call('ritual_set_3QV49MarkStack16m_drainRecursion', value)

  @overload(int)
  def setSoftLimit(self, size: int) -> None:
    """
    Calls Qt's 'void QV4::MarkStack::setSoftLimit(size_t size)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-markstack.html#setSoftLimit

    Parameters
    ----------

    size : int
      Passed on as it is.
    """
    #  void QV4::MarkStack::setSoftLimit(size_t size)
    self.uglySide.call('ritual_ZN3QV49MarkStack12setSoftLimitEm', size)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> MarkStack:
    """
    Gives a new QV4::MarkStack made by Qt's copy constructor: a C++
    QV4::MarkStack of its own, which Python owns, holding what this one
    holds.
    """
    return MarkStack(self)

  def __deepcopy__(self, memo: dict) -> MarkStack:
    """As '__copy__': C++ copies a QV4::MarkStack whole."""
    return MarkStack(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(WAIT['QV4.ExecutionEngine'])
  @overload(NoneType)
  def __init__(self, engine: Optional[QV4.ExecutionEngine]) -> None:
    """
    Notes what was given, for Qt's 'QV4::MarkStack::MarkStack(ExecutionEngine
    *engine)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-markstack.html#MarkStack

    Parameters
    ----------

    engine : Optional[QV4.ExecutionEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QV4::MarkStack::MarkStack(ExecutionEngine *engine)
    self._noteCreation(MarkStack, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV49MarkStackC1EPNS_15ExecutionEngineE',
        self._addressOf(engine),
    ))

  @overload(THIS)
  def __init__(self, other: MarkStack) -> None:
    """
    Notes what was given, for Qt's 'QV4::MarkStack::MarkStack(const
    QV4::MarkStack &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-markstack.html#MarkStack

    Parameters
    ----------

    other : MarkStack
      Passed on as a value: Qt reads the C++ QV4::MarkStack, which stays
      Python's own.
    """
    #  QV4::MarkStack::MarkStack(const QV4::MarkStack &other)
    self._noteCreation(MarkStack, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV49MarkStackC1ERKS0_', self._valueOf(other),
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

  @overload(WAIT['QV4.Heap.Base'])
  @overload(NoneType)
  def push(self, m: Optional[QV4.Heap.Base]) -> None:
    """
    Calls Qt's 'void QV4::MarkStack::push(Heap::Base *m)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-markstack.html#push

    Parameters
    ----------

    m : Optional[QV4.Heap.Base]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QV4::MarkStack::push(Heap::Base *m)
    self.uglySide.call(
        'ritual_ZN3QV49MarkStack4pushEPNS_4Heap4BaseE', self._addressOf(m),
    )

  @overload()
  def drain(self) -> None:
    """
    Calls Qt's 'void QV4::MarkStack::drain()'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-markstack.html#drain
    """
    #  void QV4::MarkStack::drain()
    self.uglySide.call('ritual_ZN3QV49MarkStack5drainEv')

  @overload(QDeadlineTimer)
  def drain(self, deadline: QDeadlineTimer) -> DrainState:
    """
    Calls Qt's 'DrainState QV4::MarkStack::drain(QDeadlineTimer deadline)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-markstack.html#drain

    Parameters
    ----------

    deadline : QDeadlineTimer
      Passed on as a value: Qt reads the C++ QDeadlineTimer, which stays
      Python's own.

    Returns
    -------

    DrainState
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'DrainState(number)'
      gives.
    """
    #  DrainState QV4::MarkStack::drain(QDeadlineTimer deadline)
    return MarkStack.DrainState(self.uglySide.call(
        'ritual_ZN3QV49MarkStack5drainE14QDeadlineTimer',
        self._valueOf(deadline),
    ))

  def pop(self) -> Optional[QV4.Heap.Base]:
    """
    Calls Qt's 'Heap::Base *QV4::MarkStack::pop()'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-markstack.html#pop

    Returns
    -------

    Optional[QV4.Heap.Base]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Heap::Base *QV4::MarkStack::pop()
    address = self.uglySide.call('ritual_ZN3QV49MarkStack3popEv')
    return QV4.Heap.Base._cuteAt(address)
