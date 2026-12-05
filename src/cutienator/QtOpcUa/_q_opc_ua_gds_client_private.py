"""
QOpcUaGdsClientPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpcUa/6.12.0/QtOpcUa/private/qopcuagdsclient_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QOpcUaGdsClientPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QMap, QObjectPrivate, QStringList
from . import QOpcUaGdsClient

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QOpcUaApplicationIdentity, QOpcUaApplicationRecordDataType
  from . import QOpcUaEndpointDescription, QOpcUaPkiConfiguration
  from . import QOpcUaX509CertificateSigningRequest
  from . import QOpcUaX509DistinguishedName
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QOpcUaApplicationIdentity = WAIT['QOpcUaApplicationIdentity']
  QOpcUaApplicationRecordDataType = WAIT['QOpcUaApplicationRecordDataType']
  QOpcUaEndpointDescription = WAIT['QOpcUaEndpointDescription']
  QOpcUaPkiConfiguration = WAIT['QOpcUaPkiConfiguration']
  QOpcUaX509DistinguishedName = WAIT['QOpcUaX509DistinguishedName']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QOpcUaGdsClientPrivate(QObjectPrivate):
  """
  The cute side of Qt's QOpcUaGdsClientPrivate: a plain Python object
  standing in front of one C++ QOpcUaGdsClientPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QOpcUaGdsClientPrivate is
  built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QOpcUaGdsClientPrivate that has a ritual and that
  Python can call so far, 27 names in all: 'q_func',
  'initializePrivateConnections', 'setEndpoint', 'endpoint', 'setBackend',
  'backend', 'setPkiConfiguration', 'pkiConfiguration',
  'setApplicationIdentity', 'applicationIdentity', 'setApplicationRecord',
  'applicationRecord', 'setCertificateSigningRequestPresets',
  'distinguishedNameCertificateSigningRequestPreset',
  'dnsCertificateSigningRequestPreset', 'setCertificateCheckInterval',
  'certificateCheckInterval', 'setTrustListUpdateInterval',
  'trustListUpdateInterval', 'applicationId', 'error', 'state', 'setError',
  'setState', 'resolveMethodNodes', 'registrationDone',
  'createSigningRequest'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QOpcUaGdsClientPrivate that Python can
  read are attributes, 22 in all: 'm_client', 'm_endpoint', 'm_pkiConfig',
  'm_appIdentitiy', 'm_appRecord', 'm_backend', 'm_certificateGroups',
  'm_error', 'm_state', 'm_directoryNodes', 'm_directoryNode',
  'm_certificateGroupNode', 'm_certificateTypesNodeId',
  'm_gdsNamespaceIndex', 'm_certificateTypesNode', 'm_trustListNode',
  'm_certificateFinishTimer', 'm_certificateCheckTimer',
  'm_certificateRequestId', 'm_trustListUpdateTimer', 'm_restartRequired',
  'm_configFilePath'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QOpcUaGdsClient *QOpcUaGdsClientPrivate::q_func() const':
    takes in Python what 'QOpcUaGdsClient *QOpcUaGdsClientPrivate::q_func()'
    takes.
  - Qt's 'QOpcUaGdsClientPrivate::~QOpcUaGdsClientPrivate()': the destructor:
    Python never removes a C++ QOpcUaGdsClientPrivate.

  What has no ritual
  ------------------

  27 of the 57 functions Qt declares: 26 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 1 not a gap.

  What to expect
  --------------

  - The C++ QOpcUaGdsClientPrivate is created at the first use, not by
    'QOpcUaGdsClientPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QOpcUaGdsClientPrivate.
  - Each name of Qt's QOpcUaGdsClientPrivate that has no cute function yet,
    '_q_certificateCheckTimeout', '_q_handleDirectoryNodeMethodCallFinished',
    '_q_handleResolveBrowsePathFinished', '_q_updateTrustList',
    'findRegisteredApplication', 'finishCertificateRequest',
    'getApplication', 'getCertificateGroups', 'getCertificateStatus',
    'getCertificateTypes', 'handleFindApplicationsFinished',
    'handleFinishRequestFinished', 'handleGetApplicationFinished',
    'handleGetCertificateGroupsFinished',
    'handleGetCertificateStatusFinished', 'handleGetTrustListFinished',
    'handleRegisterApplicationFinished', 'handleStartSigningRequestFinished',
    'handleUnregisterApplicationFinished', 'registerApplication',
    'resolveCertificateTypes', 'resolveDirectoryNode',
    'restartWithCredentials', 'start', 'startCertificateRequest',
    'unregisterApplication', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpcUaGdsClientPrivate'

  #  A C++ QOpcUaGdsClientPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QOpcUaGdsClientPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QOpcUaGdsClientPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_client = Field()
  m_endpoint = Field()
  m_pkiConfig = Field()
  m_appIdentitiy = Field()
  m_appRecord = Field()
  m_backend = Field()
  m_certificateGroups = Field()
  m_error = Field()
  m_state = Field()
  m_directoryNodes = Field()
  m_directoryNode = Field()
  m_certificateGroupNode = Field()
  m_certificateTypesNodeId = Field()
  m_gdsNamespaceIndex = Field()
  m_certificateTypesNode = Field()
  m_trustListNode = Field()
  m_certificateFinishTimer = Field()
  m_certificateCheckTimer = Field()
  m_certificateRequestId = Field()
  m_trustListUpdateTimer = Field()
  m_restartRequired = Field()
  m_configFilePath = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_client.GET
  def _getM_client(self) -> Optional[QOpcUaClient]:
    """
    Reads Qt's data member 'QOpcUaClient * QOpcUaGdsClientPrivate::m_client'.
    """
    #  reads the data member QOpcUaClient * QOpcUaGdsClientPrivate::m_client
    address = self.uglySide.call(
        'ritual_get_22QOpcUaGdsClientPrivate8m_client',
    )
    from . import QOpcUaClient
    return QOpcUaClient._cuteAt(address)

  @m_endpoint.GET
  def _getM_endpoint(self) -> QOpcUaEndpointDescription:
    """
    Reads Qt's data member 'QOpcUaEndpointDescription
    QOpcUaGdsClientPrivate::m_endpoint' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QOpcUaGdsClientPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QOpcUaEndpointDescription
    #      QOpcUaGdsClientPrivate::m_endpoint
    address = self.uglySide.call(
        'ritual_get_22QOpcUaGdsClientPrivate10m_endpoint',
    )
    from . import QOpcUaEndpointDescription
    return QOpcUaEndpointDescription._cuteInside(address, self)

  @m_pkiConfig.GET
  def _getM_pkiConfig(self) -> QOpcUaPkiConfiguration:
    """
    Reads Qt's data member 'QOpcUaPkiConfiguration
    QOpcUaGdsClientPrivate::m_pkiConfig' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QOpcUaGdsClientPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QOpcUaPkiConfiguration
    #      QOpcUaGdsClientPrivate::m_pkiConfig
    address = self.uglySide.call(
        'ritual_get_22QOpcUaGdsClientPrivate11m_pkiConfig',
    )
    from . import QOpcUaPkiConfiguration
    return QOpcUaPkiConfiguration._cuteInside(address, self)

  @m_appIdentitiy.GET
  def _getM_appIdentitiy(self) -> QOpcUaApplicationIdentity:
    """
    Reads Qt's data member 'QOpcUaApplicationIdentity
    QOpcUaGdsClientPrivate::m_appIdentitiy' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QOpcUaGdsClientPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QOpcUaApplicationIdentity
    #      QOpcUaGdsClientPrivate::m_appIdentitiy
    address = self.uglySide.call(
        'ritual_get_22QOpcUaGdsClientPrivate14m_appIdentitiy',
    )
    from . import QOpcUaApplicationIdentity
    return QOpcUaApplicationIdentity._cuteInside(address, self)

  @m_appRecord.GET
  def _getM_appRecord(self) -> QOpcUaApplicationRecordDataType:
    """
    Reads Qt's data member 'QOpcUaApplicationRecordDataType
    QOpcUaGdsClientPrivate::m_appRecord' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QOpcUaGdsClientPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QOpcUaApplicationRecordDataType
    #      QOpcUaGdsClientPrivate::m_appRecord
    address = self.uglySide.call(
        'ritual_get_22QOpcUaGdsClientPrivate11m_appRecord',
    )
    from . import QOpcUaApplicationRecordDataType
    return QOpcUaApplicationRecordDataType._cuteInside(address, self)

  @m_backend.GET
  def _getM_backend(self) -> str:
    """
    Reads Qt's data member 'QString QOpcUaGdsClientPrivate::m_backend'.
    """
    #  reads the data member QString QOpcUaGdsClientPrivate::m_backend
    return self.uglySide.call(
        'ritual_get_22QOpcUaGdsClientPrivate9m_backend',
    )

  @m_certificateGroups.GET
  def _getM_certificateGroups(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList
    QOpcUaGdsClientPrivate::m_certificateGroups' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QOpcUaGdsClientPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QStringList
    #      QOpcUaGdsClientPrivate::m_certificateGroups
    address = self.uglySide.call(
        'ritual_get_22QOpcUaGdsClientPrivate19m_certificateGroups',
    )
    return QStringList._cuteInside(address, self)

  @m_error.GET
  def _getM_error(self) -> QOpcUaGdsClient.Error:
    """
    Reads Qt's data member 'QOpcUaGdsClient::Error
    QOpcUaGdsClientPrivate::m_error'.
    """
    #  reads the data member QOpcUaGdsClient::Error
    #      QOpcUaGdsClientPrivate::m_error
    return QOpcUaGdsClient.Error(self.uglySide.call(
        'ritual_get_22QOpcUaGdsClientPrivate7m_error',
    ))

  @m_state.GET
  def _getM_state(self) -> QOpcUaGdsClient.State:
    """
    Reads Qt's data member 'QOpcUaGdsClient::State
    QOpcUaGdsClientPrivate::m_state'.
    """
    #  reads the data member QOpcUaGdsClient::State
    #      QOpcUaGdsClientPrivate::m_state
    return QOpcUaGdsClient.State(self.uglySide.call(
        'ritual_get_22QOpcUaGdsClientPrivate7m_state',
    ))

  @m_directoryNodes.GET
  def _getM_directoryNodes(self) -> QMap[str, str]:
    """
    Reads Qt's data member 'QMap<QString, QString>
    QOpcUaGdsClientPrivate::m_directoryNodes' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QOpcUaGdsClientPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QMap<QString, QString>
    #      QOpcUaGdsClientPrivate::m_directoryNodes
    address = self.uglySide.call(
        'ritual_get_22QOpcUaGdsClientPrivate16m_directoryNodes',
    )
    return QMap[str, str]._cuteInside(address, self)

  @m_directoryNode.GET
  def _getM_directoryNode(self) -> Optional[QOpcUaNode]:
    """
    Reads Qt's data member 'QOpcUaNode *
    QOpcUaGdsClientPrivate::m_directoryNode'.
    """
    #  reads the data member QOpcUaNode *
    #      QOpcUaGdsClientPrivate::m_directoryNode
    address = self.uglySide.call(
        'ritual_get_22QOpcUaGdsClientPrivate15m_directoryNode',
    )
    from . import QOpcUaNode
    return QOpcUaNode._cuteAt(address)

  @m_certificateGroupNode.GET
  def _getM_certificateGroupNode(self) -> Optional[QOpcUaNode]:
    """
    Reads Qt's data member 'QOpcUaNode *
    QOpcUaGdsClientPrivate::m_certificateGroupNode'.
    """
    #  reads the data member QOpcUaNode *
    #      QOpcUaGdsClientPrivate::m_certificateGroupNode
    address = self.uglySide.call(
        'ritual_get_22QOpcUaGdsClientPrivate22m_certificateGroupNode',
    )
    from . import QOpcUaNode
    return QOpcUaNode._cuteAt(address)

  @m_certificateTypesNodeId.GET
  def _getM_certificateTypesNodeId(self) -> str:
    """
    Reads Qt's data member 'QString
    QOpcUaGdsClientPrivate::m_certificateTypesNodeId'.
    """
    #  reads the data member QString
    #      QOpcUaGdsClientPrivate::m_certificateTypesNodeId
    return self.uglySide.call(
        'ritual_get_22QOpcUaGdsClientPrivate24m_certificateTypesNodeId',
    )

  @m_gdsNamespaceIndex.GET
  def _getM_gdsNamespaceIndex(self) -> int:
    """
    Reads Qt's data member 'int QOpcUaGdsClientPrivate::m_gdsNamespaceIndex'.
    """
    #  reads the data member int QOpcUaGdsClientPrivate::m_gdsNamespaceIndex
    return self.uglySide.call(
        'ritual_get_22QOpcUaGdsClientPrivate19m_gdsNamespaceIndex',
    )

  @m_certificateTypesNode.GET
  def _getM_certificateTypesNode(self) -> Optional[QOpcUaNode]:
    """
    Reads Qt's data member 'QOpcUaNode *
    QOpcUaGdsClientPrivate::m_certificateTypesNode'.
    """
    #  reads the data member QOpcUaNode *
    #      QOpcUaGdsClientPrivate::m_certificateTypesNode
    address = self.uglySide.call(
        'ritual_get_22QOpcUaGdsClientPrivate22m_certificateTypesNode',
    )
    from . import QOpcUaNode
    return QOpcUaNode._cuteAt(address)

  @m_trustListNode.GET
  def _getM_trustListNode(self) -> Optional[QOpcUaNode]:
    """
    Reads Qt's data member 'QOpcUaNode *
    QOpcUaGdsClientPrivate::m_trustListNode'.
    """
    #  reads the data member QOpcUaNode *
    #      QOpcUaGdsClientPrivate::m_trustListNode
    address = self.uglySide.call(
        'ritual_get_22QOpcUaGdsClientPrivate15m_trustListNode',
    )
    from . import QOpcUaNode
    return QOpcUaNode._cuteAt(address)

  @m_certificateFinishTimer.GET
  def _getM_certificateFinishTimer(self) -> Optional[QTimer]:
    """
    Reads Qt's data member 'QTimer *
    QOpcUaGdsClientPrivate::m_certificateFinishTimer'.
    """
    #  reads the data member QTimer *
    #      QOpcUaGdsClientPrivate::m_certificateFinishTimer
    address = self.uglySide.call(
        'ritual_get_22QOpcUaGdsClientPrivate24m_certificateFinishTimer',
    )
    from ..QtCore import QTimer
    return QTimer._cuteAt(address)

  @m_certificateCheckTimer.GET
  def _getM_certificateCheckTimer(self) -> Optional[QTimer]:
    """
    Reads Qt's data member 'QTimer *
    QOpcUaGdsClientPrivate::m_certificateCheckTimer'.
    """
    #  reads the data member QTimer *
    #      QOpcUaGdsClientPrivate::m_certificateCheckTimer
    address = self.uglySide.call(
        'ritual_get_22QOpcUaGdsClientPrivate23m_certificateCheckTimer',
    )
    from ..QtCore import QTimer
    return QTimer._cuteAt(address)

  @m_certificateRequestId.GET
  def _getM_certificateRequestId(self) -> str:
    """
    Reads Qt's data member 'QString
    QOpcUaGdsClientPrivate::m_certificateRequestId'.
    """
    #  reads the data member QString
    #      QOpcUaGdsClientPrivate::m_certificateRequestId
    return self.uglySide.call(
        'ritual_get_22QOpcUaGdsClientPrivate22m_certificateRequestId',
    )

  @m_trustListUpdateTimer.GET
  def _getM_trustListUpdateTimer(self) -> Optional[QTimer]:
    """
    Reads Qt's data member 'QTimer *
    QOpcUaGdsClientPrivate::m_trustListUpdateTimer'.
    """
    #  reads the data member QTimer *
    #      QOpcUaGdsClientPrivate::m_trustListUpdateTimer
    address = self.uglySide.call(
        'ritual_get_22QOpcUaGdsClientPrivate22m_trustListUpdateTimer',
    )
    from ..QtCore import QTimer
    return QTimer._cuteAt(address)

  @m_restartRequired.GET
  def _getM_restartRequired(self) -> bool:
    """
    Reads Qt's data member 'bool QOpcUaGdsClientPrivate::m_restartRequired'.
    """
    #  reads the data member bool QOpcUaGdsClientPrivate::m_restartRequired
    return self.uglySide.call(
        'ritual_get_22QOpcUaGdsClientPrivate17m_restartRequired',
    )

  @m_configFilePath.GET
  def _getM_configFilePath(self) -> str:
    """
    Reads Qt's data member 'QString
    QOpcUaGdsClientPrivate::m_configFilePath'.
    """
    #  reads the data member QString QOpcUaGdsClientPrivate::m_configFilePath
    return self.uglySide.call(
        'ritual_get_22QOpcUaGdsClientPrivate16m_configFilePath',
    )

  def endpoint(self) -> QOpcUaEndpointDescription:
    """
    Calls Qt's 'const QOpcUaEndpointDescription
    &QOpcUaGdsClientPrivate::endpoint() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagdsclientprivate.html#endpoint

    Returns
    -------

    QOpcUaEndpointDescription
      A new cute QOpcUaEndpointDescription around the copy Qt gave back.
      Python owns it.
    """
    #  const QOpcUaEndpointDescription &QOpcUaGdsClientPrivate::endpoint()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK22QOpcUaGdsClientPrivate8endpointEv',
    )
    from . import QOpcUaEndpointDescription
    return QOpcUaEndpointDescription._cuteOwning(address)

  def backend(self) -> str:
    """
    Calls Qt's 'const QString &QOpcUaGdsClientPrivate::backend() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagdsclientprivate.html#backend

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  const QString &QOpcUaGdsClientPrivate::backend() const
    return self.uglySide.call('ritual_ZNK22QOpcUaGdsClientPrivate7backendEv')

  def pkiConfiguration(self) -> QOpcUaPkiConfiguration:
    """
    Calls Qt's 'const QOpcUaPkiConfiguration
    &QOpcUaGdsClientPrivate::pkiConfiguration() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagdsclientprivate.html#pkiConfiguration

    Returns
    -------

    QOpcUaPkiConfiguration
      A new cute QOpcUaPkiConfiguration around the copy Qt gave back. Python
      owns it.
    """
    #  const QOpcUaPkiConfiguration
    #      &QOpcUaGdsClientPrivate::pkiConfiguration() const
    address = self.uglySide.call(
        'ritual_ZNK22QOpcUaGdsClientPrivate16pkiConfigurationEv',
    )
    from . import QOpcUaPkiConfiguration
    return QOpcUaPkiConfiguration._cuteOwning(address)

  def applicationIdentity(self) -> QOpcUaApplicationIdentity:
    """
    Calls Qt's 'const QOpcUaApplicationIdentity
    &QOpcUaGdsClientPrivate::applicationIdentity() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagdsclientprivate.html#applicationIdentity

    Returns
    -------

    QOpcUaApplicationIdentity
      A new cute QOpcUaApplicationIdentity around the copy Qt gave back.
      Python owns it.
    """
    #  const QOpcUaApplicationIdentity
    #      &QOpcUaGdsClientPrivate::applicationIdentity() const
    address = self.uglySide.call(
        'ritual_ZNK22QOpcUaGdsClientPrivate19applicationIdentityEv',
    )
    from . import QOpcUaApplicationIdentity
    return QOpcUaApplicationIdentity._cuteOwning(address)

  def applicationRecord(self) -> QOpcUaApplicationRecordDataType:
    """
    Calls Qt's 'const QOpcUaApplicationRecordDataType
    &QOpcUaGdsClientPrivate::applicationRecord() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagdsclientprivate.html#applicationRecord

    Returns
    -------

    QOpcUaApplicationRecordDataType
      A new cute QOpcUaApplicationRecordDataType around the copy Qt gave
      back. Python owns it.
    """
    #  const QOpcUaApplicationRecordDataType
    #      &QOpcUaGdsClientPrivate::applicationRecord() const
    address = self.uglySide.call(
        'ritual_ZNK22QOpcUaGdsClientPrivate17applicationRecordEv',
    )
    from . import QOpcUaApplicationRecordDataType
    return QOpcUaApplicationRecordDataType._cuteOwning(address)

  def distinguishedNameCertificateSigningRequestPreset(
      self,
  ) -> QOpcUaX509DistinguishedName:
    """
    Calls Qt's 'const QOpcUaX509DistinguishedName &QOpcUaGdsClientPrivate::
    distinguishedNameCertificateSigningRequestPreset() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagdsclientprivate.html

    Returns
    -------

    QOpcUaX509DistinguishedName
      A new cute QOpcUaX509DistinguishedName around the copy Qt gave back.
      Python owns it.
    """
    #  const QOpcUaX509DistinguishedName &QOpcUaGdsClientPrivate::
    #      distinguishedNameCertificateSigningRequestPreset() const
    address = self.uglySide.call(
        'ritual_ZNK22QOpcUaGdsClientPrivate48distinguishedNameCertificateSi'
        'gningRequestPresetEv',
    )
    from . import QOpcUaX509DistinguishedName
    return QOpcUaX509DistinguishedName._cuteOwning(address)

  def dnsCertificateSigningRequestPreset(self) -> str:
    """
    Calls Qt's 'const QString
    &QOpcUaGdsClientPrivate::dnsCertificateSigningRequestPreset() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagdsclientprivate.html

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  const QString
    #      &QOpcUaGdsClientPrivate::dnsCertificateSigningRequestPreset()
    #      const
    return self.uglySide.call(
        'ritual_ZNK22QOpcUaGdsClientPrivate34dnsCertificateSigningRequestPr'
        'esetEv',
    )

  def certificateCheckInterval(self) -> int:
    """
    Calls Qt's 'int QOpcUaGdsClientPrivate::certificateCheckInterval()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagdsclientprivate.html
    """
    #  int QOpcUaGdsClientPrivate::certificateCheckInterval() const
    return self.uglySide.call(
        'ritual_ZNK22QOpcUaGdsClientPrivate24certificateCheckIntervalEv',
    )

  def trustListUpdateInterval(self) -> int:
    """
    Calls Qt's 'int QOpcUaGdsClientPrivate::trustListUpdateInterval() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagdsclientprivate.html
    """
    #  int QOpcUaGdsClientPrivate::trustListUpdateInterval() const
    return self.uglySide.call(
        'ritual_ZNK22QOpcUaGdsClientPrivate23trustListUpdateIntervalEv',
    )

  def applicationId(self) -> str:
    """
    Calls Qt's 'QString QOpcUaGdsClientPrivate::applicationId() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagdsclientprivate.html#applicationId

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QOpcUaGdsClientPrivate::applicationId() const
    return self.uglySide.call(
        'ritual_ZNK22QOpcUaGdsClientPrivate13applicationIdEv',
    )

  def error(self) -> QOpcUaGdsClient.Error:
    """
    Calls Qt's 'QOpcUaGdsClient::Error QOpcUaGdsClientPrivate::error()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qopcuagdsclientprivate.html#error

    Returns
    -------

    QOpcUaGdsClient.Error
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QOpcUaGdsClient.Error(number)' gives.
    """
    #  QOpcUaGdsClient::Error QOpcUaGdsClientPrivate::error() const
    return QOpcUaGdsClient.Error(self.uglySide.call(
        'ritual_ZNK22QOpcUaGdsClientPrivate5errorEv',
    ))

  def state(self) -> QOpcUaGdsClient.State:
    """
    Calls Qt's 'QOpcUaGdsClient::State QOpcUaGdsClientPrivate::state()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qopcuagdsclientprivate.html#state

    Returns
    -------

    QOpcUaGdsClient.State
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QOpcUaGdsClient.State(number)' gives.
    """
    #  QOpcUaGdsClient::State QOpcUaGdsClientPrivate::state() const
    return QOpcUaGdsClient.State(self.uglySide.call(
        'ritual_ZNK22QOpcUaGdsClientPrivate5stateEv',
    ))

  def createSigningRequest(self) -> QOpcUaX509CertificateSigningRequest:
    """
    Calls Qt's 'QOpcUaX509CertificateSigningRequest
    QOpcUaGdsClientPrivate::createSigningRequest() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagdsclientprivate.html#createSigningRequest

    Returns
    -------

    QOpcUaX509CertificateSigningRequest
      A new cute QOpcUaX509CertificateSigningRequest around the copy Qt gave
      back. Python owns it.
    """
    #  QOpcUaX509CertificateSigningRequest
    #      QOpcUaGdsClientPrivate::createSigningRequest() const
    address = self.uglySide.call(
        'ritual_ZNK22QOpcUaGdsClientPrivate20createSigningRequestEv',
    )
    from . import QOpcUaX509CertificateSigningRequest
    return QOpcUaX509CertificateSigningRequest._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_client.SET
  def _setM_client(self, value: QOpcUaClient) -> None:
    """
    Writes Qt's data member 'QOpcUaClient *
    QOpcUaGdsClientPrivate::m_client'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QOpcUaClient
    if not isinstance(value, (QOpcUaClient, NoneType)):
      raise TypeException('m_client', value, QOpcUaClient, NoneType)
    #  writes the data member QOpcUaClient * QOpcUaGdsClientPrivate::m_client
    self.uglySide.call(
        'ritual_set_22QOpcUaGdsClientPrivate8m_client',
        self._addressOf(value),
    )

  @m_endpoint.SET
  def _setM_endpoint(self, value: QOpcUaEndpointDescription) -> None:
    """
    Writes Qt's data member 'QOpcUaEndpointDescription
    QOpcUaGdsClientPrivate::m_endpoint'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QOpcUaEndpointDescription
    if not isinstance(value, QOpcUaEndpointDescription):
      raise TypeException('m_endpoint', value, QOpcUaEndpointDescription)
    #  writes the data member QOpcUaEndpointDescription
    #      QOpcUaGdsClientPrivate::m_endpoint
    self.uglySide.call(
        'ritual_set_22QOpcUaGdsClientPrivate10m_endpoint',
        self._valueOf(value),
    )

  @m_pkiConfig.SET
  def _setM_pkiConfig(self, value: QOpcUaPkiConfiguration) -> None:
    """
    Writes Qt's data member 'QOpcUaPkiConfiguration
    QOpcUaGdsClientPrivate::m_pkiConfig'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QOpcUaPkiConfiguration
    if not isinstance(value, QOpcUaPkiConfiguration):
      raise TypeException('m_pkiConfig', value, QOpcUaPkiConfiguration)
    #  writes the data member QOpcUaPkiConfiguration
    #      QOpcUaGdsClientPrivate::m_pkiConfig
    self.uglySide.call(
        'ritual_set_22QOpcUaGdsClientPrivate11m_pkiConfig',
        self._valueOf(value),
    )

  @m_appIdentitiy.SET
  def _setM_appIdentitiy(self, value: QOpcUaApplicationIdentity) -> None:
    """
    Writes Qt's data member 'QOpcUaApplicationIdentity
    QOpcUaGdsClientPrivate::m_appIdentitiy'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QOpcUaApplicationIdentity
    if not isinstance(value, QOpcUaApplicationIdentity):
      raise TypeException('m_appIdentitiy', value, QOpcUaApplicationIdentity)
    #  writes the data member QOpcUaApplicationIdentity
    #      QOpcUaGdsClientPrivate::m_appIdentitiy
    self.uglySide.call(
        'ritual_set_22QOpcUaGdsClientPrivate14m_appIdentitiy',
        self._valueOf(value),
    )

  @m_appRecord.SET
  def _setM_appRecord(self, value: QOpcUaApplicationRecordDataType) -> None:
    """
    Writes Qt's data member 'QOpcUaApplicationRecordDataType
    QOpcUaGdsClientPrivate::m_appRecord'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QOpcUaApplicationRecordDataType
    if not isinstance(value, QOpcUaApplicationRecordDataType):
      raise TypeException(
          'm_appRecord', value, QOpcUaApplicationRecordDataType)
    #  writes the data member QOpcUaApplicationRecordDataType
    #      QOpcUaGdsClientPrivate::m_appRecord
    self.uglySide.call(
        'ritual_set_22QOpcUaGdsClientPrivate11m_appRecord',
        self._valueOf(value),
    )

  @m_backend.SET
  def _setM_backend(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QOpcUaGdsClientPrivate::m_backend'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_backend', value, str)
    #  writes the data member QString QOpcUaGdsClientPrivate::m_backend
    self.uglySide.call(
        'ritual_set_22QOpcUaGdsClientPrivate9m_backend', value,
    )

  @m_certificateGroups.SET
  def _setM_certificateGroups(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    QOpcUaGdsClientPrivate::m_certificateGroups'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_certificateGroups', value, QStringList)
    #  writes the data member QStringList
    #      QOpcUaGdsClientPrivate::m_certificateGroups
    self.uglySide.call(
        'ritual_set_22QOpcUaGdsClientPrivate19m_certificateGroups',
        self._valueOf(value),
    )

  @m_error.SET
  def _setM_error(self, value: QOpcUaGdsClient.Error) -> None:
    """
    Writes Qt's data member 'QOpcUaGdsClient::Error
    QOpcUaGdsClientPrivate::m_error'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QOpcUaGdsClient.Error):
      raise TypeException('m_error', value, QOpcUaGdsClient.Error)
    #  writes the data member QOpcUaGdsClient::Error
    #      QOpcUaGdsClientPrivate::m_error
    self.uglySide.call(
        'ritual_set_22QOpcUaGdsClientPrivate7m_error', value.value,
    )

  @m_state.SET
  def _setM_state(self, value: QOpcUaGdsClient.State) -> None:
    """
    Writes Qt's data member 'QOpcUaGdsClient::State
    QOpcUaGdsClientPrivate::m_state'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QOpcUaGdsClient.State):
      raise TypeException('m_state', value, QOpcUaGdsClient.State)
    #  writes the data member QOpcUaGdsClient::State
    #      QOpcUaGdsClientPrivate::m_state
    self.uglySide.call(
        'ritual_set_22QOpcUaGdsClientPrivate7m_state', value.value,
    )

  @m_directoryNodes.SET
  def _setM_directoryNodes(self, value: QMap[str, str]) -> None:
    """
    Writes Qt's data member 'QMap<QString, QString>
    QOpcUaGdsClientPrivate::m_directoryNodes'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QMap[str, str](value)
    if not isinstance(value, QMap[str, str]):
      raise TypeException('m_directoryNodes', value, QMap[str, str])
    #  writes the data member QMap<QString, QString>
    #      QOpcUaGdsClientPrivate::m_directoryNodes
    self.uglySide.call(
        'ritual_set_22QOpcUaGdsClientPrivate16m_directoryNodes',
        self._valueOf(value),
    )

  @m_directoryNode.SET
  def _setM_directoryNode(self, value: QOpcUaNode) -> None:
    """
    Writes Qt's data member 'QOpcUaNode *
    QOpcUaGdsClientPrivate::m_directoryNode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QOpcUaNode
    if not isinstance(value, (QOpcUaNode, NoneType)):
      raise TypeException('m_directoryNode', value, QOpcUaNode, NoneType)
    #  writes the data member QOpcUaNode *
    #      QOpcUaGdsClientPrivate::m_directoryNode
    self.uglySide.call(
        'ritual_set_22QOpcUaGdsClientPrivate15m_directoryNode',
        self._addressOf(value),
    )

  @m_certificateGroupNode.SET
  def _setM_certificateGroupNode(self, value: QOpcUaNode) -> None:
    """
    Writes Qt's data member 'QOpcUaNode *
    QOpcUaGdsClientPrivate::m_certificateGroupNode'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QOpcUaNode
    if not isinstance(value, (QOpcUaNode, NoneType)):
      raise TypeException(
          'm_certificateGroupNode', value, QOpcUaNode, NoneType)
    #  writes the data member QOpcUaNode *
    #      QOpcUaGdsClientPrivate::m_certificateGroupNode
    self.uglySide.call(
        'ritual_set_22QOpcUaGdsClientPrivate22m_certificateGroupNode',
        self._addressOf(value),
    )

  @m_certificateTypesNodeId.SET
  def _setM_certificateTypesNodeId(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QOpcUaGdsClientPrivate::m_certificateTypesNodeId'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_certificateTypesNodeId', value, str)
    #  writes the data member QString
    #      QOpcUaGdsClientPrivate::m_certificateTypesNodeId
    self.uglySide.call(
        'ritual_set_22QOpcUaGdsClientPrivate24m_certificateTypesNodeId',
        value,
    )

  @m_gdsNamespaceIndex.SET
  def _setM_gdsNamespaceIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QOpcUaGdsClientPrivate::m_gdsNamespaceIndex'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_gdsNamespaceIndex', value, int)
    #  writes the data member int QOpcUaGdsClientPrivate::m_gdsNamespaceIndex
    self.uglySide.call(
        'ritual_set_22QOpcUaGdsClientPrivate19m_gdsNamespaceIndex', value,
    )

  @m_certificateTypesNode.SET
  def _setM_certificateTypesNode(self, value: QOpcUaNode) -> None:
    """
    Writes Qt's data member 'QOpcUaNode *
    QOpcUaGdsClientPrivate::m_certificateTypesNode'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QOpcUaNode
    if not isinstance(value, (QOpcUaNode, NoneType)):
      raise TypeException(
          'm_certificateTypesNode', value, QOpcUaNode, NoneType)
    #  writes the data member QOpcUaNode *
    #      QOpcUaGdsClientPrivate::m_certificateTypesNode
    self.uglySide.call(
        'ritual_set_22QOpcUaGdsClientPrivate22m_certificateTypesNode',
        self._addressOf(value),
    )

  @m_trustListNode.SET
  def _setM_trustListNode(self, value: QOpcUaNode) -> None:
    """
    Writes Qt's data member 'QOpcUaNode *
    QOpcUaGdsClientPrivate::m_trustListNode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QOpcUaNode
    if not isinstance(value, (QOpcUaNode, NoneType)):
      raise TypeException('m_trustListNode', value, QOpcUaNode, NoneType)
    #  writes the data member QOpcUaNode *
    #      QOpcUaGdsClientPrivate::m_trustListNode
    self.uglySide.call(
        'ritual_set_22QOpcUaGdsClientPrivate15m_trustListNode',
        self._addressOf(value),
    )

  @m_certificateFinishTimer.SET
  def _setM_certificateFinishTimer(self, value: QTimer) -> None:
    """
    Writes Qt's data member 'QTimer *
    QOpcUaGdsClientPrivate::m_certificateFinishTimer'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QTimer
    if not isinstance(value, (QTimer, NoneType)):
      raise TypeException(
          'm_certificateFinishTimer', value, QTimer, NoneType)
    #  writes the data member QTimer *
    #      QOpcUaGdsClientPrivate::m_certificateFinishTimer
    self.uglySide.call(
        'ritual_set_22QOpcUaGdsClientPrivate24m_certificateFinishTimer',
        self._addressOf(value),
    )

  @m_certificateCheckTimer.SET
  def _setM_certificateCheckTimer(self, value: QTimer) -> None:
    """
    Writes Qt's data member 'QTimer *
    QOpcUaGdsClientPrivate::m_certificateCheckTimer'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QTimer
    if not isinstance(value, (QTimer, NoneType)):
      raise TypeException('m_certificateCheckTimer', value, QTimer, NoneType)
    #  writes the data member QTimer *
    #      QOpcUaGdsClientPrivate::m_certificateCheckTimer
    self.uglySide.call(
        'ritual_set_22QOpcUaGdsClientPrivate23m_certificateCheckTimer',
        self._addressOf(value),
    )

  @m_certificateRequestId.SET
  def _setM_certificateRequestId(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QOpcUaGdsClientPrivate::m_certificateRequestId'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_certificateRequestId', value, str)
    #  writes the data member QString
    #      QOpcUaGdsClientPrivate::m_certificateRequestId
    self.uglySide.call(
        'ritual_set_22QOpcUaGdsClientPrivate22m_certificateRequestId', value,
    )

  @m_trustListUpdateTimer.SET
  def _setM_trustListUpdateTimer(self, value: QTimer) -> None:
    """
    Writes Qt's data member 'QTimer *
    QOpcUaGdsClientPrivate::m_trustListUpdateTimer'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QTimer
    if not isinstance(value, (QTimer, NoneType)):
      raise TypeException('m_trustListUpdateTimer', value, QTimer, NoneType)
    #  writes the data member QTimer *
    #      QOpcUaGdsClientPrivate::m_trustListUpdateTimer
    self.uglySide.call(
        'ritual_set_22QOpcUaGdsClientPrivate22m_trustListUpdateTimer',
        self._addressOf(value),
    )

  @m_restartRequired.SET
  def _setM_restartRequired(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QOpcUaGdsClientPrivate::m_restartRequired'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_restartRequired', value, bool)
    #  writes the data member bool QOpcUaGdsClientPrivate::m_restartRequired
    self.uglySide.call(
        'ritual_set_22QOpcUaGdsClientPrivate17m_restartRequired', value,
    )

  @m_configFilePath.SET
  def _setM_configFilePath(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QOpcUaGdsClientPrivate::m_configFilePath'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_configFilePath', value, str)
    #  writes the data member QString
    #      QOpcUaGdsClientPrivate::m_configFilePath
    self.uglySide.call(
        'ritual_set_22QOpcUaGdsClientPrivate16m_configFilePath', value,
    )

  @overload(QOpcUaEndpointDescription)
  def setEndpoint(self, url: QOpcUaEndpointDescription) -> None:
    """
    Calls Qt's 'void QOpcUaGdsClientPrivate::setEndpoint(const
    QOpcUaEndpointDescription &url)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagdsclientprivate.html#setEndpoint

    Parameters
    ----------

    url : QOpcUaEndpointDescription
      Passed on as a value: Qt reads the C++ QOpcUaEndpointDescription, which
      stays Python's own.
    """
    #  void QOpcUaGdsClientPrivate::setEndpoint(const
    #      QOpcUaEndpointDescription &url)
    self.uglySide.call(
        'ritual_ZN22QOpcUaGdsClientPrivate11setEndpointERK25QOpcUaEndpointD'
        'escription',
        self._valueOf(url),
    )

  @overload(str)
  def setBackend(self, backend: str) -> None:
    """
    Calls Qt's 'void QOpcUaGdsClientPrivate::setBackend(const QString &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagdsclientprivate.html#setBackend

    Parameters
    ----------

    backend : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QOpcUaGdsClientPrivate::setBackend(const QString &a0)
    self.uglySide.call(
        'ritual_ZN22QOpcUaGdsClientPrivate10setBackendERK7QString', backend,
    )

  @overload(QOpcUaPkiConfiguration)
  def setPkiConfiguration(self, pkiConfig: QOpcUaPkiConfiguration) -> None:
    """
    Calls Qt's 'void QOpcUaGdsClientPrivate::setPkiConfiguration(const
    QOpcUaPkiConfiguration &pkiConfig)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagdsclientprivate.html#setPkiConfiguration

    Parameters
    ----------

    pkiConfig : QOpcUaPkiConfiguration
      Passed on as a value: Qt reads the C++ QOpcUaPkiConfiguration, which
      stays Python's own.
    """
    #  void QOpcUaGdsClientPrivate::setPkiConfiguration(const
    #      QOpcUaPkiConfiguration &pkiConfig)
    self.uglySide.call(
        'ritual_ZN22QOpcUaGdsClientPrivate19setPkiConfigurationERK22QOpcUaP'
        'kiConfiguration',
        self._valueOf(pkiConfig),
    )

  @overload(QOpcUaApplicationIdentity)
  def setApplicationIdentity(
      self,
      appIdentity: QOpcUaApplicationIdentity,
  ) -> None:
    """
    Calls Qt's 'void QOpcUaGdsClientPrivate::setApplicationIdentity(const
    QOpcUaApplicationIdentity &appIdentity)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagdsclientprivate.html#setApplicationIdentity

    Parameters
    ----------

    appIdentity : QOpcUaApplicationIdentity
      Passed on as a value: Qt reads the C++ QOpcUaApplicationIdentity, which
      stays Python's own.
    """
    #  void QOpcUaGdsClientPrivate::setApplicationIdentity(const
    #      QOpcUaApplicationIdentity &appIdentity)
    self.uglySide.call(
        'ritual_ZN22QOpcUaGdsClientPrivate22setApplicationIdentityERK25QOpc'
        'UaApplicationIdentity',
        self._valueOf(appIdentity),
    )

  @overload(QOpcUaApplicationRecordDataType)
  def setApplicationRecord(
      self,
      appIdentity: QOpcUaApplicationRecordDataType,
  ) -> None:
    """
    Calls Qt's 'void QOpcUaGdsClientPrivate::setApplicationRecord(const
    QOpcUaApplicationRecordDataType &appIdentity)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagdsclientprivate.html#setApplicationRecord

    Parameters
    ----------

    appIdentity : QOpcUaApplicationRecordDataType
      Passed on as a value: Qt reads the C++ QOpcUaApplicationRecordDataType,
      which stays Python's own.
    """
    #  void QOpcUaGdsClientPrivate::setApplicationRecord(const
    #      QOpcUaApplicationRecordDataType &appIdentity)
    self.uglySide.call(
        'ritual_ZN22QOpcUaGdsClientPrivate20setApplicationRecordERK31QOpcUa'
        'ApplicationRecordDataType',
        self._valueOf(appIdentity),
    )

  @overload(QOpcUaX509DistinguishedName, str)
  def setCertificateSigningRequestPresets(
      self,
      dn: QOpcUaX509DistinguishedName,
      dns: str,
  ) -> None:
    """
    Calls Qt's 'void
    QOpcUaGdsClientPrivate::setCertificateSigningRequestPresets(const
    QOpcUaX509DistinguishedName &dn, const QString &dns)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagdsclientprivate.html

    Parameters
    ----------

    dn : QOpcUaX509DistinguishedName
      Passed on as a value: Qt reads the C++ QOpcUaX509DistinguishedName,
      which stays Python's own.

    dns : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QOpcUaGdsClientPrivate::setCertificateSigningRequestPresets(const
    #      QOpcUaX509DistinguishedName &dn, const QString &dns)
    self.uglySide.call(
        'ritual_ZN22QOpcUaGdsClientPrivate35setCertificateSigningRequestPre'
        'setsERK27QOpcUaX509DistinguishedNameRK7QString',
        self._valueOf(dn), dns,
    )

  @overload(int)
  def setCertificateCheckInterval(self, timeout: int) -> None:
    """
    Calls Qt's 'void QOpcUaGdsClientPrivate::setCertificateCheckInterval(int
    timeout)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagdsclientprivate.html

    Parameters
    ----------

    timeout : int
      Passed on as it is.
    """
    #  void QOpcUaGdsClientPrivate::setCertificateCheckInterval(int timeout)
    self.uglySide.call(
        'ritual_ZN22QOpcUaGdsClientPrivate27setCertificateCheckIntervalEi',
        timeout,
    )

  @overload(int)
  def setTrustListUpdateInterval(self, interval: int) -> None:
    """
    Calls Qt's 'void QOpcUaGdsClientPrivate::setTrustListUpdateInterval(int
    interval)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagdsclientprivate.html

    Parameters
    ----------

    interval : int
      Passed on as it is.
    """
    #  void QOpcUaGdsClientPrivate::setTrustListUpdateInterval(int interval)
    self.uglySide.call(
        'ritual_ZN22QOpcUaGdsClientPrivate26setTrustListUpdateIntervalEi',
        interval,
    )

  @overload(QOpcUaGdsClient.Error)
  def setError(self, error: QOpcUaGdsClient.Error) -> None:
    """
    Calls Qt's 'void QOpcUaGdsClientPrivate::setError(QOpcUaGdsClient::Error
    a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagdsclientprivate.html#setError

    Parameters
    ----------

    error : QOpcUaGdsClient.Error
      Passed on as its number.
    """
    #  void QOpcUaGdsClientPrivate::setError(QOpcUaGdsClient::Error a0)
    self.uglySide.call(
        'ritual_ZN22QOpcUaGdsClientPrivate8setErrorEN15QOpcUaGdsClient5Erro'
        'rE',
        error.value,
    )

  @overload(QOpcUaGdsClient.State)
  def setState(self, state: QOpcUaGdsClient.State) -> None:
    """
    Calls Qt's 'void QOpcUaGdsClientPrivate::setState(QOpcUaGdsClient::State
    a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagdsclientprivate.html#setState

    Parameters
    ----------

    state : QOpcUaGdsClient.State
      Passed on as its number.
    """
    #  void QOpcUaGdsClientPrivate::setState(QOpcUaGdsClient::State a0)
    self.uglySide.call(
        'ritual_ZN22QOpcUaGdsClientPrivate8setStateEN15QOpcUaGdsClient5Stat'
        'eE',
        state.value,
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
    'QOpcUaGdsClientPrivate::QOpcUaGdsClientPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagdsclientprivate.html#QOpcUaGdsClientPrivate
    """
    #  QOpcUaGdsClientPrivate::QOpcUaGdsClientPrivate()
    self._noteCreation(QOpcUaGdsClientPrivate, lambda: Rituals.callFrom(
        'QtOpcUa', 'ritual_ZN22QOpcUaGdsClientPrivateC1Ev',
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

  def q_func(self) -> Optional[QOpcUaGdsClient]:
    """
    Calls Qt's 'QOpcUaGdsClient *QOpcUaGdsClientPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qopcuagdsclientprivate.html#q_func

    Returns
    -------

    Optional[QOpcUaGdsClient]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QOpcUaGdsClient *QOpcUaGdsClientPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN22QOpcUaGdsClientPrivate6q_funcEv',
    )
    return QOpcUaGdsClient._cuteAt(address)

  def initializePrivateConnections(self) -> None:
    """
    Calls Qt's 'void QOpcUaGdsClientPrivate::initializePrivateConnections()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagdsclientprivate.html
    """
    #  void QOpcUaGdsClientPrivate::initializePrivateConnections()
    self.uglySide.call(
        'ritual_ZN22QOpcUaGdsClientPrivate28initializePrivateConnectionsEv',
    )

  def resolveMethodNodes(self) -> None:
    """
    Calls Qt's 'void QOpcUaGdsClientPrivate::resolveMethodNodes()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagdsclientprivate.html#resolveMethodNodes
    """
    #  void QOpcUaGdsClientPrivate::resolveMethodNodes()
    self.uglySide.call(
        'ritual_ZN22QOpcUaGdsClientPrivate18resolveMethodNodesEv',
    )

  def registrationDone(self) -> None:
    """
    Calls Qt's 'void QOpcUaGdsClientPrivate::registrationDone()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagdsclientprivate.html#registrationDone
    """
    #  void QOpcUaGdsClientPrivate::registrationDone()
    self.uglySide.call(
        'ritual_ZN22QOpcUaGdsClientPrivate16registrationDoneEv',
    )

  @staticmethod
  def _q_certificateCheckTimeout(*__, **_) -> Never:
    """
    Qt's 'void QOpcUaGdsClientPrivate::_q_certificateCheckTimeout()': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier 'QT_OPCUA_GDSCLIENT'.
    """
    raise NotImplementedError(
        "'QOpcUaGdsClientPrivate._q_certificateCheckTimeout' has no cute "
        "function yet. Qt's 'void "
        "QOpcUaGdsClientPrivate::_q_certificateCheckTimeout()': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'QT_OPCUA_GDSCLIENT'.")

  @staticmethod
  def _q_handleDirectoryNodeMethodCallFinished(*__, **_) -> Never:
    """
    Qt's 'void
    QOpcUaGdsClientPrivate::_q_handleDirectoryNodeMethodCallFinished(QString
    methodNodeId, QVariant result, QOpcUa::UaStatusCode statusCode)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier 'QT_OPCUA_GDSCLIENT'.
    """
    raise NotImplementedError(
        "'QOpcUaGdsClientPrivate._q_handleDirectoryNodeMethodCallFinished' "
        "has no cute function yet. Qt's 'void "
        "QOpcUaGdsClientPrivate::_q_handleDirectoryNodeMethodCallFinished(QS"
        "tring methodNodeId, QVariant result, QOpcUa::UaStatusCode "
        "statusCode)': Qt's library has no name for it, and its code in "
        "Qt's source does not compile apart from its file: use of "
        "undeclared identifier 'QT_OPCUA_GDSCLIENT'.")

  @staticmethod
  def _q_handleResolveBrowsePathFinished(*__, **_) -> Never:
    """
    Qt's 'void QOpcUaGdsClientPrivate::_q_handleResolveBrowsePathFinished(
    QList<QOpcUaBrowsePathTarget> targets, QList<QOpcUaRelativePathElement>
    path, QOpcUa::UaStatusCode statusCode)': Qt's library has no name for it,
    and its code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'QT_OPCUA_GDSCLIENT'.
    """
    raise NotImplementedError(
        "'QOpcUaGdsClientPrivate._q_handleResolveBrowsePathFinished' has no "
        "cute function yet. Qt's 'void "
        "QOpcUaGdsClientPrivate::_q_handleResolveBrowsePathFinished(QList<QO"
        "pcUaBrowsePathTarget> targets, QList<QOpcUaRelativePathElement> "
        "path, QOpcUa::UaStatusCode statusCode)': Qt's library has no name "
        "for it, and its code in Qt's source does not compile apart from "
        "its file: use of undeclared identifier 'QT_OPCUA_GDSCLIENT'.")

  @staticmethod
  def _q_updateTrustList(*__, **_) -> Never:
    """
    Qt's 'void QOpcUaGdsClientPrivate::_q_updateTrustList()': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: use of undeclared identifier 'QT_OPCUA_GDSCLIENT'.
    """
    raise NotImplementedError(
        "'QOpcUaGdsClientPrivate._q_updateTrustList' has no cute function "
        "yet. Qt's 'void QOpcUaGdsClientPrivate::_q_updateTrustList()': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: use of undeclared identifier "
        "'QT_OPCUA_GDSCLIENT'.")

  @staticmethod
  def findRegisteredApplication(*__, **_) -> Never:
    """
    Qt's 'void QOpcUaGdsClientPrivate::findRegisteredApplication()': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier 'QT_OPCUA_GDSCLIENT'.
    """
    raise NotImplementedError(
        "'QOpcUaGdsClientPrivate.findRegisteredApplication' has no cute "
        "function yet. Qt's 'void "
        "QOpcUaGdsClientPrivate::findRegisteredApplication()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier "
        "'QT_OPCUA_GDSCLIENT'.")

  @staticmethod
  def finishCertificateRequest(*__, **_) -> Never:
    """
    Qt's 'void QOpcUaGdsClientPrivate::finishCertificateRequest()': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier 'QT_OPCUA_GDSCLIENT'.
    """
    raise NotImplementedError(
        "'QOpcUaGdsClientPrivate.finishCertificateRequest' has no cute "
        "function yet. Qt's 'void "
        "QOpcUaGdsClientPrivate::finishCertificateRequest()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier "
        "'QT_OPCUA_GDSCLIENT'.")

  @staticmethod
  def getApplication(*__, **_) -> Never:
    """
    Qt's 'void QOpcUaGdsClientPrivate::getApplication()': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'QT_OPCUA_GDSCLIENT'.
    """
    raise NotImplementedError(
        "'QOpcUaGdsClientPrivate.getApplication' has no cute function yet. "
        "Qt's 'void QOpcUaGdsClientPrivate::getApplication()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier "
        "'QT_OPCUA_GDSCLIENT'.")

  @staticmethod
  def getCertificateGroups(*__, **_) -> Never:
    """
    Qt's 'void QOpcUaGdsClientPrivate::getCertificateGroups()': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: use of undeclared identifier 'QT_OPCUA_GDSCLIENT'.
    """
    raise NotImplementedError(
        "'QOpcUaGdsClientPrivate.getCertificateGroups' has no cute function "
        "yet. Qt's 'void QOpcUaGdsClientPrivate::getCertificateGroups()': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: use of undeclared identifier "
        "'QT_OPCUA_GDSCLIENT'.")

  @staticmethod
  def getCertificateStatus(*__, **_) -> Never:
    """
    Qt's 'void QOpcUaGdsClientPrivate::getCertificateStatus()': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: use of undeclared identifier 'QT_OPCUA_GDSCLIENT'.
    """
    raise NotImplementedError(
        "'QOpcUaGdsClientPrivate.getCertificateStatus' has no cute function "
        "yet. Qt's 'void QOpcUaGdsClientPrivate::getCertificateStatus()': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: use of undeclared identifier "
        "'QT_OPCUA_GDSCLIENT'.")

  @staticmethod
  def getCertificateTypes(*__, **_) -> Never:
    """
    Qt's 'void QOpcUaGdsClientPrivate::getCertificateTypes()': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: use of undeclared identifier 'QT_OPCUA_GDSCLIENT'.
    """
    raise NotImplementedError(
        "'QOpcUaGdsClientPrivate.getCertificateTypes' has no cute function "
        "yet. Qt's 'void QOpcUaGdsClientPrivate::getCertificateTypes()': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: use of undeclared identifier "
        "'QT_OPCUA_GDSCLIENT'.")

  @staticmethod
  def handleFindApplicationsFinished(*__, **_) -> Never:
    """
    Qt's 'void QOpcUaGdsClientPrivate::handleFindApplicationsFinished(const
    QVariant &result, QOpcUa::UaStatusCode statusCode)': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'QT_OPCUA_GDSCLIENT'.
    """
    raise NotImplementedError(
        "'QOpcUaGdsClientPrivate.handleFindApplicationsFinished' has no "
        "cute function yet. Qt's 'void "
        "QOpcUaGdsClientPrivate::handleFindApplicationsFinished(const "
        "QVariant &result, QOpcUa::UaStatusCode statusCode)': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier "
        "'QT_OPCUA_GDSCLIENT'.")

  @staticmethod
  def handleFinishRequestFinished(*__, **_) -> Never:
    """
    Qt's 'void QOpcUaGdsClientPrivate::handleFinishRequestFinished(const
    QVariant &result, QOpcUa::UaStatusCode statusCode)': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'QT_OPCUA_GDSCLIENT'.
    """
    raise NotImplementedError(
        "'QOpcUaGdsClientPrivate.handleFinishRequestFinished' has no cute "
        "function yet. Qt's 'void "
        "QOpcUaGdsClientPrivate::handleFinishRequestFinished(const QVariant "
        "&result, QOpcUa::UaStatusCode statusCode)': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier 'QT_OPCUA_GDSCLIENT'.")

  @staticmethod
  def handleGetApplicationFinished(*__, **_) -> Never:
    """
    Qt's 'void QOpcUaGdsClientPrivate::handleGetApplicationFinished(const
    QVariant &result, QOpcUa::UaStatusCode statusCode)': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'QT_OPCUA_GDSCLIENT'.
    """
    raise NotImplementedError(
        "'QOpcUaGdsClientPrivate.handleGetApplicationFinished' has no cute "
        "function yet. Qt's 'void "
        "QOpcUaGdsClientPrivate::handleGetApplicationFinished(const "
        "QVariant &result, QOpcUa::UaStatusCode statusCode)': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier "
        "'QT_OPCUA_GDSCLIENT'.")

  @staticmethod
  def handleGetCertificateGroupsFinished(*__, **_) -> Never:
    """
    Qt's 'void
    QOpcUaGdsClientPrivate::handleGetCertificateGroupsFinished(const QVariant
    &result, QOpcUa::UaStatusCode statusCode)': Qt's library has no name for
    it, and its code in Qt's source does not compile apart from its file: use
    of undeclared identifier 'QT_OPCUA_GDSCLIENT'.
    """
    raise NotImplementedError(
        "'QOpcUaGdsClientPrivate.handleGetCertificateGroupsFinished' has no "
        "cute function yet. Qt's 'void "
        "QOpcUaGdsClientPrivate::handleGetCertificateGroupsFinished(const "
        "QVariant &result, QOpcUa::UaStatusCode statusCode)': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier "
        "'QT_OPCUA_GDSCLIENT'.")

  @staticmethod
  def handleGetCertificateStatusFinished(*__, **_) -> Never:
    """
    Qt's 'void
    QOpcUaGdsClientPrivate::handleGetCertificateStatusFinished(const QVariant
    &result, QOpcUa::UaStatusCode statusCode)': Qt's library has no name for
    it, and its code in Qt's source does not compile apart from its file: use
    of undeclared identifier 'QT_OPCUA_GDSCLIENT'.
    """
    raise NotImplementedError(
        "'QOpcUaGdsClientPrivate.handleGetCertificateStatusFinished' has no "
        "cute function yet. Qt's 'void "
        "QOpcUaGdsClientPrivate::handleGetCertificateStatusFinished(const "
        "QVariant &result, QOpcUa::UaStatusCode statusCode)': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier "
        "'QT_OPCUA_GDSCLIENT'.")

  @staticmethod
  def handleGetTrustListFinished(*__, **_) -> Never:
    """
    Qt's 'void QOpcUaGdsClientPrivate::handleGetTrustListFinished(const
    QVariant &result, QOpcUa::UaStatusCode statusCode)': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'QT_OPCUA_GDSCLIENT'.
    """
    raise NotImplementedError(
        "'QOpcUaGdsClientPrivate.handleGetTrustListFinished' has no cute "
        "function yet. Qt's 'void "
        "QOpcUaGdsClientPrivate::handleGetTrustListFinished(const QVariant "
        "&result, QOpcUa::UaStatusCode statusCode)': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier 'QT_OPCUA_GDSCLIENT'.")

  @staticmethod
  def handleRegisterApplicationFinished(*__, **_) -> Never:
    """
    Qt's 'void
    QOpcUaGdsClientPrivate::handleRegisterApplicationFinished(const QVariant
    &result, QOpcUa::UaStatusCode statusCode)': Qt's library has no name for
    it, and its code in Qt's source does not compile apart from its file: use
    of undeclared identifier 'QT_OPCUA_GDSCLIENT'.
    """
    raise NotImplementedError(
        "'QOpcUaGdsClientPrivate.handleRegisterApplicationFinished' has no "
        "cute function yet. Qt's 'void "
        "QOpcUaGdsClientPrivate::handleRegisterApplicationFinished(const "
        "QVariant &result, QOpcUa::UaStatusCode statusCode)': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier "
        "'QT_OPCUA_GDSCLIENT'.")

  @staticmethod
  def handleStartSigningRequestFinished(*__, **_) -> Never:
    """
    Qt's 'void
    QOpcUaGdsClientPrivate::handleStartSigningRequestFinished(const QVariant
    &result, QOpcUa::UaStatusCode statusCode)': Qt's library has no name for
    it, and its code in Qt's source does not compile apart from its file: use
    of undeclared identifier 'QT_OPCUA_GDSCLIENT'.
    """
    raise NotImplementedError(
        "'QOpcUaGdsClientPrivate.handleStartSigningRequestFinished' has no "
        "cute function yet. Qt's 'void "
        "QOpcUaGdsClientPrivate::handleStartSigningRequestFinished(const "
        "QVariant &result, QOpcUa::UaStatusCode statusCode)': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier "
        "'QT_OPCUA_GDSCLIENT'.")

  @staticmethod
  def handleUnregisterApplicationFinished(*__, **_) -> Never:
    """
    Qt's 'void
    QOpcUaGdsClientPrivate::handleUnregisterApplicationFinished(const
    QVariant &result, QOpcUa::UaStatusCode statusCode)': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'QT_OPCUA_GDSCLIENT'.
    """
    raise NotImplementedError(
        "'QOpcUaGdsClientPrivate.handleUnregisterApplicationFinished' has "
        "no cute function yet. Qt's 'void "
        "QOpcUaGdsClientPrivate::handleUnregisterApplicationFinished(const "
        "QVariant &result, QOpcUa::UaStatusCode statusCode)': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier "
        "'QT_OPCUA_GDSCLIENT'.")

  @staticmethod
  def registerApplication(*__, **_) -> Never:
    """
    Qt's 'void QOpcUaGdsClientPrivate::registerApplication()': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: use of undeclared identifier 'QT_OPCUA_GDSCLIENT'.
    """
    raise NotImplementedError(
        "'QOpcUaGdsClientPrivate.registerApplication' has no cute function "
        "yet. Qt's 'void QOpcUaGdsClientPrivate::registerApplication()': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: use of undeclared identifier "
        "'QT_OPCUA_GDSCLIENT'.")

  @staticmethod
  def resolveCertificateTypes(*__, **_) -> Never:
    """
    Qt's 'void QOpcUaGdsClientPrivate::resolveCertificateTypes()': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier 'QT_OPCUA_GDSCLIENT'.
    """
    raise NotImplementedError(
        "'QOpcUaGdsClientPrivate.resolveCertificateTypes' has no cute "
        "function yet. Qt's 'void "
        "QOpcUaGdsClientPrivate::resolveCertificateTypes()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier "
        "'QT_OPCUA_GDSCLIENT'.")

  @staticmethod
  def resolveDirectoryNode(*__, **_) -> Never:
    """
    Qt's 'void QOpcUaGdsClientPrivate::resolveDirectoryNode()': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: use of undeclared identifier 'QT_OPCUA_GDSCLIENT'.
    """
    raise NotImplementedError(
        "'QOpcUaGdsClientPrivate.resolveDirectoryNode' has no cute function "
        "yet. Qt's 'void QOpcUaGdsClientPrivate::resolveDirectoryNode()': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: use of undeclared identifier "
        "'QT_OPCUA_GDSCLIENT'.")

  @staticmethod
  def restartWithCredentials(*__, **_) -> Never:
    """
    Qt's 'void QOpcUaGdsClientPrivate::restartWithCredentials()': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier 'QT_OPCUA_GDSCLIENT'.
    """
    raise NotImplementedError(
        "'QOpcUaGdsClientPrivate.restartWithCredentials' has no cute "
        "function yet. Qt's 'void "
        "QOpcUaGdsClientPrivate::restartWithCredentials()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier "
        "'QT_OPCUA_GDSCLIENT'.")

  @staticmethod
  def start(*__, **_) -> Never:
    """
    Qt's 'void QOpcUaGdsClientPrivate::start()': Qt's library has no name for
    it, and its code in Qt's source does not compile apart from its file: use
    of undeclared identifier 'QT_OPCUA_GDSCLIENT'.
    """
    raise NotImplementedError(
        "'QOpcUaGdsClientPrivate.start' has no cute function yet. Qt's "
        "'void QOpcUaGdsClientPrivate::start()': Qt's library has no name "
        "for it, and its code in Qt's source does not compile apart from "
        "its file: use of undeclared identifier 'QT_OPCUA_GDSCLIENT'.")

  @staticmethod
  def startCertificateRequest(*__, **_) -> Never:
    """
    Qt's 'void QOpcUaGdsClientPrivate::startCertificateRequest()': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier 'QT_OPCUA_GDSCLIENT'.
    """
    raise NotImplementedError(
        "'QOpcUaGdsClientPrivate.startCertificateRequest' has no cute "
        "function yet. Qt's 'void "
        "QOpcUaGdsClientPrivate::startCertificateRequest()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier "
        "'QT_OPCUA_GDSCLIENT'.")

  @staticmethod
  def unregisterApplication(*__, **_) -> Never:
    """
    Qt's 'void QOpcUaGdsClientPrivate::unregisterApplication()': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: use of undeclared identifier 'QT_OPCUA_GDSCLIENT'.
    """
    raise NotImplementedError(
        "'QOpcUaGdsClientPrivate.unregisterApplication' has no cute "
        "function yet. Qt's 'void "
        "QOpcUaGdsClientPrivate::unregisterApplication()': Qt's library has "
        "no name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier 'QT_OPCUA_GDSCLIENT'.")
