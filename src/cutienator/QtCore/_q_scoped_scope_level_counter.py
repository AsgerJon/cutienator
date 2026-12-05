"""
QScopedScopeLevelCounter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qthread_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QScopedScopeLevelCounter to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QThreadData
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QThreadData = WAIT['QThreadData']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QScopedScopeLevelCounter(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QScopedScopeLevelCounter: a plain Python object
  standing in front of one C++ QScopedScopeLevelCounter.

  C++ hands a QScopedScopeLevelCounter around as a copy, so every C++
  QScopedScopeLevelCounter behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QScopedScopeLevelCounter yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QScopedScopeLevelCounter that Python can read are attributes, 1 in all:
  'threadData'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QScopedScopeLevelCounter::~QScopedScopeLevelCounter()': the
    destructor: Python removes its C++ QScopedScopeLevelCounter by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QScopedScopeLevelCounter is created at the first use, not by
    'QScopedScopeLevelCounter(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QScopedScopeLevelCounter back gives a copy the ritual
    made for Python, in a new cute QScopedScopeLevelCounter.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QScopedScopeLevelCounter'

  #  What C++ makes a QScopedScopeLevelCounter of, unasked, where a
  #  QScopedScopeLevelCounter is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QScopedScopeLevelCounter is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QThreadData',)

  #  Qt's '~QScopedScopeLevelCounter()'. Naming it makes this a value class:
  #  Python owns every C++ QScopedScopeLevelCounter behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QScopedScopeLevelCounterD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QScopedScopeLevelCounter, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  threadData = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @threadData.GET
  def _getThreadData(self) -> Optional[QThreadData]:
    """
    Reads Qt's data member 'QThreadData *
    QScopedScopeLevelCounter::threadData'.
    """
    #  reads the data member QThreadData *
    #      QScopedScopeLevelCounter::threadData
    address = self.uglySide.call(
        'ritual_get_24QScopedScopeLevelCounter10threadData',
    )
    from . import QThreadData
    return QThreadData._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @threadData.SET
  def _setThreadData(self, value: QThreadData) -> None:
    """
    Writes Qt's data member 'QThreadData *
    QScopedScopeLevelCounter::threadData'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QThreadData
    if not isinstance(value, (QThreadData, NoneType)):
      raise TypeException('threadData', value, QThreadData, NoneType)
    #  writes the data member QThreadData *
    #      QScopedScopeLevelCounter::threadData
    self.uglySide.call(
        'ritual_set_24QScopedScopeLevelCounter10threadData',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QScopedScopeLevelCounter:
    """
    Gives a new QScopedScopeLevelCounter made by Qt's copy constructor: a C++
    QScopedScopeLevelCounter of its own, which Python owns, holding what this
    one holds.
    """
    return QScopedScopeLevelCounter(self)

  def __deepcopy__(self, memo: dict) -> QScopedScopeLevelCounter:
    """As '__copy__': C++ copies a QScopedScopeLevelCounter whole."""
    return QScopedScopeLevelCounter(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QThreadData)
  @overload(NoneType)
  def __init__(self, threadData: Optional[QThreadData]) -> None:
    """
    Notes what was given, for Qt's
    'QScopedScopeLevelCounter::QScopedScopeLevelCounter(QThreadData
    *threadData)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscopedscopelevelcounter.html

    Parameters
    ----------

    threadData : Optional[QThreadData]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QScopedScopeLevelCounter::QScopedScopeLevelCounter(QThreadData
    #      *threadData)
    self._noteCreation(QScopedScopeLevelCounter, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN24QScopedScopeLevelCounterC1EP11QThreadData',
        self._addressOf(threadData),
    ))

  @overload(THIS)
  def __init__(self, other: QScopedScopeLevelCounter) -> None:
    """
    Notes what was given, for Qt's
    'QScopedScopeLevelCounter::QScopedScopeLevelCounter(const
    QScopedScopeLevelCounter &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscopedscopelevelcounter.html

    Parameters
    ----------

    other : QScopedScopeLevelCounter
      Passed on as a value: Qt reads the C++ QScopedScopeLevelCounter, which
      stays Python's own.
    """
    #  QScopedScopeLevelCounter::QScopedScopeLevelCounter(const
    #      QScopedScopeLevelCounter &other)
    self._noteCreation(QScopedScopeLevelCounter, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN24QScopedScopeLevelCounterC1ERKS_',
        self._valueOf(other),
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
