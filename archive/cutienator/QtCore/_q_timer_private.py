"""
QTimerPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qtimer_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QTimerPrivate to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import Qt, QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QChronoTimer, QTimer
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QChronoTimer = WAIT['QChronoTimer']
  QTimer = WAIT['QTimer']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTimerPrivate(QObjectPrivate):
  """
  The cute side of Qt's QTimerPrivate: a plain Python object standing in
  front of one C++ QTimerPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QTimerPrivate is built on
  Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QTimerPrivate that has a ritual and that Python can
  call so far, 8 names in all: 'setIntervalDuration', 'setInterval',
  'isActive', '_qt_property_inter_offset',
  '_qt_property_intervalDuration_offset', '_qt_property_single_offset',
  '_qt_property_type_offset', '_qt_property_isActiveData_offset'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QTimerPrivate that Python can read are attributes, 3 in all: 'id', 'q',
  'isQTimer'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTimerPrivate::~QTimerPrivate()': the destructor: Python never
    removes a C++ QTimerPrivate.

  What to expect
  --------------

  - The C++ QTimerPrivate is created at the first use, not by
    'QTimerPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QTimerPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _qt_property_inter_offset() -> int:
    """
    Calls Qt's 'size_t QTimerPrivate::_qt_property_inter_offset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtimerprivate.html#_qt_property_inter_offset
    """
    #  size_t QTimerPrivate::_qt_property_inter_offset()
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN13QTimerPrivate25_qt_property_inter_offsetEv',
    )

  @staticmethod
  def _qt_property_intervalDuration_offset() -> int:
    """
    Calls Qt's 'size_t
    QTimerPrivate::_qt_property_intervalDuration_offset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtimerprivate.html
    """
    #  size_t QTimerPrivate::_qt_property_intervalDuration_offset()
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN13QTimerPrivate36_qt_property_intervalDuration_offsetEv',
    )

  @staticmethod
  def _qt_property_single_offset() -> int:
    """
    Calls Qt's 'size_t QTimerPrivate::_qt_property_single_offset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtimerprivate.html#_qt_property_single_offset
    """
    #  size_t QTimerPrivate::_qt_property_single_offset()
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN13QTimerPrivate26_qt_property_single_offsetEv',
    )

  @staticmethod
  def _qt_property_type_offset() -> int:
    """
    Calls Qt's 'size_t QTimerPrivate::_qt_property_type_offset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtimerprivate.html#_qt_property_type_offset
    """
    #  size_t QTimerPrivate::_qt_property_type_offset()
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN13QTimerPrivate24_qt_property_type_offsetEv',
    )

  @staticmethod
  def _qt_property_isActiveData_offset() -> int:
    """
    Calls Qt's 'size_t QTimerPrivate::_qt_property_isActiveData_offset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtimerprivate.html
    """
    #  size_t QTimerPrivate::_qt_property_isActiveData_offset()
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN13QTimerPrivate32_qt_property_isActiveData_offsetEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTimerPrivate'

  #  What C++ makes a QTimerPrivate of, unasked, where a QTimerPrivate is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QTimerPrivate is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QTimer',)

  #  A C++ QTimerPrivate Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QTimerPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTimerPrivate, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  id = Field()
  q = Field()
  isQTimer = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @id.GET
  def _getId(self) -> Qt.TimerId:
    """
    Reads Qt's data member 'Qt::TimerId QTimerPrivate::id'.
    """
    #  reads the data member Qt::TimerId QTimerPrivate::id
    return Qt.TimerId(self.uglySide.call('ritual_get_13QTimerPrivate2id'))

  @q.GET
  def _getQ(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject * QTimerPrivate::q'.
    """
    #  reads the data member QObject * QTimerPrivate::q
    address = self.uglySide.call('ritual_get_13QTimerPrivate1q')
    from . import QObject
    return QObject._cuteAt(address)

  @isQTimer.GET
  def _getIsQTimer(self) -> bool:
    """
    Reads Qt's data member 'bool QTimerPrivate::isQTimer'.
    """
    #  reads the data member const bool QTimerPrivate::isQTimer
    return self.uglySide.call('ritual_get_13QTimerPrivate8isQTimer')

  def isActive(self) -> bool:
    """
    Calls Qt's 'bool QTimerPrivate::isActive() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtimerprivate.html#isActive
    """
    #  bool QTimerPrivate::isActive() const
    return self.uglySide.call('ritual_ZNK13QTimerPrivate8isActiveEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @id.SET
  def _setId(self, value: Qt.TimerId) -> None:
    """
    Writes Qt's data member 'Qt::TimerId QTimerPrivate::id'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.TimerId):
      raise TypeException('id', value, Qt.TimerId)
    #  writes the data member Qt::TimerId QTimerPrivate::id
    self.uglySide.call('ritual_set_13QTimerPrivate2id', value.value)

  @q.SET
  def _setQ(self, value: QObject) -> None:
    """
    Writes Qt's data member 'QObject * QTimerPrivate::q'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QObject
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('q', value, QObject, NoneType)
    #  writes the data member QObject * QTimerPrivate::q
    self.uglySide.call(
        'ritual_set_13QTimerPrivate1q', self._addressOf(value, 'QObject'),
    )

  @overload(int)
  def setIntervalDuration(self, nsec: int) -> None:
    """
    Calls Qt's 'void
    QTimerPrivate::setIntervalDuration(std::chrono::nanoseconds nsec)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtimerprivate.html#setIntervalDuration

    Parameters
    ----------

    nsec : int
      A span of time, as the number of its steps, each step as long as Qt's
      'std::chrono::nanoseconds' says. Passed on as it is.
    """
    #  void QTimerPrivate::setIntervalDuration(std::chrono::nanoseconds nsec)
    self.uglySide.call(
        'ritual_ZN13QTimerPrivate19setIntervalDurationENSt6chrono8durationI'
        'lSt5ratioILl1ELl1000000000EEEE',
        nsec,
    )

  @overload(int)
  def setInterval(self, msec: int) -> None:
    """
    Calls Qt's 'void QTimerPrivate::setInterval(int msec)'.

    Qt's own words: https://doc.qt.io/qt-6/qtimerprivate.html#setInterval

    Parameters
    ----------

    msec : int
      Passed on as it is.
    """
    #  void QTimerPrivate::setInterval(int msec)
    self.uglySide.call('ritual_ZN13QTimerPrivate11setIntervalEi', msec)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QTimer)
  @overload(NoneType)
  def __init__(self, qq: Optional[QTimer]) -> None:
    """
    Notes what was given, for Qt's 'QTimerPrivate::QTimerPrivate(QTimer
    *qq)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtimerprivate.html#QTimerPrivate

    Parameters
    ----------

    qq : Optional[QTimer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QTimerPrivate::QTimerPrivate(QTimer *qq)
    self._noteCreation(QTimerPrivate, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN13QTimerPrivateC1EP6QTimer', self._addressOf(qq),
    ))

  @overload(int, QChronoTimer)
  @overload(int, NoneType)
  def __init__(self, nsec: int, qq: Optional[QChronoTimer]) -> None:
    """
    Notes what was given, for Qt's
    'QTimerPrivate::QTimerPrivate(std::chrono::nanoseconds nsec, QChronoTimer
    *qq)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtimerprivate.html#QTimerPrivate

    Parameters
    ----------

    nsec : int
      A span of time, as the number of its steps, each step as long as Qt's
      'std::chrono::nanoseconds' says. Passed on as it is.

    qq : Optional[QChronoTimer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QTimerPrivate::QTimerPrivate(std::chrono::nanoseconds nsec,
    #      QChronoTimer *qq)
    self._noteCreation(QTimerPrivate, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN13QTimerPrivateC1ENSt6chrono8durationIlSt5ratioILl1ELl100'
        '0000000EEEEP12QChronoTimer',
        nsec, self._addressOf(qq),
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
