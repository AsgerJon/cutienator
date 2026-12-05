"""
QMqttMessagePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMqtt/6.12.0/QtMqtt/private/qmqttmessage_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QMqttMessagePrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QSharedData


class QMqttMessagePrivate(QSharedData):
  """
  The cute side of Qt's QMqttMessagePrivate: a plain Python object standing
  in front of one C++ QMqttMessagePrivate.

  It is built on the cute 'QSharedData', as Qt's QMqttMessagePrivate is built
  on Qt's QSharedData, and has everything that class has.

  C++ hands a QMqttMessagePrivate around as a copy, so every C++
  QMqttMessagePrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QMqttMessagePrivate that has a ritual and that
  Python can call so far, 1 name in all: '__eq__'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QMqttMessagePrivate that Python can read are attributes, 7 in all:
  'm_topic', 'm_payload', 'm_id', 'm_qos', 'm_duplicate', 'm_retain',
  'm_publishProperties'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QMqttMessagePrivate::~QMqttMessagePrivate()': the destructor:
    Python removes its C++ QMqttMessagePrivate by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QMqttMessagePrivate is created at the first use, not by
    'QMqttMessagePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QMqttMessagePrivate back gives a copy the ritual made
    for Python, in a new cute QMqttMessagePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMqttMessagePrivate'

  #  Qt's '~QMqttMessagePrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QMqttMessagePrivate behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QMqttMessagePrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMqttMessagePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_topic = Field()
  m_payload = Field()
  m_id = Field()
  m_qos = Field()
  m_duplicate = Field()
  m_retain = Field()
  m_publishProperties = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_topic.GET
  def _getM_topic(self) -> QMqttTopicName:
    """
    Reads Qt's data member 'QMqttTopicName QMqttMessagePrivate::m_topic' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QMqttMessagePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QMqttTopicName QMqttMessagePrivate::m_topic
    address = self.uglySide.call('ritual_get_19QMqttMessagePrivate7m_topic')
    from . import QMqttTopicName
    return QMqttTopicName._cuteInside(address, self)

  @m_payload.GET
  def _getM_payload(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QMqttMessagePrivate::m_payload' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QMqttMessagePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QByteArray QMqttMessagePrivate::m_payload
    address = self.uglySide.call(
        'ritual_get_19QMqttMessagePrivate9m_payload',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_id.GET
  def _getM_id(self) -> int:
    """
    Reads Qt's data member 'quint16 QMqttMessagePrivate::m_id'.
    """
    #  reads the data member quint16 QMqttMessagePrivate::m_id
    return self.uglySide.call('ritual_get_19QMqttMessagePrivate4m_id')

  @m_qos.GET
  def _getM_qos(self) -> int:
    """
    Reads Qt's data member 'quint8 QMqttMessagePrivate::m_qos'.
    """
    #  reads the data member quint8 QMqttMessagePrivate::m_qos
    return self.uglySide.call('ritual_get_19QMqttMessagePrivate5m_qos')

  @m_duplicate.GET
  def _getM_duplicate(self) -> bool:
    """
    Reads Qt's data member 'bool QMqttMessagePrivate::m_duplicate'.
    """
    #  reads the data member bool QMqttMessagePrivate::m_duplicate
    return self.uglySide.call(
        'ritual_get_19QMqttMessagePrivate11m_duplicate',
    )

  @m_retain.GET
  def _getM_retain(self) -> bool:
    """
    Reads Qt's data member 'bool QMqttMessagePrivate::m_retain'.
    """
    #  reads the data member bool QMqttMessagePrivate::m_retain
    return self.uglySide.call('ritual_get_19QMqttMessagePrivate8m_retain')

  @m_publishProperties.GET
  def _getM_publishProperties(self) -> QMqttPublishProperties:
    """
    Reads Qt's data member 'QMqttPublishProperties
    QMqttMessagePrivate::m_publishProperties' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QMqttMessagePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QMqttPublishProperties
    #      QMqttMessagePrivate::m_publishProperties
    address = self.uglySide.call(
        'ritual_get_19QMqttMessagePrivate19m_publishProperties',
    )
    from . import QMqttPublishProperties
    return QMqttPublishProperties._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_topic.SET
  def _setM_topic(self, value: QMqttTopicName) -> None:
    """
    Writes Qt's data member 'QMqttTopicName QMqttMessagePrivate::m_topic'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QMqttTopicName
    if not isinstance(value, QMqttTopicName):
      raise TypeException('m_topic', value, QMqttTopicName)
    #  writes the data member QMqttTopicName QMqttMessagePrivate::m_topic
    self.uglySide.call(
        'ritual_set_19QMqttMessagePrivate7m_topic', self._valueOf(value),
    )

  @m_payload.SET
  def _setM_payload(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QMqttMessagePrivate::m_payload'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_payload', value, QByteArray)
    #  writes the data member QByteArray QMqttMessagePrivate::m_payload
    self.uglySide.call(
        'ritual_set_19QMqttMessagePrivate9m_payload', self._valueOf(value),
    )

  @m_id.SET
  def _setM_id(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QMqttMessagePrivate::m_id'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_id', value, int)
    #  writes the data member quint16 QMqttMessagePrivate::m_id
    self.uglySide.call('ritual_set_19QMqttMessagePrivate4m_id', value)

  @m_qos.SET
  def _setM_qos(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QMqttMessagePrivate::m_qos'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_qos', value, int)
    #  writes the data member quint8 QMqttMessagePrivate::m_qos
    self.uglySide.call('ritual_set_19QMqttMessagePrivate5m_qos', value)

  @m_duplicate.SET
  def _setM_duplicate(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMqttMessagePrivate::m_duplicate'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_duplicate', value, bool)
    #  writes the data member bool QMqttMessagePrivate::m_duplicate
    self.uglySide.call(
        'ritual_set_19QMqttMessagePrivate11m_duplicate', value,
    )

  @m_retain.SET
  def _setM_retain(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMqttMessagePrivate::m_retain'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_retain', value, bool)
    #  writes the data member bool QMqttMessagePrivate::m_retain
    self.uglySide.call('ritual_set_19QMqttMessagePrivate8m_retain', value)

  @m_publishProperties.SET
  def _setM_publishProperties(self, value: QMqttPublishProperties) -> None:
    """
    Writes Qt's data member 'QMqttPublishProperties
    QMqttMessagePrivate::m_publishProperties'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QMqttPublishProperties
    if not isinstance(value, QMqttPublishProperties):
      raise TypeException(
          'm_publishProperties', value, QMqttPublishProperties)
    #  writes the data member QMqttPublishProperties
    #      QMqttMessagePrivate::m_publishProperties
    self.uglySide.call(
        'ritual_set_19QMqttMessagePrivate19m_publishProperties',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QMqttMessagePrivate:
    """
    Gives a new QMqttMessagePrivate made by Qt's copy constructor: a C++
    QMqttMessagePrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QMqttMessagePrivate(self)

  def __deepcopy__(self, memo: dict) -> QMqttMessagePrivate:
    """As '__copy__': C++ copies a QMqttMessagePrivate whole."""
    return QMqttMessagePrivate(self)

  @overload(THIS)
  def __eq__(self, other: QMqttMessagePrivate) -> bool:
    """
    Calls Qt's 'bool QMqttMessagePrivate::operator==(const
    QMqttMessagePrivate &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmqttmessageprivate.html#operator==

    Parameters
    ----------

    other : QMqttMessagePrivate
      Passed on as a value: Qt reads the C++ QMqttMessagePrivate, which stays
      Python's own.
    """
    #  bool QMqttMessagePrivate::operator==(const QMqttMessagePrivate &other)
    #      const
    return self.uglySide.call(
        'ritual_ZNK19QMqttMessagePrivateeqERKS_', self._valueOf(other),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QMqttMessagePrivate::QMqttMessagePrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmqttmessageprivate.html#QMqttMessagePrivate
    """
    #  QMqttMessagePrivate::QMqttMessagePrivate()
    self._noteCreation(QMqttMessagePrivate, lambda: Rituals.callFrom(
        'QtMqtt', 'ritual_ZN19QMqttMessagePrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QMqttMessagePrivate) -> None:
    """
    Notes what was given, for Qt's
    'QMqttMessagePrivate::QMqttMessagePrivate(const QMqttMessagePrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmqttmessageprivate.html#QMqttMessagePrivate

    Parameters
    ----------

    other : QMqttMessagePrivate
      Passed on as a value: Qt reads the C++ QMqttMessagePrivate, which stays
      Python's own.
    """
    #  QMqttMessagePrivate::QMqttMessagePrivate(const QMqttMessagePrivate
    #      &other)
    self._noteCreation(QMqttMessagePrivate, lambda: Rituals.callFrom(
        'QtMqtt', 'ritual_ZN19QMqttMessagePrivateC1ERKS_',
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
