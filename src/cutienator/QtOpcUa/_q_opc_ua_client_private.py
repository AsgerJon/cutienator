"""
QOpcUaClientPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpcUa/6.12.0/QtOpcUa/private/qopcuaclient_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QOpcUaClientPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QObjectPrivate, QStringList
from . import QOpcUa, QOpcUaClient

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QOpcUaApplicationIdentity, QOpcUaClientImpl
  from . import QOpcUaEndpointDescription, QOpcUaPkiConfiguration
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QOpcUaApplicationIdentity = WAIT['QOpcUaApplicationIdentity']
  QOpcUaClientImpl = WAIT['QOpcUaClientImpl']
  QOpcUaEndpointDescription = WAIT['QOpcUaEndpointDescription']
  QOpcUaPkiConfiguration = WAIT['QOpcUaPkiConfiguration']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QOpcUaClientPrivate(QObjectPrivate):
  """
  The cute side of Qt's QOpcUaClientPrivate: a plain Python object standing
  in front of one C++ QOpcUaClientPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QOpcUaClientPrivate is
  built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QOpcUaClientPrivate that has a ritual and that
  Python can call so far, 12 names in all: 'q_func', 'connectToEndpoint',
  'disconnectFromEndpoint', 'setStateAndError', 'updateNamespaceArray',
  'namespaceArray', 'namespaceArrayUpdated', 'setupNamespaceArrayMonitoring',
  'setApplicationIdentity', 'applicationIdentity', 'setPkiConfiguration',
  'pkiConfiguration'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's QOpcUaClientPrivate that Python can read are
  attributes, 11 in all: 'm_connectionSettings',
  'm_authenticationInformation', 'm_applicationIdentity', 'm_pkiConfig',
  'm_state', 'm_error', 'm_endpoint', 'm_enableNamespaceArrayAutoupdate',
  'm_namespaceArray', 'm_namespaceArrayAutoupdateEnabled',
  'm_namespaceArrayUpdateInterval'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QOpcUaClient *QOpcUaClientPrivate::q_func() const': takes in
    Python what 'QOpcUaClient *QOpcUaClientPrivate::q_func()' takes.
  - Qt's 'QOpcUaClientPrivate::~QOpcUaClientPrivate()': the destructor:
    Python never removes a C++ QOpcUaClientPrivate.

  What has no ritual
  ------------------

  1 of the 16 functions Qt declares: 1 cannot be called and cannot be called
  through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QOpcUaClientPrivate is created at the first use, not by
    'QOpcUaClientPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QOpcUaClientPrivate.
  - Each name of Qt's QOpcUaClientPrivate that has no cute function yet,
    'checkAndSetUrl', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpcUaClientPrivate'

  #  What C++ makes a QOpcUaClientPrivate of, unasked, where a
  #  QOpcUaClientPrivate is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QOpcUaClientPrivate is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QOpcUaClientImpl',)

  #  A C++ QOpcUaClientPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QOpcUaClientPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QOpcUaClientPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_connectionSettings = Field()
  m_authenticationInformation = Field()
  m_applicationIdentity = Field()
  m_pkiConfig = Field()
  m_state = Field()
  m_error = Field()
  m_endpoint = Field()
  m_enableNamespaceArrayAutoupdate = Field()
  m_namespaceArray = Field()
  m_namespaceArrayAutoupdateEnabled = Field()
  m_namespaceArrayUpdateInterval = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_connectionSettings.GET
  def _getM_connectionSettings(self) -> QOpcUaConnectionSettings:
    """
    Reads Qt's data member 'QOpcUaConnectionSettings
    QOpcUaClientPrivate::m_connectionSettings' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QOpcUaClientPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QOpcUaConnectionSettings
    #      QOpcUaClientPrivate::m_connectionSettings
    address = self.uglySide.call(
        'ritual_get_19QOpcUaClientPrivate20m_connectionSettings',
    )
    from . import QOpcUaConnectionSettings
    return QOpcUaConnectionSettings._cuteInside(address, self)

  @m_authenticationInformation.GET
  def _getM_authenticationInformation(
      self,
  ) -> QOpcUaAuthenticationInformation:
    """
    Reads Qt's data member 'QOpcUaAuthenticationInformation
    QOpcUaClientPrivate::m_authenticationInformation' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QOpcUaClientPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QOpcUaAuthenticationInformation
    #      QOpcUaClientPrivate::m_authenticationInformation
    address = self.uglySide.call(
        'ritual_get_19QOpcUaClientPrivate27m_authenticationInformation',
    )
    from . import QOpcUaAuthenticationInformation
    return QOpcUaAuthenticationInformation._cuteInside(address, self)

  @m_applicationIdentity.GET
  def _getM_applicationIdentity(self) -> QOpcUaApplicationIdentity:
    """
    Reads Qt's data member 'QOpcUaApplicationIdentity
    QOpcUaClientPrivate::m_applicationIdentity' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QOpcUaClientPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QOpcUaApplicationIdentity
    #      QOpcUaClientPrivate::m_applicationIdentity
    address = self.uglySide.call(
        'ritual_get_19QOpcUaClientPrivate21m_applicationIdentity',
    )
    from . import QOpcUaApplicationIdentity
    return QOpcUaApplicationIdentity._cuteInside(address, self)

  @m_pkiConfig.GET
  def _getM_pkiConfig(self) -> QOpcUaPkiConfiguration:
    """
    Reads Qt's data member 'QOpcUaPkiConfiguration
    QOpcUaClientPrivate::m_pkiConfig' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QOpcUaClientPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QOpcUaPkiConfiguration
    #      QOpcUaClientPrivate::m_pkiConfig
    address = self.uglySide.call(
        'ritual_get_19QOpcUaClientPrivate11m_pkiConfig',
    )
    from . import QOpcUaPkiConfiguration
    return QOpcUaPkiConfiguration._cuteInside(address, self)

  @m_state.GET
  def _getM_state(self) -> QOpcUaClient.ClientState:
    """
    Reads Qt's data member 'QOpcUaClient::ClientState
    QOpcUaClientPrivate::m_state'.
    """
    #  reads the data member QOpcUaClient::ClientState
    #      QOpcUaClientPrivate::m_state
    return QOpcUaClient.ClientState(self.uglySide.call(
        'ritual_get_19QOpcUaClientPrivate7m_state',
    ))

  @m_error.GET
  def _getM_error(self) -> QOpcUaClient.ClientError:
    """
    Reads Qt's data member 'QOpcUaClient::ClientError
    QOpcUaClientPrivate::m_error'.
    """
    #  reads the data member QOpcUaClient::ClientError
    #      QOpcUaClientPrivate::m_error
    return QOpcUaClient.ClientError(self.uglySide.call(
        'ritual_get_19QOpcUaClientPrivate7m_error',
    ))

  @m_endpoint.GET
  def _getM_endpoint(self) -> QOpcUaEndpointDescription:
    """
    Reads Qt's data member 'QOpcUaEndpointDescription
    QOpcUaClientPrivate::m_endpoint' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QOpcUaClientPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QOpcUaEndpointDescription
    #      QOpcUaClientPrivate::m_endpoint
    address = self.uglySide.call(
        'ritual_get_19QOpcUaClientPrivate10m_endpoint',
    )
    from . import QOpcUaEndpointDescription
    return QOpcUaEndpointDescription._cuteInside(address, self)

  @m_enableNamespaceArrayAutoupdate.GET
  def _getM_enableNamespaceArrayAutoupdate(self) -> bool:
    """
    Reads Qt's data member 'bool
    QOpcUaClientPrivate::m_enableNamespaceArrayAutoupdate'.
    """
    #  reads the data member bool
    #      QOpcUaClientPrivate::m_enableNamespaceArrayAutoupdate
    return self.uglySide.call(
        'ritual_get_19QOpcUaClientPrivate32m_enableNamespaceArrayAutoupdate',
    )

  @m_namespaceArray.GET
  def _getM_namespaceArray(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList
    QOpcUaClientPrivate::m_namespaceArray' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QOpcUaClientPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QStringList
    #      QOpcUaClientPrivate::m_namespaceArray
    address = self.uglySide.call(
        'ritual_get_19QOpcUaClientPrivate16m_namespaceArray',
    )
    return QStringList._cuteInside(address, self)

  @m_namespaceArrayAutoupdateEnabled.GET
  def _getM_namespaceArrayAutoupdateEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    QOpcUaClientPrivate::m_namespaceArrayAutoupdateEnabled'.
    """
    #  reads the data member bool
    #      QOpcUaClientPrivate::m_namespaceArrayAutoupdateEnabled
    return self.uglySide.call(
        'ritual_get_19QOpcUaClientPrivate33m_namespaceArrayAutoupdateEnable'
        'd',
    )

  @m_namespaceArrayUpdateInterval.GET
  def _getM_namespaceArrayUpdateInterval(self) -> int:
    """
    Reads Qt's data member 'unsigned int
    QOpcUaClientPrivate::m_namespaceArrayUpdateInterval'.
    """
    #  reads the data member unsigned int
    #      QOpcUaClientPrivate::m_namespaceArrayUpdateInterval
    return self.uglySide.call(
        'ritual_get_19QOpcUaClientPrivate30m_namespaceArrayUpdateInterval',
    )

  def namespaceArray(self) -> QStringList:
    """
    Calls Qt's 'QStringList QOpcUaClientPrivate::namespaceArray() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuaclientprivate.html#namespaceArray

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QOpcUaClientPrivate::namespaceArray() const
    address = self.uglySide.call(
        'ritual_ZNK19QOpcUaClientPrivate14namespaceArrayEv',
    )
    return QStringList._cuteOwning(address)

  def applicationIdentity(self) -> QOpcUaApplicationIdentity:
    """
    Calls Qt's 'QOpcUaApplicationIdentity
    QOpcUaClientPrivate::applicationIdentity() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuaclientprivate.html#applicationIdentity

    Returns
    -------

    QOpcUaApplicationIdentity
      A new cute QOpcUaApplicationIdentity around the copy Qt gave back.
      Python owns it.
    """
    #  QOpcUaApplicationIdentity QOpcUaClientPrivate::applicationIdentity()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK19QOpcUaClientPrivate19applicationIdentityEv',
    )
    from . import QOpcUaApplicationIdentity
    return QOpcUaApplicationIdentity._cuteOwning(address)

  def pkiConfiguration(self) -> QOpcUaPkiConfiguration:
    """
    Calls Qt's 'QOpcUaPkiConfiguration
    QOpcUaClientPrivate::pkiConfiguration() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuaclientprivate.html#pkiConfiguration

    Returns
    -------

    QOpcUaPkiConfiguration
      A new cute QOpcUaPkiConfiguration around the copy Qt gave back. Python
      owns it.
    """
    #  QOpcUaPkiConfiguration QOpcUaClientPrivate::pkiConfiguration() const
    address = self.uglySide.call(
        'ritual_ZNK19QOpcUaClientPrivate16pkiConfigurationEv',
    )
    from . import QOpcUaPkiConfiguration
    return QOpcUaPkiConfiguration._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_connectionSettings.SET
  def _setM_connectionSettings(
      self,
      value: QOpcUaConnectionSettings,
  ) -> None:
    """
    Writes Qt's data member 'QOpcUaConnectionSettings
    QOpcUaClientPrivate::m_connectionSettings'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QOpcUaConnectionSettings
    if not isinstance(value, QOpcUaConnectionSettings):
      raise TypeException(
          'm_connectionSettings', value, QOpcUaConnectionSettings)
    #  writes the data member QOpcUaConnectionSettings
    #      QOpcUaClientPrivate::m_connectionSettings
    self.uglySide.call(
        'ritual_set_19QOpcUaClientPrivate20m_connectionSettings',
        self._valueOf(value),
    )

  @m_authenticationInformation.SET
  def _setM_authenticationInformation(
      self,
      value: QOpcUaAuthenticationInformation,
  ) -> None:
    """
    Writes Qt's data member 'QOpcUaAuthenticationInformation
    QOpcUaClientPrivate::m_authenticationInformation'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QOpcUaAuthenticationInformation
    if not isinstance(value, QOpcUaAuthenticationInformation):
      raise TypeException(
          'm_authenticationInformation', value, QOpcUaAuthenticationInformation)
    #  writes the data member QOpcUaAuthenticationInformation
    #      QOpcUaClientPrivate::m_authenticationInformation
    self.uglySide.call(
        'ritual_set_19QOpcUaClientPrivate27m_authenticationInformation',
        self._valueOf(value),
    )

  @m_applicationIdentity.SET
  def _setM_applicationIdentity(
      self,
      value: QOpcUaApplicationIdentity,
  ) -> None:
    """
    Writes Qt's data member 'QOpcUaApplicationIdentity
    QOpcUaClientPrivate::m_applicationIdentity'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QOpcUaApplicationIdentity
    if not isinstance(value, QOpcUaApplicationIdentity):
      raise TypeException(
          'm_applicationIdentity', value, QOpcUaApplicationIdentity)
    #  writes the data member QOpcUaApplicationIdentity
    #      QOpcUaClientPrivate::m_applicationIdentity
    self.uglySide.call(
        'ritual_set_19QOpcUaClientPrivate21m_applicationIdentity',
        self._valueOf(value),
    )

  @m_pkiConfig.SET
  def _setM_pkiConfig(self, value: QOpcUaPkiConfiguration) -> None:
    """
    Writes Qt's data member 'QOpcUaPkiConfiguration
    QOpcUaClientPrivate::m_pkiConfig'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QOpcUaPkiConfiguration
    if not isinstance(value, QOpcUaPkiConfiguration):
      raise TypeException('m_pkiConfig', value, QOpcUaPkiConfiguration)
    #  writes the data member QOpcUaPkiConfiguration
    #      QOpcUaClientPrivate::m_pkiConfig
    self.uglySide.call(
        'ritual_set_19QOpcUaClientPrivate11m_pkiConfig',
        self._valueOf(value),
    )

  @m_state.SET
  def _setM_state(self, value: QOpcUaClient.ClientState) -> None:
    """
    Writes Qt's data member 'QOpcUaClient::ClientState
    QOpcUaClientPrivate::m_state'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QOpcUaClient.ClientState):
      raise TypeException('m_state', value, QOpcUaClient.ClientState)
    #  writes the data member QOpcUaClient::ClientState
    #      QOpcUaClientPrivate::m_state
    self.uglySide.call(
        'ritual_set_19QOpcUaClientPrivate7m_state', value.value,
    )

  @m_error.SET
  def _setM_error(self, value: QOpcUaClient.ClientError) -> None:
    """
    Writes Qt's data member 'QOpcUaClient::ClientError
    QOpcUaClientPrivate::m_error'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QOpcUaClient.ClientError):
      raise TypeException('m_error', value, QOpcUaClient.ClientError)
    #  writes the data member QOpcUaClient::ClientError
    #      QOpcUaClientPrivate::m_error
    self.uglySide.call(
        'ritual_set_19QOpcUaClientPrivate7m_error', value.value,
    )

  @m_endpoint.SET
  def _setM_endpoint(self, value: QOpcUaEndpointDescription) -> None:
    """
    Writes Qt's data member 'QOpcUaEndpointDescription
    QOpcUaClientPrivate::m_endpoint'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QOpcUaEndpointDescription
    if not isinstance(value, QOpcUaEndpointDescription):
      raise TypeException('m_endpoint', value, QOpcUaEndpointDescription)
    #  writes the data member QOpcUaEndpointDescription
    #      QOpcUaClientPrivate::m_endpoint
    self.uglySide.call(
        'ritual_set_19QOpcUaClientPrivate10m_endpoint', self._valueOf(value),
    )

  @m_enableNamespaceArrayAutoupdate.SET
  def _setM_enableNamespaceArrayAutoupdate(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QOpcUaClientPrivate::m_enableNamespaceArrayAutoupdate'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_enableNamespaceArrayAutoupdate', value, bool)
    #  writes the data member bool
    #      QOpcUaClientPrivate::m_enableNamespaceArrayAutoupdate
    self.uglySide.call(
        'ritual_set_19QOpcUaClientPrivate32m_enableNamespaceArrayAutoupdate',
        value,
    )

  @m_namespaceArray.SET
  def _setM_namespaceArray(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    QOpcUaClientPrivate::m_namespaceArray'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_namespaceArray', value, QStringList)
    #  writes the data member QStringList
    #      QOpcUaClientPrivate::m_namespaceArray
    self.uglySide.call(
        'ritual_set_19QOpcUaClientPrivate16m_namespaceArray',
        self._valueOf(value),
    )

  @m_namespaceArrayAutoupdateEnabled.SET
  def _setM_namespaceArrayAutoupdateEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QOpcUaClientPrivate::m_namespaceArrayAutoupdateEnabled'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_namespaceArrayAutoupdateEnabled', value, bool)
    #  writes the data member bool
    #      QOpcUaClientPrivate::m_namespaceArrayAutoupdateEnabled
    self.uglySide.call(
        'ritual_set_19QOpcUaClientPrivate33m_namespaceArrayAutoupdateEnable'
        'd',
        value,
    )

  @m_namespaceArrayUpdateInterval.SET
  def _setM_namespaceArrayUpdateInterval(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int
    QOpcUaClientPrivate::m_namespaceArrayUpdateInterval'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_namespaceArrayUpdateInterval', value, int)
    #  writes the data member unsigned int
    #      QOpcUaClientPrivate::m_namespaceArrayUpdateInterval
    self.uglySide.call(
        'ritual_set_19QOpcUaClientPrivate30m_namespaceArrayUpdateInterval',
        value,
    )

  @overload(QOpcUaClient.ClientState)
  @overload(QOpcUaClient.ClientState, QOpcUaClient.ClientError)
  def setStateAndError(
      self,
      state: QOpcUaClient.ClientState,
      error: QOpcUaClient.ClientError = QOpcUaClient.ClientError.NoError,
  ) -> None:
    """
    Calls Qt's 'void
    QOpcUaClientPrivate::setStateAndError(QOpcUaClient::ClientState state,
    QOpcUaClient::ClientError error)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuaclientprivate.html#setStateAndError

    Parameters
    ----------

    state : QOpcUaClient.ClientState
      Passed on as its number.

    error : QOpcUaClient.ClientError
      Passed on as its number. May be left out, as in Qt: it is then
      QOpcUaClient.ClientError.NoError.
    """
    #  void QOpcUaClientPrivate::setStateAndError(QOpcUaClient::ClientState
    #      state, QOpcUaClient::ClientError error)
    self.uglySide.call(
        'ritual_ZN19QOpcUaClientPrivate16setStateAndErrorEN12QOpcUaClient11'
        'ClientStateENS0_11ClientErrorE',
        state.value, error.value,
    )

  @overload(QOpcUaApplicationIdentity)
  def setApplicationIdentity(
      self,
      identity: QOpcUaApplicationIdentity,
  ) -> None:
    """
    Calls Qt's 'void QOpcUaClientPrivate::setApplicationIdentity(const
    QOpcUaApplicationIdentity &identity)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuaclientprivate.html#setApplicationIdentity

    Parameters
    ----------

    identity : QOpcUaApplicationIdentity
      Passed on as a value: Qt reads the C++ QOpcUaApplicationIdentity, which
      stays Python's own.
    """
    #  void QOpcUaClientPrivate::setApplicationIdentity(const
    #      QOpcUaApplicationIdentity &identity)
    self.uglySide.call(
        'ritual_ZN19QOpcUaClientPrivate22setApplicationIdentityERK25QOpcUaA'
        'pplicationIdentity',
        self._valueOf(identity),
    )

  @overload(QOpcUaPkiConfiguration)
  def setPkiConfiguration(self, config: QOpcUaPkiConfiguration) -> None:
    """
    Calls Qt's 'void QOpcUaClientPrivate::setPkiConfiguration(const
    QOpcUaPkiConfiguration &config)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuaclientprivate.html#setPkiConfiguration

    Parameters
    ----------

    config : QOpcUaPkiConfiguration
      Passed on as a value: Qt reads the C++ QOpcUaPkiConfiguration, which
      stays Python's own.
    """
    #  void QOpcUaClientPrivate::setPkiConfiguration(const
    #      QOpcUaPkiConfiguration &config)
    self.uglySide.call(
        'ritual_ZN19QOpcUaClientPrivate19setPkiConfigurationERK22QOpcUaPkiC'
        'onfiguration',
        self._valueOf(config),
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

  @overload(QOpcUaClientImpl)
  @overload(NoneType)
  def __init__(self, impl: Optional[QOpcUaClientImpl]) -> None:
    """
    Notes what was given, for Qt's
    'QOpcUaClientPrivate::QOpcUaClientPrivate(QOpcUaClientImpl *impl)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuaclientprivate.html#QOpcUaClientPrivate

    Parameters
    ----------

    impl : Optional[QOpcUaClientImpl]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QOpcUaClientPrivate::QOpcUaClientPrivate(QOpcUaClientImpl *impl)
    self._noteCreation(QOpcUaClientPrivate, lambda: Rituals.callFrom(
        'QtOpcUa', 'ritual_ZN19QOpcUaClientPrivateC1EP16QOpcUaClientImpl',
        self._addressOf(impl),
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

  def q_func(self) -> Optional[QOpcUaClient]:
    """
    Calls Qt's 'QOpcUaClient *QOpcUaClientPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qopcuaclientprivate.html#q_func

    Returns
    -------

    Optional[QOpcUaClient]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QOpcUaClient *QOpcUaClientPrivate::q_func()
    address = self.uglySide.call('ritual_ZN19QOpcUaClientPrivate6q_funcEv')
    return QOpcUaClient._cuteAt(address)

  @overload(QOpcUaEndpointDescription)
  def connectToEndpoint(self, endpoint: QOpcUaEndpointDescription) -> None:
    """
    Calls Qt's 'void QOpcUaClientPrivate::connectToEndpoint(const
    QOpcUaEndpointDescription &endpoint)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuaclientprivate.html#connectToEndpoint

    Parameters
    ----------

    endpoint : QOpcUaEndpointDescription
      Passed on as a value: Qt reads the C++ QOpcUaEndpointDescription, which
      stays Python's own.
    """
    #  void QOpcUaClientPrivate::connectToEndpoint(const
    #      QOpcUaEndpointDescription &endpoint)
    self.uglySide.call(
        'ritual_ZN19QOpcUaClientPrivate17connectToEndpointERK25QOpcUaEndpoi'
        'ntDescription',
        self._valueOf(endpoint),
    )

  def disconnectFromEndpoint(self) -> None:
    """
    Calls Qt's 'void QOpcUaClientPrivate::disconnectFromEndpoint()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuaclientprivate.html#disconnectFromEndpoint
    """
    #  void QOpcUaClientPrivate::disconnectFromEndpoint()
    self.uglySide.call(
        'ritual_ZN19QOpcUaClientPrivate22disconnectFromEndpointEv',
    )

  def updateNamespaceArray(self) -> bool:
    """
    Calls Qt's 'bool QOpcUaClientPrivate::updateNamespaceArray()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuaclientprivate.html#updateNamespaceArray
    """
    #  bool QOpcUaClientPrivate::updateNamespaceArray()
    return self.uglySide.call(
        'ritual_ZN19QOpcUaClientPrivate20updateNamespaceArrayEv',
    )

  @overload(QOpcUa.NodeAttributes)
  def namespaceArrayUpdated(self, attr: QOpcUa.NodeAttributes) -> None:
    """
    Calls Qt's 'void
    QOpcUaClientPrivate::namespaceArrayUpdated(QOpcUa::NodeAttributes attr)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuaclientprivate.html#namespaceArrayUpdated

    Parameters
    ----------

    attr : QOpcUa.NodeAttributes
      Passed on as its number.
    """
    #  void QOpcUaClientPrivate::namespaceArrayUpdated(QOpcUa::NodeAttributes
    #      attr)
    self.uglySide.call(
        'ritual_ZN19QOpcUaClientPrivate21namespaceArrayUpdatedE6QFlagsIN6QO'
        'pcUa13NodeAttributeEE',
        attr.value,
    )

  def setupNamespaceArrayMonitoring(self) -> None:
    """
    Calls Qt's 'void QOpcUaClientPrivate::setupNamespaceArrayMonitoring()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuaclientprivate.html
    """
    #  void QOpcUaClientPrivate::setupNamespaceArrayMonitoring()
    self.uglySide.call(
        'ritual_ZN19QOpcUaClientPrivate29setupNamespaceArrayMonitoringEv',
    )

  @staticmethod
  def checkAndSetUrl(*__, **_) -> Never:
    """
    Qt's 'bool QOpcUaClientPrivate::checkAndSetUrl(const QUrl &url)': cannot
    be called and cannot be called through the meta-object and cannot be
    copied: no header file has its code, Qt's source does not mark it or its
    class for use from outside Qt or writes it 'inline' or nowhere, and it is
    no signal, slot or invokable function giving back nothing, of a class
    built on QObject, and Qt's source has no code for it that could be told
    from the rest.
    """
    raise NotImplementedError(
        "'QOpcUaClientPrivate.checkAndSetUrl' has no cute function yet. "
        "Qt's 'bool QOpcUaClientPrivate::checkAndSetUrl(const QUrl &url)': "
        "cannot be called and cannot be called through the meta-object and "
        "cannot be copied: no header file has its code, Qt's source does "
        "not mark it or its class for use from outside Qt or writes it "
        "'inline' or nowhere, and it is no signal, slot or invokable "
        "function giving back nothing, of a class built on QObject, and "
        "Qt's source has no code for it that could be told from the rest.")
