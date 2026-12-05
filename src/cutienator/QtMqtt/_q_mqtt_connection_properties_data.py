"""
QMqttConnectionPropertiesData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMqtt/6.12.0/QtMqtt/private/qmqttconnectionproperties_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QMqttConnectionPropertiesData to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QSharedData


class QMqttConnectionPropertiesData(QSharedData):
  """
  The cute side of Qt's QMqttConnectionPropertiesData: a plain Python object
  standing in front of one C++ QMqttConnectionPropertiesData.

  It is built on the cute 'QSharedData', as Qt's
  QMqttConnectionPropertiesData is built on Qt's QSharedData, and has
  everything that class has.

  C++ hands a QMqttConnectionPropertiesData around as a copy, so every C++
  QMqttConnectionPropertiesData behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QMqttConnectionPropertiesData yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QMqttConnectionPropertiesData that Python can read are attributes, 9 in
  all: 'userProperties', 'authenticationMethod', 'authenticationData',
  'sessionExpiryInterval', 'maximumPacketSize', 'maximumReceive',
  'maximumTopicAlias', 'requestResponseInformation',
  'requestProblemInformation'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QMqttConnectionPropertiesData::~QMqttConnectionPropertiesData()':
    the destructor: Python removes its C++ QMqttConnectionPropertiesData by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ QMqttConnectionPropertiesData is created at the first use, not by
    'QMqttConnectionPropertiesData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QMqttConnectionPropertiesData back gives a copy the
    ritual made for Python, in a new cute QMqttConnectionPropertiesData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMqttConnectionPropertiesData'

  #  Qt's '~QMqttConnectionPropertiesData()'. Naming it makes this a value
  #  class: Python owns every C++ QMqttConnectionPropertiesData behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN29QMqttConnectionPropertiesDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMqttConnectionPropertiesData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  userProperties = Field()
  authenticationMethod = Field()
  authenticationData = Field()
  sessionExpiryInterval = Field()
  maximumPacketSize = Field()
  maximumReceive = Field()
  maximumTopicAlias = Field()
  requestResponseInformation = Field()
  requestProblemInformation = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @userProperties.GET
  def _getUserProperties(self) -> QMqttUserProperties:
    """
    Reads Qt's data member 'QMqttUserProperties
    QMqttConnectionPropertiesData::userProperties' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QMqttConnectionPropertiesData. It keeps this object alive while it is
    held.
    """
    #  reads the data member QMqttUserProperties
    #      QMqttConnectionPropertiesData::userProperties
    address = self.uglySide.call(
        'ritual_get_29QMqttConnectionPropertiesData14userProperties',
    )
    from . import QMqttUserProperties
    return QMqttUserProperties._cuteInside(address, self)

  @authenticationMethod.GET
  def _getAuthenticationMethod(self) -> str:
    """
    Reads Qt's data member 'QString
    QMqttConnectionPropertiesData::authenticationMethod'.
    """
    #  reads the data member QString
    #      QMqttConnectionPropertiesData::authenticationMethod
    return self.uglySide.call(
        'ritual_get_29QMqttConnectionPropertiesData20authenticationMethod',
    )

  @authenticationData.GET
  def _getAuthenticationData(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QMqttConnectionPropertiesData::authenticationData' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QMqttConnectionPropertiesData. It keeps this object alive while it
    is held.
    """
    #  reads the data member QByteArray
    #      QMqttConnectionPropertiesData::authenticationData
    address = self.uglySide.call(
        'ritual_get_29QMqttConnectionPropertiesData18authenticationData',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @sessionExpiryInterval.GET
  def _getSessionExpiryInterval(self) -> int:
    """
    Reads Qt's data member 'quint32
    QMqttConnectionPropertiesData::sessionExpiryInterval'.
    """
    #  reads the data member quint32
    #      QMqttConnectionPropertiesData::sessionExpiryInterval
    return self.uglySide.call(
        'ritual_get_29QMqttConnectionPropertiesData21sessionExpiryInterval',
    )

  @maximumPacketSize.GET
  def _getMaximumPacketSize(self) -> int:
    """
    Reads Qt's data member 'quint32
    QMqttConnectionPropertiesData::maximumPacketSize'.
    """
    #  reads the data member quint32
    #      QMqttConnectionPropertiesData::maximumPacketSize
    return self.uglySide.call(
        'ritual_get_29QMqttConnectionPropertiesData17maximumPacketSize',
    )

  @maximumReceive.GET
  def _getMaximumReceive(self) -> int:
    """
    Reads Qt's data member 'quint16
    QMqttConnectionPropertiesData::maximumReceive'.
    """
    #  reads the data member quint16
    #      QMqttConnectionPropertiesData::maximumReceive
    return self.uglySide.call(
        'ritual_get_29QMqttConnectionPropertiesData14maximumReceive',
    )

  @maximumTopicAlias.GET
  def _getMaximumTopicAlias(self) -> int:
    """
    Reads Qt's data member 'quint16
    QMqttConnectionPropertiesData::maximumTopicAlias'.
    """
    #  reads the data member quint16
    #      QMqttConnectionPropertiesData::maximumTopicAlias
    return self.uglySide.call(
        'ritual_get_29QMqttConnectionPropertiesData17maximumTopicAlias',
    )

  @requestResponseInformation.GET
  def _getRequestResponseInformation(self) -> bool:
    """
    Reads Qt's data member 'bool
    QMqttConnectionPropertiesData::requestResponseInformation'.
    """
    #  reads the data member bool
    #      QMqttConnectionPropertiesData::requestResponseInformation
    return self.uglySide.call(
        'ritual_get_29QMqttConnectionPropertiesData26requestResponseInforma'
        'tion',
    )

  @requestProblemInformation.GET
  def _getRequestProblemInformation(self) -> bool:
    """
    Reads Qt's data member 'bool
    QMqttConnectionPropertiesData::requestProblemInformation'.
    """
    #  reads the data member bool
    #      QMqttConnectionPropertiesData::requestProblemInformation
    return self.uglySide.call(
        'ritual_get_29QMqttConnectionPropertiesData25requestProblemInformat'
        'ion',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @userProperties.SET
  def _setUserProperties(self, value: QMqttUserProperties) -> None:
    """
    Writes Qt's data member 'QMqttUserProperties
    QMqttConnectionPropertiesData::userProperties'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QMqttUserProperties
    if not isinstance(value, QMqttUserProperties):
      raise TypeException('userProperties', value, QMqttUserProperties)
    #  writes the data member QMqttUserProperties
    #      QMqttConnectionPropertiesData::userProperties
    self.uglySide.call(
        'ritual_set_29QMqttConnectionPropertiesData14userProperties',
        self._valueOf(value),
    )

  @authenticationMethod.SET
  def _setAuthenticationMethod(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QMqttConnectionPropertiesData::authenticationMethod'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('authenticationMethod', value, str)
    #  writes the data member QString
    #      QMqttConnectionPropertiesData::authenticationMethod
    self.uglySide.call(
        'ritual_set_29QMqttConnectionPropertiesData20authenticationMethod',
        value,
    )

  @authenticationData.SET
  def _setAuthenticationData(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QMqttConnectionPropertiesData::authenticationData'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('authenticationData', value, QByteArray)
    #  writes the data member QByteArray
    #      QMqttConnectionPropertiesData::authenticationData
    self.uglySide.call(
        'ritual_set_29QMqttConnectionPropertiesData18authenticationData',
        self._valueOf(value),
    )

  @sessionExpiryInterval.SET
  def _setSessionExpiryInterval(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QMqttConnectionPropertiesData::sessionExpiryInterval'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sessionExpiryInterval', value, int)
    #  writes the data member quint32
    #      QMqttConnectionPropertiesData::sessionExpiryInterval
    self.uglySide.call(
        'ritual_set_29QMqttConnectionPropertiesData21sessionExpiryInterval',
        value,
    )

  @maximumPacketSize.SET
  def _setMaximumPacketSize(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QMqttConnectionPropertiesData::maximumPacketSize'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maximumPacketSize', value, int)
    #  writes the data member quint32
    #      QMqttConnectionPropertiesData::maximumPacketSize
    self.uglySide.call(
        'ritual_set_29QMqttConnectionPropertiesData17maximumPacketSize',
        value,
    )

  @maximumReceive.SET
  def _setMaximumReceive(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16
    QMqttConnectionPropertiesData::maximumReceive'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maximumReceive', value, int)
    #  writes the data member quint16
    #      QMqttConnectionPropertiesData::maximumReceive
    self.uglySide.call(
        'ritual_set_29QMqttConnectionPropertiesData14maximumReceive', value,
    )

  @maximumTopicAlias.SET
  def _setMaximumTopicAlias(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16
    QMqttConnectionPropertiesData::maximumTopicAlias'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maximumTopicAlias', value, int)
    #  writes the data member quint16
    #      QMqttConnectionPropertiesData::maximumTopicAlias
    self.uglySide.call(
        'ritual_set_29QMqttConnectionPropertiesData17maximumTopicAlias',
        value,
    )

  @requestResponseInformation.SET
  def _setRequestResponseInformation(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QMqttConnectionPropertiesData::requestResponseInformation'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('requestResponseInformation', value, bool)
    #  writes the data member bool
    #      QMqttConnectionPropertiesData::requestResponseInformation
    self.uglySide.call(
        'ritual_set_29QMqttConnectionPropertiesData26requestResponseInforma'
        'tion',
        value,
    )

  @requestProblemInformation.SET
  def _setRequestProblemInformation(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QMqttConnectionPropertiesData::requestProblemInformation'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('requestProblemInformation', value, bool)
    #  writes the data member bool
    #      QMqttConnectionPropertiesData::requestProblemInformation
    self.uglySide.call(
        'ritual_set_29QMqttConnectionPropertiesData25requestProblemInformat'
        'ion',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QMqttConnectionPropertiesData:
    """
    Gives a new QMqttConnectionPropertiesData made by Qt's copy constructor:
    a C++ QMqttConnectionPropertiesData of its own, which Python owns,
    holding what this one holds.
    """
    return QMqttConnectionPropertiesData(self)

  def __deepcopy__(self, memo: dict) -> QMqttConnectionPropertiesData:
    """As '__copy__': C++ copies a QMqttConnectionPropertiesData whole."""
    return QMqttConnectionPropertiesData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QMqttConnectionPropertiesData::QMqttConnectionPropertiesData()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmqttconnectionpropertiesdata.html
    """
    #  QMqttConnectionPropertiesData::QMqttConnectionPropertiesData()
    self._noteCreation(
        QMqttConnectionPropertiesData, lambda: Rituals.callFrom(
            'QtMqtt', 'ritual_ZN29QMqttConnectionPropertiesDataC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QMqttConnectionPropertiesData) -> None:
    """
    Notes what was given, for Qt's
    'QMqttConnectionPropertiesData::QMqttConnectionPropertiesData(const
    QMqttConnectionPropertiesData &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmqttconnectionpropertiesdata.html

    Parameters
    ----------

    other : QMqttConnectionPropertiesData
      Passed on as a value: Qt reads the C++ QMqttConnectionPropertiesData,
      which stays Python's own.
    """
    #  QMqttConnectionPropertiesData::QMqttConnectionPropertiesData(const
    #      QMqttConnectionPropertiesData &other)
    self._noteCreation(
        QMqttConnectionPropertiesData, lambda: Rituals.callFrom(
            'QtMqtt', 'ritual_ZN29QMqttConnectionPropertiesDataC1ERKS_',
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
