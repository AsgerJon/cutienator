"""
QTimerInfo binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qtimerinfo_unix_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QTimerInfo to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import Qt, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTimerInfo(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTimerInfo: a plain Python object standing in front
  of one C++ QTimerInfo.

  C++ hands a QTimerInfo around as a copy, so every C++ QTimerInfo behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QTimerInfo yet. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's QTimerInfo that Python can read
  are attributes, 5 in all: 'interval', 'id', 'timerType', 'obj',
  'activateRef'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTimerInfo::~QTimerInfo()': the destructor: Python removes its C++
    QTimerInfo by it, and has no other use for it.
  - Qt's 'writes the data member Duration QTimerInfo::interval': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member QTimerInfo ** QTimerInfo::activateRef': a
    data member of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QTimerInfo is created at the first use, not by 'QTimerInfo(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTimerInfo back gives a copy the ritual made for
    Python, in a new cute QTimerInfo.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTimerInfo'

  #  Qt's '~QTimerInfo()'. Naming it makes this a value class: Python owns
  #  every C++ QTimerInfo behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10QTimerInfoD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTimerInfo, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  interval = Field()
  id = Field()
  timerType = Field()
  obj = Field()
  activateRef = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @interval.GET
  def _getInterval(self) -> int:
    """
    Reads Qt's data member 'QTimerInfo::Duration QTimerInfo::interval'.
    """
    #  reads the data member Duration QTimerInfo::interval
    return self.uglySide.call('ritual_get_10QTimerInfo8interval')

  @id.GET
  def _getId(self) -> Qt.TimerId:
    """
    Reads Qt's data member 'Qt::TimerId QTimerInfo::id'.
    """
    #  reads the data member Qt::TimerId QTimerInfo::id
    return Qt.TimerId(self.uglySide.call('ritual_get_10QTimerInfo2id'))

  @timerType.GET
  def _getTimerType(self) -> Qt.TimerType:
    """
    Reads Qt's data member 'Qt::TimerType QTimerInfo::timerType'.
    """
    #  reads the data member Qt::TimerType QTimerInfo::timerType
    return Qt.TimerType(self.uglySide.call(
        'ritual_get_10QTimerInfo9timerType',
    ))

  @obj.GET
  def _getObj(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject * QTimerInfo::obj'.
    """
    #  reads the data member QObject * QTimerInfo::obj
    address = self.uglySide.call('ritual_get_10QTimerInfo3obj')
    from . import QObject
    return QObject._cuteAt(address)

  @activateRef.GET
  def _getActivateRef(self) -> Optional[int]:
    """
    Reads Qt's data member 'QTimerInfo ** QTimerInfo::activateRef'.
    """
    #  reads the data member QTimerInfo ** QTimerInfo::activateRef
    return self.uglySide.call('ritual_get_10QTimerInfo11activateRef')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @id.SET
  def _setId(self, value: Qt.TimerId) -> None:
    """
    Writes Qt's data member 'Qt::TimerId QTimerInfo::id'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.TimerId):
      raise TypeException('id', value, Qt.TimerId)
    #  writes the data member Qt::TimerId QTimerInfo::id
    self.uglySide.call('ritual_set_10QTimerInfo2id', value.value)

  @timerType.SET
  def _setTimerType(self, value: Qt.TimerType) -> None:
    """
    Writes Qt's data member 'Qt::TimerType QTimerInfo::timerType'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.TimerType):
      raise TypeException('timerType', value, Qt.TimerType)
    #  writes the data member Qt::TimerType QTimerInfo::timerType
    self.uglySide.call('ritual_set_10QTimerInfo9timerType', value.value)

  @obj.SET
  def _setObj(self, value: QObject) -> None:
    """
    Writes Qt's data member 'QObject * QTimerInfo::obj'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QObject
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('obj', value, QObject, NoneType)
    #  writes the data member QObject * QTimerInfo::obj
    self.uglySide.call(
        'ritual_set_10QTimerInfo3obj', self._addressOf(value, 'QObject'),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTimerInfo:
    """
    Gives a new QTimerInfo made by Qt's copy constructor: a C++ QTimerInfo of
    its own, which Python owns, holding what this one holds.
    """
    return QTimerInfo(self)

  def __deepcopy__(self, memo: dict) -> QTimerInfo:
    """As '__copy__': C++ copies a QTimerInfo whole."""
    return QTimerInfo(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(Qt.TimerId, int, Qt.TimerType, QObject)
  @overload(Qt.TimerId, int, Qt.TimerType, NoneType)
  def __init__(
      self,
      timerId: Qt.TimerId,
      interval: int,
      type: Qt.TimerType,
      obj: Optional[QObject],
  ) -> None:
    """
    Notes what was given, for Qt's 'QTimerInfo::QTimerInfo(Qt::TimerId
    timerId, Duration interval, Qt::TimerType type, QObject *obj)', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtimerinfo.html#QTimerInfo

    Parameters
    ----------

    timerId : Qt.TimerId
      Passed on as its number.

    interval : int
      A span of time, as the number of its steps, each step as long as Qt's
      'QTimerInfo::Duration' says. Passed on as it is.

    type : Qt.TimerType
      Passed on as its number.

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QTimerInfo::QTimerInfo(Qt::TimerId timerId, Duration interval,
    #      Qt::TimerType type, QObject *obj)
    self._noteCreation(QTimerInfo, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN10QTimerInfoC1EN2Qt7TimerIdENSt6chrono8durationIlSt5ratio'
        'ILl1ELl1000000000EEEENS0_9TimerTypeEP7QObject',
        timerId.value, interval, type.value, self._addressOf(obj, 'QObject'),
    ))

  @overload(THIS)
  def __init__(self, other: QTimerInfo) -> None:
    """
    Notes what was given, for Qt's 'QTimerInfo::QTimerInfo(const QTimerInfo
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtimerinfo.html#QTimerInfo

    Parameters
    ----------

    other : QTimerInfo
      Passed on as a value: Qt reads the C++ QTimerInfo, which stays Python's
      own.
    """
    #  QTimerInfo::QTimerInfo(const QTimerInfo &other)
    self._noteCreation(QTimerInfo, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN10QTimerInfoC1ERKS_', self._valueOf(other),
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


#  Qt's 'QList<QTimerInfo *>': the list of QTimerInfo, which
#  'QList[QTimerInfo]' gives. It is made here, so that there is one as soon
#  as there can be a QTimerInfo.
QList.createSpecialization(
    QTimerInfo, 'address',
    make='ritual_list_make_QTimerInfo_ptr',
    add='ritual_list_add_QTimerInfo_ptr',
    size='ritual_list_size_QTimerInfo_ptr',
    at='ritual_list_at_QTimerInfo_ptr',
    drop='ritual_list_drop_QTimerInfo_ptr',
)
