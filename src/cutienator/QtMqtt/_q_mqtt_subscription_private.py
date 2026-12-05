"""
QMqttSubscriptionPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMqtt/6.12.0/QtMqtt/private/qmqttsubscription_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QMqttSubscriptionPrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QObjectPrivate
from . import QMqtt, QMqttSubscription

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QMqttSubscriptionPrivate(QObjectPrivate):
  """
  The cute side of Qt's QMqttSubscriptionPrivate: a plain Python object
  standing in front of one C++ QMqttSubscriptionPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QMqttSubscriptionPrivate
  is built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QMqttSubscriptionPrivate that has a ritual and that
  Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QMqttSubscriptionPrivate that Python can read are attributes, 9 in all:
  'm_client', 'm_topic', 'm_reasonString', 'm_userProperties',
  'm_sharedSubscriptionName', 'm_state', 'm_reasonCode', 'm_qos', 'm_shared';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QMqttSubscription *QMqttSubscriptionPrivate::q_func() const':
    takes in Python what 'QMqttSubscription
    *QMqttSubscriptionPrivate::q_func()' takes.
  - Qt's 'QMqttSubscriptionPrivate::~QMqttSubscriptionPrivate()': the
    destructor: Python never removes a C++ QMqttSubscriptionPrivate.

  What to expect
  --------------

  - The C++ QMqttSubscriptionPrivate is created at the first use, not by
    'QMqttSubscriptionPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QMqttSubscriptionPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMqttSubscriptionPrivate'

  #  A C++ QMqttSubscriptionPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QMqttSubscriptionPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMqttSubscriptionPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_client = Field()
  m_topic = Field()
  m_reasonString = Field()
  m_userProperties = Field()
  m_sharedSubscriptionName = Field()
  m_state = Field()
  m_reasonCode = Field()
  m_qos = Field()
  m_shared = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_client.GET
  def _getM_client(self) -> Optional[QMqttClient]:
    """
    Reads Qt's data member 'QMqttClient *
    QMqttSubscriptionPrivate::m_client'.
    """
    #  reads the data member QMqttClient * QMqttSubscriptionPrivate::m_client
    address = self.uglySide.call(
        'ritual_get_24QMqttSubscriptionPrivate8m_client',
    )
    from . import QMqttClient
    return QMqttClient._cuteAt(address)

  @m_topic.GET
  def _getM_topic(self) -> QMqttTopicFilter:
    """
    Reads Qt's data member 'QMqttTopicFilter
    QMqttSubscriptionPrivate::m_topic' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QMqttSubscriptionPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QMqttTopicFilter
    #      QMqttSubscriptionPrivate::m_topic
    address = self.uglySide.call(
        'ritual_get_24QMqttSubscriptionPrivate7m_topic',
    )
    from . import QMqttTopicFilter
    return QMqttTopicFilter._cuteInside(address, self)

  @m_reasonString.GET
  def _getM_reasonString(self) -> str:
    """
    Reads Qt's data member 'QString
    QMqttSubscriptionPrivate::m_reasonString'.
    """
    #  reads the data member QString QMqttSubscriptionPrivate::m_reasonString
    return self.uglySide.call(
        'ritual_get_24QMqttSubscriptionPrivate14m_reasonString',
    )

  @m_userProperties.GET
  def _getM_userProperties(self) -> QMqttUserProperties:
    """
    Reads Qt's data member 'QMqttUserProperties
    QMqttSubscriptionPrivate::m_userProperties' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QMqttSubscriptionPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QMqttUserProperties
    #      QMqttSubscriptionPrivate::m_userProperties
    address = self.uglySide.call(
        'ritual_get_24QMqttSubscriptionPrivate16m_userProperties',
    )
    from . import QMqttUserProperties
    return QMqttUserProperties._cuteInside(address, self)

  @m_sharedSubscriptionName.GET
  def _getM_sharedSubscriptionName(self) -> str:
    """
    Reads Qt's data member 'QString
    QMqttSubscriptionPrivate::m_sharedSubscriptionName'.
    """
    #  reads the data member QString
    #      QMqttSubscriptionPrivate::m_sharedSubscriptionName
    return self.uglySide.call(
        'ritual_get_24QMqttSubscriptionPrivate24m_sharedSubscriptionName',
    )

  @m_state.GET
  def _getM_state(self) -> QMqttSubscription.SubscriptionState:
    """
    Reads Qt's data member 'QMqttSubscription::SubscriptionState
    QMqttSubscriptionPrivate::m_state'.
    """
    #  reads the data member QMqttSubscription::SubscriptionState
    #      QMqttSubscriptionPrivate::m_state
    return QMqttSubscription.SubscriptionState(self.uglySide.call(
        'ritual_get_24QMqttSubscriptionPrivate7m_state',
    ))

  @m_reasonCode.GET
  def _getM_reasonCode(self) -> QMqtt.ReasonCode:
    """
    Reads Qt's data member 'QMqtt::ReasonCode
    QMqttSubscriptionPrivate::m_reasonCode'.
    """
    #  reads the data member QMqtt::ReasonCode
    #      QMqttSubscriptionPrivate::m_reasonCode
    return QMqtt.ReasonCode(self.uglySide.call(
        'ritual_get_24QMqttSubscriptionPrivate12m_reasonCode',
    ))

  @m_qos.GET
  def _getM_qos(self) -> int:
    """
    Reads Qt's data member 'quint8 QMqttSubscriptionPrivate::m_qos'.
    """
    #  reads the data member quint8 QMqttSubscriptionPrivate::m_qos
    return self.uglySide.call('ritual_get_24QMqttSubscriptionPrivate5m_qos')

  @m_shared.GET
  def _getM_shared(self) -> bool:
    """
    Reads Qt's data member 'bool QMqttSubscriptionPrivate::m_shared'.
    """
    #  reads the data member bool QMqttSubscriptionPrivate::m_shared
    return self.uglySide.call(
        'ritual_get_24QMqttSubscriptionPrivate8m_shared',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_client.SET
  def _setM_client(self, value: QMqttClient) -> None:
    """
    Writes Qt's data member 'QMqttClient *
    QMqttSubscriptionPrivate::m_client'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QMqttClient
    if not isinstance(value, (QMqttClient, NoneType)):
      raise TypeException('m_client', value, QMqttClient, NoneType)
    #  writes the data member QMqttClient *
    #      QMqttSubscriptionPrivate::m_client
    self.uglySide.call(
        'ritual_set_24QMqttSubscriptionPrivate8m_client',
        self._addressOf(value),
    )

  @m_topic.SET
  def _setM_topic(self, value: QMqttTopicFilter) -> None:
    """
    Writes Qt's data member 'QMqttTopicFilter
    QMqttSubscriptionPrivate::m_topic'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QMqttTopicFilter
    if not isinstance(value, QMqttTopicFilter):
      raise TypeException('m_topic', value, QMqttTopicFilter)
    #  writes the data member QMqttTopicFilter
    #      QMqttSubscriptionPrivate::m_topic
    self.uglySide.call(
        'ritual_set_24QMqttSubscriptionPrivate7m_topic',
        self._valueOf(value),
    )

  @m_reasonString.SET
  def _setM_reasonString(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QMqttSubscriptionPrivate::m_reasonString'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_reasonString', value, str)
    #  writes the data member QString
    #      QMqttSubscriptionPrivate::m_reasonString
    self.uglySide.call(
        'ritual_set_24QMqttSubscriptionPrivate14m_reasonString', value,
    )

  @m_userProperties.SET
  def _setM_userProperties(self, value: QMqttUserProperties) -> None:
    """
    Writes Qt's data member 'QMqttUserProperties
    QMqttSubscriptionPrivate::m_userProperties'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QMqttUserProperties
    if not isinstance(value, QMqttUserProperties):
      raise TypeException('m_userProperties', value, QMqttUserProperties)
    #  writes the data member QMqttUserProperties
    #      QMqttSubscriptionPrivate::m_userProperties
    self.uglySide.call(
        'ritual_set_24QMqttSubscriptionPrivate16m_userProperties',
        self._valueOf(value),
    )

  @m_sharedSubscriptionName.SET
  def _setM_sharedSubscriptionName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QMqttSubscriptionPrivate::m_sharedSubscriptionName'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_sharedSubscriptionName', value, str)
    #  writes the data member QString
    #      QMqttSubscriptionPrivate::m_sharedSubscriptionName
    self.uglySide.call(
        'ritual_set_24QMqttSubscriptionPrivate24m_sharedSubscriptionName',
        value,
    )

  @m_state.SET
  def _setM_state(self, value: QMqttSubscription.SubscriptionState) -> None:
    """
    Writes Qt's data member 'QMqttSubscription::SubscriptionState
    QMqttSubscriptionPrivate::m_state'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QMqttSubscription.SubscriptionState):
      raise TypeException(
          'm_state', value, QMqttSubscription.SubscriptionState)
    #  writes the data member QMqttSubscription::SubscriptionState
    #      QMqttSubscriptionPrivate::m_state
    self.uglySide.call(
        'ritual_set_24QMqttSubscriptionPrivate7m_state', value.value,
    )

  @m_reasonCode.SET
  def _setM_reasonCode(self, value: QMqtt.ReasonCode) -> None:
    """
    Writes Qt's data member 'QMqtt::ReasonCode
    QMqttSubscriptionPrivate::m_reasonCode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMqtt.ReasonCode):
      raise TypeException('m_reasonCode', value, QMqtt.ReasonCode)
    #  writes the data member QMqtt::ReasonCode
    #      QMqttSubscriptionPrivate::m_reasonCode
    self.uglySide.call(
        'ritual_set_24QMqttSubscriptionPrivate12m_reasonCode', value.value,
    )

  @m_qos.SET
  def _setM_qos(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QMqttSubscriptionPrivate::m_qos'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_qos', value, int)
    #  writes the data member quint8 QMqttSubscriptionPrivate::m_qos
    self.uglySide.call('ritual_set_24QMqttSubscriptionPrivate5m_qos', value)

  @m_shared.SET
  def _setM_shared(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMqttSubscriptionPrivate::m_shared'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_shared', value, bool)
    #  writes the data member bool QMqttSubscriptionPrivate::m_shared
    self.uglySide.call(
        'ritual_set_24QMqttSubscriptionPrivate8m_shared', value,
    )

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
    'QMqttSubscriptionPrivate::QMqttSubscriptionPrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmqttsubscriptionprivate.html
    """
    #  QMqttSubscriptionPrivate::QMqttSubscriptionPrivate()
    self._noteCreation(QMqttSubscriptionPrivate, lambda: Rituals.callFrom(
        'QtMqtt', 'ritual_ZN24QMqttSubscriptionPrivateC1Ev',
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

  def q_func(self) -> Optional[QMqttSubscription]:
    """
    Calls Qt's 'QMqttSubscription *QMqttSubscriptionPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmqttsubscriptionprivate.html#q_func

    Returns
    -------

    Optional[QMqttSubscription]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QMqttSubscription *QMqttSubscriptionPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN24QMqttSubscriptionPrivate6q_funcEv',
    )
    return QMqttSubscription._cuteAt(address)
