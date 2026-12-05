"""
QMqttLastWillPropertiesData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMqtt/6.12.0/QtMqtt/private/qmqttconnectionproperties_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QMqttLastWillPropertiesData to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QSharedData
from . import QMqtt


class QMqttLastWillPropertiesData(QSharedData):
  """
  The cute side of Qt's QMqttLastWillPropertiesData: a plain Python object
  standing in front of one C++ QMqttLastWillPropertiesData.

  It is built on the cute 'QSharedData', as Qt's QMqttLastWillPropertiesData
  is built on Qt's QSharedData, and has everything that class has.

  C++ hands a QMqttLastWillPropertiesData around as a copy, so every C++
  QMqttLastWillPropertiesData behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QMqttLastWillPropertiesData yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QMqttLastWillPropertiesData that Python can read are attributes, 7 in all:
  'contentType', 'responseTopic', 'correlationData', 'userProperties',
  'willDelayInterval', 'messageExpiryInterval', 'formatIndicator'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QMqttLastWillPropertiesData::~QMqttLastWillPropertiesData()': the
    destructor: Python removes its C++ QMqttLastWillPropertiesData by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QMqttLastWillPropertiesData is created at the first use, not by
    'QMqttLastWillPropertiesData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QMqttLastWillPropertiesData back gives a copy the
    ritual made for Python, in a new cute QMqttLastWillPropertiesData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMqttLastWillPropertiesData'

  #  Qt's '~QMqttLastWillPropertiesData()'. Naming it makes this a value
  #  class: Python owns every C++ QMqttLastWillPropertiesData behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN27QMqttLastWillPropertiesDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMqttLastWillPropertiesData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  contentType = Field()
  responseTopic = Field()
  correlationData = Field()
  userProperties = Field()
  willDelayInterval = Field()
  messageExpiryInterval = Field()
  formatIndicator = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @contentType.GET
  def _getContentType(self) -> str:
    """
    Reads Qt's data member 'QString
    QMqttLastWillPropertiesData::contentType'.
    """
    #  reads the data member QString QMqttLastWillPropertiesData::contentType
    return self.uglySide.call(
        'ritual_get_27QMqttLastWillPropertiesData11contentType',
    )

  @responseTopic.GET
  def _getResponseTopic(self) -> str:
    """
    Reads Qt's data member 'QString
    QMqttLastWillPropertiesData::responseTopic'.
    """
    #  reads the data member QString
    #      QMqttLastWillPropertiesData::responseTopic
    return self.uglySide.call(
        'ritual_get_27QMqttLastWillPropertiesData13responseTopic',
    )

  @correlationData.GET
  def _getCorrelationData(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QMqttLastWillPropertiesData::correlationData' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QMqttLastWillPropertiesData. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray
    #      QMqttLastWillPropertiesData::correlationData
    address = self.uglySide.call(
        'ritual_get_27QMqttLastWillPropertiesData15correlationData',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @userProperties.GET
  def _getUserProperties(self) -> QMqttUserProperties:
    """
    Reads Qt's data member 'QMqttUserProperties
    QMqttLastWillPropertiesData::userProperties' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QMqttLastWillPropertiesData. It keeps this object alive while it is held.
    """
    #  reads the data member QMqttUserProperties
    #      QMqttLastWillPropertiesData::userProperties
    address = self.uglySide.call(
        'ritual_get_27QMqttLastWillPropertiesData14userProperties',
    )
    from . import QMqttUserProperties
    return QMqttUserProperties._cuteInside(address, self)

  @willDelayInterval.GET
  def _getWillDelayInterval(self) -> int:
    """
    Reads Qt's data member 'quint32
    QMqttLastWillPropertiesData::willDelayInterval'.
    """
    #  reads the data member quint32
    #      QMqttLastWillPropertiesData::willDelayInterval
    return self.uglySide.call(
        'ritual_get_27QMqttLastWillPropertiesData17willDelayInterval',
    )

  @messageExpiryInterval.GET
  def _getMessageExpiryInterval(self) -> int:
    """
    Reads Qt's data member 'quint32
    QMqttLastWillPropertiesData::messageExpiryInterval'.
    """
    #  reads the data member quint32
    #      QMqttLastWillPropertiesData::messageExpiryInterval
    return self.uglySide.call(
        'ritual_get_27QMqttLastWillPropertiesData21messageExpiryInterval',
    )

  @formatIndicator.GET
  def _getFormatIndicator(self) -> QMqtt.PayloadFormatIndicator:
    """
    Reads Qt's data member 'QMqtt::PayloadFormatIndicator
    QMqttLastWillPropertiesData::formatIndicator'.
    """
    #  reads the data member QMqtt::PayloadFormatIndicator
    #      QMqttLastWillPropertiesData::formatIndicator
    return QMqtt.PayloadFormatIndicator(self.uglySide.call(
        'ritual_get_27QMqttLastWillPropertiesData15formatIndicator',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @contentType.SET
  def _setContentType(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QMqttLastWillPropertiesData::contentType'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('contentType', value, str)
    #  writes the data member QString
    #      QMqttLastWillPropertiesData::contentType
    self.uglySide.call(
        'ritual_set_27QMqttLastWillPropertiesData11contentType', value,
    )

  @responseTopic.SET
  def _setResponseTopic(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QMqttLastWillPropertiesData::responseTopic'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('responseTopic', value, str)
    #  writes the data member QString
    #      QMqttLastWillPropertiesData::responseTopic
    self.uglySide.call(
        'ritual_set_27QMqttLastWillPropertiesData13responseTopic', value,
    )

  @correlationData.SET
  def _setCorrelationData(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QMqttLastWillPropertiesData::correlationData'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('correlationData', value, QByteArray)
    #  writes the data member QByteArray
    #      QMqttLastWillPropertiesData::correlationData
    self.uglySide.call(
        'ritual_set_27QMqttLastWillPropertiesData15correlationData',
        self._valueOf(value),
    )

  @userProperties.SET
  def _setUserProperties(self, value: QMqttUserProperties) -> None:
    """
    Writes Qt's data member 'QMqttUserProperties
    QMqttLastWillPropertiesData::userProperties'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QMqttUserProperties
    if not isinstance(value, QMqttUserProperties):
      raise TypeException('userProperties', value, QMqttUserProperties)
    #  writes the data member QMqttUserProperties
    #      QMqttLastWillPropertiesData::userProperties
    self.uglySide.call(
        'ritual_set_27QMqttLastWillPropertiesData14userProperties',
        self._valueOf(value),
    )

  @willDelayInterval.SET
  def _setWillDelayInterval(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QMqttLastWillPropertiesData::willDelayInterval'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('willDelayInterval', value, int)
    #  writes the data member quint32
    #      QMqttLastWillPropertiesData::willDelayInterval
    self.uglySide.call(
        'ritual_set_27QMqttLastWillPropertiesData17willDelayInterval', value,
    )

  @messageExpiryInterval.SET
  def _setMessageExpiryInterval(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QMqttLastWillPropertiesData::messageExpiryInterval'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('messageExpiryInterval', value, int)
    #  writes the data member quint32
    #      QMqttLastWillPropertiesData::messageExpiryInterval
    self.uglySide.call(
        'ritual_set_27QMqttLastWillPropertiesData21messageExpiryInterval',
        value,
    )

  @formatIndicator.SET
  def _setFormatIndicator(self, value: QMqtt.PayloadFormatIndicator) -> None:
    """
    Writes Qt's data member 'QMqtt::PayloadFormatIndicator
    QMqttLastWillPropertiesData::formatIndicator'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMqtt.PayloadFormatIndicator):
      raise TypeException(
          'formatIndicator', value, QMqtt.PayloadFormatIndicator)
    #  writes the data member QMqtt::PayloadFormatIndicator
    #      QMqttLastWillPropertiesData::formatIndicator
    self.uglySide.call(
        'ritual_set_27QMqttLastWillPropertiesData15formatIndicator',
        value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QMqttLastWillPropertiesData:
    """
    Gives a new QMqttLastWillPropertiesData made by Qt's copy constructor: a
    C++ QMqttLastWillPropertiesData of its own, which Python owns, holding
    what this one holds.
    """
    return QMqttLastWillPropertiesData(self)

  def __deepcopy__(self, memo: dict) -> QMqttLastWillPropertiesData:
    """As '__copy__': C++ copies a QMqttLastWillPropertiesData whole."""
    return QMqttLastWillPropertiesData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QMqttLastWillPropertiesData::QMqttLastWillPropertiesData()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmqttlastwillpropertiesdata.html
    """
    #  QMqttLastWillPropertiesData::QMqttLastWillPropertiesData()
    self._noteCreation(QMqttLastWillPropertiesData, lambda: Rituals.callFrom(
        'QtMqtt', 'ritual_ZN27QMqttLastWillPropertiesDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QMqttLastWillPropertiesData) -> None:
    """
    Notes what was given, for Qt's
    'QMqttLastWillPropertiesData::QMqttLastWillPropertiesData(const
    QMqttLastWillPropertiesData &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmqttlastwillpropertiesdata.html

    Parameters
    ----------

    other : QMqttLastWillPropertiesData
      Passed on as a value: Qt reads the C++ QMqttLastWillPropertiesData,
      which stays Python's own.
    """
    #  QMqttLastWillPropertiesData::QMqttLastWillPropertiesData(const
    #      QMqttLastWillPropertiesData &other)
    self._noteCreation(QMqttLastWillPropertiesData, lambda: Rituals.callFrom(
        'QtMqtt', 'ritual_ZN27QMqttLastWillPropertiesDataC1ERKS_',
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
