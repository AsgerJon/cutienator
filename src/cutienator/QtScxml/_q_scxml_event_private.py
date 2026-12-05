"""
QScxmlEventPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtScxml/6.12.0/QtScxml/private/qscxmlevent_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QScxmlEventPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QScxmlEvent

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QScxmlEventPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QScxmlEventPrivate: a plain Python object standing in
  front of one C++ QScxmlEventPrivate.

  C++ hands a QScxmlEventPrivate around as a copy, so every C++
  QScxmlEventPrivate behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QScxmlEventPrivate that has a ritual and that Python
  can call so far, 1 name in all: 'debugString'. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QScxmlEventPrivate that
  Python can read are attributes, 8 in all: 'name', 'eventType', 'data',
  'sendid', 'origin', 'originType', 'invokeId', 'delayInMiliSecs'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QScxmlEventPrivate::~QScxmlEventPrivate()': the destructor: Python
    removes its C++ QScxmlEventPrivate by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QScxmlEventPrivate is created at the first use, not by
    'QScxmlEventPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QScxmlEventPrivate back gives a copy the ritual made
    for Python, in a new cute QScxmlEventPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QScxmlEvent)
  @overload(NoneType)
  def debugString(event: Optional[QScxmlEvent]) -> QByteArray:
    """
    Calls Qt's 'QByteArray QScxmlEventPrivate::debugString(QScxmlEvent
    *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmleventprivate.html#debugString

    Parameters
    ----------

    event : Optional[QScxmlEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QScxmlEventPrivate::debugString(QScxmlEvent *event)
    address = Rituals.callFrom(
        'QtScxml',
        'ritual_ZN18QScxmlEventPrivate11debugStringEP11QScxmlEvent',
        CuteMixin._addressOf(event),
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QScxmlEventPrivate'

  #  Qt's '~QScxmlEventPrivate()'. Naming it makes this a value class: Python
  #  owns every C++ QScxmlEventPrivate behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QScxmlEventPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QScxmlEventPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  name = Field()
  eventType = Field()
  data = Field()
  sendid = Field()
  origin = Field()
  originType = Field()
  invokeId = Field()
  delayInMiliSecs = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString QScxmlEventPrivate::name'.
    """
    #  reads the data member QString QScxmlEventPrivate::name
    return self.uglySide.call('ritual_get_18QScxmlEventPrivate4name')

  @eventType.GET
  def _getEventType(self) -> QScxmlEvent.EventType:
    """
    Reads Qt's data member 'QScxmlEvent::EventType
    QScxmlEventPrivate::eventType'.
    """
    #  reads the data member QScxmlEvent::EventType
    #      QScxmlEventPrivate::eventType
    return QScxmlEvent.EventType(self.uglySide.call(
        'ritual_get_18QScxmlEventPrivate9eventType',
    ))

  @data.GET
  def _getData(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant QScxmlEventPrivate::data' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QScxmlEventPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVariant QScxmlEventPrivate::data
    address = self.uglySide.call('ritual_get_18QScxmlEventPrivate4data')
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  @sendid.GET
  def _getSendid(self) -> str:
    """
    Reads Qt's data member 'QString QScxmlEventPrivate::sendid'.
    """
    #  reads the data member QString QScxmlEventPrivate::sendid
    return self.uglySide.call('ritual_get_18QScxmlEventPrivate6sendid')

  @origin.GET
  def _getOrigin(self) -> str:
    """
    Reads Qt's data member 'QString QScxmlEventPrivate::origin'.
    """
    #  reads the data member QString QScxmlEventPrivate::origin
    return self.uglySide.call('ritual_get_18QScxmlEventPrivate6origin')

  @originType.GET
  def _getOriginType(self) -> str:
    """
    Reads Qt's data member 'QString QScxmlEventPrivate::originType'.
    """
    #  reads the data member QString QScxmlEventPrivate::originType
    return self.uglySide.call('ritual_get_18QScxmlEventPrivate10originType')

  @invokeId.GET
  def _getInvokeId(self) -> str:
    """
    Reads Qt's data member 'QString QScxmlEventPrivate::invokeId'.
    """
    #  reads the data member QString QScxmlEventPrivate::invokeId
    return self.uglySide.call('ritual_get_18QScxmlEventPrivate8invokeId')

  @delayInMiliSecs.GET
  def _getDelayInMiliSecs(self) -> int:
    """
    Reads Qt's data member 'int QScxmlEventPrivate::delayInMiliSecs'.
    """
    #  reads the data member int QScxmlEventPrivate::delayInMiliSecs
    return self.uglySide.call(
        'ritual_get_18QScxmlEventPrivate15delayInMiliSecs',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QScxmlEventPrivate::name'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString QScxmlEventPrivate::name
    self.uglySide.call('ritual_set_18QScxmlEventPrivate4name', value)

  @eventType.SET
  def _setEventType(self, value: QScxmlEvent.EventType) -> None:
    """
    Writes Qt's data member 'QScxmlEvent::EventType
    QScxmlEventPrivate::eventType'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QScxmlEvent.EventType):
      raise TypeException('eventType', value, QScxmlEvent.EventType)
    #  writes the data member QScxmlEvent::EventType
    #      QScxmlEventPrivate::eventType
    self.uglySide.call(
        'ritual_set_18QScxmlEventPrivate9eventType', value.value,
    )

  @data.SET
  def _setData(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant QScxmlEventPrivate::data'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('data', value, QVariant)
    #  writes the data member QVariant QScxmlEventPrivate::data
    self.uglySide.call(
        'ritual_set_18QScxmlEventPrivate4data', self._valueOf(value),
    )

  @sendid.SET
  def _setSendid(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QScxmlEventPrivate::sendid'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('sendid', value, str)
    #  writes the data member QString QScxmlEventPrivate::sendid
    self.uglySide.call('ritual_set_18QScxmlEventPrivate6sendid', value)

  @origin.SET
  def _setOrigin(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QScxmlEventPrivate::origin'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('origin', value, str)
    #  writes the data member QString QScxmlEventPrivate::origin
    self.uglySide.call('ritual_set_18QScxmlEventPrivate6origin', value)

  @originType.SET
  def _setOriginType(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QScxmlEventPrivate::originType'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('originType', value, str)
    #  writes the data member QString QScxmlEventPrivate::originType
    self.uglySide.call('ritual_set_18QScxmlEventPrivate10originType', value)

  @invokeId.SET
  def _setInvokeId(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QScxmlEventPrivate::invokeId'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('invokeId', value, str)
    #  writes the data member QString QScxmlEventPrivate::invokeId
    self.uglySide.call('ritual_set_18QScxmlEventPrivate8invokeId', value)

  @delayInMiliSecs.SET
  def _setDelayInMiliSecs(self, value: int) -> None:
    """
    Writes Qt's data member 'int QScxmlEventPrivate::delayInMiliSecs'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('delayInMiliSecs', value, int)
    #  writes the data member int QScxmlEventPrivate::delayInMiliSecs
    self.uglySide.call(
        'ritual_set_18QScxmlEventPrivate15delayInMiliSecs', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QScxmlEventPrivate:
    """
    Gives a new QScxmlEventPrivate made by Qt's copy constructor: a C++
    QScxmlEventPrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QScxmlEventPrivate(self)

  def __deepcopy__(self, memo: dict) -> QScxmlEventPrivate:
    """As '__copy__': C++ copies a QScxmlEventPrivate whole."""
    return QScxmlEventPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QScxmlEventPrivate::QScxmlEventPrivate()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmleventprivate.html#QScxmlEventPrivate
    """
    #  QScxmlEventPrivate::QScxmlEventPrivate()
    self._noteCreation(QScxmlEventPrivate, lambda: Rituals.callFrom(
        'QtScxml', 'ritual_ZN18QScxmlEventPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QScxmlEventPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QScxmlEventPrivate::QScxmlEventPrivate(const QScxmlEventPrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmleventprivate.html#QScxmlEventPrivate

    Parameters
    ----------

    other : QScxmlEventPrivate
      Passed on as a value: Qt reads the C++ QScxmlEventPrivate, which stays
      Python's own.
    """
    #  QScxmlEventPrivate::QScxmlEventPrivate(const QScxmlEventPrivate
    #      &other)
    self._noteCreation(QScxmlEventPrivate, lambda: Rituals.callFrom(
        'QtScxml', 'ritual_ZN18QScxmlEventPrivateC1ERKS_',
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
