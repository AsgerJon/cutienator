"""
QRemoteObjectNodePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectnode_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QRemoteObjectNodePrivate to be private: it declares the class in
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
from ..QtCore import QHash, QList, QObjectPrivate, QSet
from . import QRemoteObjectNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QMetaObject, QObject
  from . import QRemoteObjectReplica, QRemoteObjectSourceLocationInfo
  from . import QReplicaImplementationInterface, QtROClientIoDevice
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QMetaObject = WAIT['QMetaObject']
  QObject = WAIT['QObject']
  QRemoteObjectReplica = WAIT['QRemoteObjectReplica']
  QtROClientIoDevice = WAIT['QtROClientIoDevice']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRemoteObjectNodePrivate(QObjectPrivate):
  """
  The cute side of Qt's QRemoteObjectNodePrivate: a plain Python object
  standing in front of one C++ QRemoteObjectNodePrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QRemoteObjectNodePrivate
  is built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QRemoteObjectNodePrivate that has a ritual and that
  Python can call so far, 8 names in all: 'remoteObjectAddresses',
  'setLastError', 'connectReplica', 'hasInstance', 'onShouldReconnect',
  'handleNewAcquire', 'checkSignatures', 'q_func'. None can be made from
  Python: one comes out of a function of another class that gives one back.
  The data members of Qt's QRemoteObjectNodePrivate that Python can read are
  attributes, 13 in all: 'registryAddress', 'pendingReconnect',
  'requestedUrls', 'registry', 'retryInterval', 'lastError', 'rxName',
  'rxObjects', 'rxArgs', 'rxValue', 'persistedStore', 'm_heartbeatInterval',
  'dynamicTypeManager'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRemoteObjectNodePrivate::~QRemoteObjectNodePrivate()': the
    destructor: Python never removes a C++ QRemoteObjectNodePrivate.
  - Qt's 'void QRemoteObjectNodePrivate::onRemoteObjectSourceRemoved(const
    QRemoteObjectSourceLocation &entry)': names
    'QRemoteObjectSourceLocation', which has no cute class yet.
  - Qt's 'const QRemoteObjectNode *QRemoteObjectNodePrivate::q_func() const':
    takes in Python what 'QRemoteObjectNode
    *QRemoteObjectNodePrivate::q_func()' takes.

  What has no ritual
  ------------------

  14 of the 25 functions Qt declares: 7 leans on 'QRemoteObjectNodePrivate; 3
  leans on 'qRegisterNormalizedMetaType_QRemoteObjectPackets__QRO_(QByteArray
  const&)', which Qt's source does not mark for use from outside Qt and has
  no code for that could be taken; 2 Qt's library has no name for it, and its
  code in Qt's source does not compile apart from its file; 2 leans on
  'QRemoteObjectPackets.

  What to expect
  --------------

  - The C++ QRemoteObjectNodePrivate is created at the first use, not by
    'QRemoteObjectNodePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QRemoteObjectNodePrivate.
  - Each name of Qt's QRemoteObjectNodePrivate that has no cute function yet,
    '__init__', 'handlePointerToQObjectProperties',
    'handlePointerToQObjectProperty', 'handleReplicaConnection',
    'initConnection', 'initialize', 'onClientRead', 'onRegistryInitialized',
    'onRemoteObjectSourceAdded', 'onRemoteObjectSourceRemoved',
    'openConnectionIfNeeded', 'setRegistry', 'setRegistryUrlNodeImpl',
    'setReplicaImplementation', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QRemoteObjectNodePrivate, each a class in
  #  here as in C++.

  class SourceInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QRemoteObjectNodePrivate::SourceInfo: a plain
    Python object standing in front of one C++
    QRemoteObjectNodePrivate::SourceInfo.

    C++ hands a QRemoteObjectNodePrivate::SourceInfo around as a copy, so
    every C++ QRemoteObjectNodePrivate::SourceInfo behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QRemoteObjectNodePrivate::SourceInfo yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QRemoteObjectNodePrivate::SourceInfo that Python can read are attributes,
    3 in all: 'device', 'typeName', 'objectSignature'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QRemoteObjectNodePrivate::SourceInfo::~SourceInfo()': the
      destructor: Python removes its C++ QRemoteObjectNodePrivate::SourceInfo
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QRemoteObjectNodePrivate::SourceInfo is created at the first
      use, not by 'QRemoteObjectNodePrivate::SourceInfo(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QRemoteObjectNodePrivate::SourceInfo back gives a
      copy the ritual made for Python, in a new cute
      QRemoteObjectNodePrivate::SourceInfo.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QRemoteObjectNodePrivate::SourceInfo'

    #  Qt's '~QRemoteObjectNodePrivate::SourceInfo()'. Naming it makes this a
    #  value class: Python owns every C++
    #  QRemoteObjectNodePrivate::SourceInfo behind a cute one, and removes it
    #  by this ritual.
    __delete_ritual__ = 'ritual_ZN24QRemoteObjectNodePrivate10SourceInfoD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QRemoteObjectNodePrivate::SourceInfo, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    device = Field()
    typeName = Field()
    objectSignature = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @device.GET
    def _getDevice(self) -> Optional[QtROIoDeviceBase]:
      """
      Reads Qt's data member 'QtROIoDeviceBase *
      QRemoteObjectNodePrivate::SourceInfo::device'.
      """
      #  reads the data member QtROIoDeviceBase *
      #      QRemoteObjectNodePrivate::SourceInfo::device
      address = self.uglySide.call(
          'ritual_get_24QRemoteObjectNodePrivate10SourceInfo6device',
      )
      from . import QtROIoDeviceBase
      return QtROIoDeviceBase._cuteAt(address)

    @typeName.GET
    def _getTypeName(self) -> str:
      """
      Reads Qt's data member 'QString
      QRemoteObjectNodePrivate::SourceInfo::typeName'.
      """
      #  reads the data member QString
      #      QRemoteObjectNodePrivate::SourceInfo::typeName
      return self.uglySide.call(
          'ritual_get_24QRemoteObjectNodePrivate10SourceInfo8typeName',
      )

    @objectSignature.GET
    def _getObjectSignature(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QRemoteObjectNodePrivate::SourceInfo::objectSignature' in place: what
      it gives stands for the member itself, and a change made through it
      changes this QRemoteObjectNodePrivate::SourceInfo. It keeps this object
      alive while it is held.
      """
      #  reads the data member QByteArray
      #      QRemoteObjectNodePrivate::SourceInfo::objectSignature
      address = self.uglySide.call(
          'ritual_get_24QRemoteObjectNodePrivate10SourceInfo15objectSignatu'
          're',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @device.SET
    def _setDevice(self, value: QtROIoDeviceBase) -> None:
      """
      Writes Qt's data member 'QtROIoDeviceBase *
      QRemoteObjectNodePrivate::SourceInfo::device'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QtROIoDeviceBase
      if not isinstance(value, (QtROIoDeviceBase, NoneType)):
        raise TypeException('device', value, QtROIoDeviceBase, NoneType)
      #  writes the data member QtROIoDeviceBase *
      #      QRemoteObjectNodePrivate::SourceInfo::device
      self.uglySide.call(
          'ritual_set_24QRemoteObjectNodePrivate10SourceInfo6device',
          self._addressOf(value),
      )

    @typeName.SET
    def _setTypeName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QRemoteObjectNodePrivate::SourceInfo::typeName'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('typeName', value, str)
      #  writes the data member QString
      #      QRemoteObjectNodePrivate::SourceInfo::typeName
      self.uglySide.call(
          'ritual_set_24QRemoteObjectNodePrivate10SourceInfo8typeName',
          value,
      )

    @objectSignature.SET
    def _setObjectSignature(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QRemoteObjectNodePrivate::SourceInfo::objectSignature'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('objectSignature', value, QByteArray)
      #  writes the data member QByteArray
      #      QRemoteObjectNodePrivate::SourceInfo::objectSignature
      self.uglySide.call(
          'ritual_set_24QRemoteObjectNodePrivate10SourceInfo15objectSignatu'
          're',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> SourceInfo:
      """
      Gives a new QRemoteObjectNodePrivate::SourceInfo made by Qt's copy
      constructor: a C++ QRemoteObjectNodePrivate::SourceInfo of its own,
      which Python owns, holding what this one holds.
      """
      return QRemoteObjectNodePrivate.SourceInfo(self)

    def __deepcopy__(self, memo: dict) -> SourceInfo:
      """As '__copy__': C++ copies a QRemoteObjectNodePrivate::SourceInfo whole."""
      return QRemoteObjectNodePrivate.SourceInfo(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QRemoteObjectNodePrivate::SourceInfo::SourceInfo()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qremoteobjectnodeprivate-sourceinfo.html
      """
      #  QRemoteObjectNodePrivate::SourceInfo::SourceInfo()
      self._noteCreation(
          QRemoteObjectNodePrivate.SourceInfo, lambda: Rituals.callFrom(
              'QtRemoteObjects',
              'ritual_ZN24QRemoteObjectNodePrivate10SourceInfoC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QRemoteObjectNodePrivate.SourceInfo) -> None:
      """
      Notes what was given, for Qt's
      'QRemoteObjectNodePrivate::SourceInfo::SourceInfo(const
      QRemoteObjectNodePrivate::SourceInfo &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qremoteobjectnodeprivate-sourceinfo.html

      Parameters
      ----------

      other : QRemoteObjectNodePrivate.SourceInfo
        Passed on as a value: Qt reads the C++
        QRemoteObjectNodePrivate::SourceInfo, which stays Python's own.
      """
      #  QRemoteObjectNodePrivate::SourceInfo::SourceInfo(const
      #      QRemoteObjectNodePrivate::SourceInfo &other)
      self._noteCreation(
          QRemoteObjectNodePrivate.SourceInfo, lambda: Rituals.callFrom(
              'QtRemoteObjects',
              'ritual_ZN24QRemoteObjectNodePrivate10SourceInfoC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRemoteObjectNodePrivate'

  #  A C++ QRemoteObjectNodePrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QRemoteObjectNodePrivate'

  #  The functions Qt calls itself that QRemoteObjectNodePrivate is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'remoteObjectAddresses': (
          ('_ZNK24QRemoteObjectNodePrivate21remoteObjectAddressesEv',
           ('address', 'map',
            'QHash|text|QtRemoteObjects:QRemoteObjectSourceLocationInfo'),
           ()),
      ),
      'handleNewAcquire': (
          ('_ZN24QRemoteObjectNodePrivate16handleNewAcquireEPK11QMetaObject'
           'P20QRemoteObjectReplicaRK7QString',
           ('address', 'address',
            'QtRemoteObjects:QReplicaImplementationInterface'),
           (
               ('address', 'address', 'QtCore:QMetaObject'),
               ('address', 'address',
                'QtRemoteObjects:QRemoteObjectReplica'),
               ('address', 'text', ''),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRemoteObjectNodePrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  registryAddress = Field()
  pendingReconnect = Field()
  requestedUrls = Field()
  registry = Field()
  retryInterval = Field()
  lastError = Field()
  rxName = Field()
  rxObjects = Field()
  rxArgs = Field()
  rxValue = Field()
  persistedStore = Field()
  m_heartbeatInterval = Field()
  dynamicTypeManager = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @registryAddress.GET
  def _getRegistryAddress(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QRemoteObjectNodePrivate::registryAddress'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QRemoteObjectNodePrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QUrl QRemoteObjectNodePrivate::registryAddress
    address = self.uglySide.call(
        'ritual_get_24QRemoteObjectNodePrivate15registryAddress',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @pendingReconnect.GET
  def _getPendingReconnect(self) -> QSet[QtROClientIoDevice]:
    """
    Reads Qt's data member 'QSet<QtROClientIoDevice *>
    QRemoteObjectNodePrivate::pendingReconnect' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QRemoteObjectNodePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<QtROClientIoDevice *>
    #      QRemoteObjectNodePrivate::pendingReconnect
    address = self.uglySide.call(
        'ritual_get_24QRemoteObjectNodePrivate16pendingReconnect',
    )
    from . import QtROClientIoDevice
    return QSet[QtROClientIoDevice]._cuteInside(address, self)

  @requestedUrls.GET
  def _getRequestedUrls(self) -> QSet[QUrl]:
    """
    Reads Qt's data member 'QSet<QUrl>
    QRemoteObjectNodePrivate::requestedUrls' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QRemoteObjectNodePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<QUrl>
    #      QRemoteObjectNodePrivate::requestedUrls
    address = self.uglySide.call(
        'ritual_get_24QRemoteObjectNodePrivate13requestedUrls',
    )
    from ..QtCore import QUrl
    return QSet[QUrl]._cuteInside(address, self)

  @registry.GET
  def _getRegistry(self) -> Optional[QRemoteObjectRegistry]:
    """
    Reads Qt's data member 'QRemoteObjectRegistry *
    QRemoteObjectNodePrivate::registry'.
    """
    #  reads the data member QRemoteObjectRegistry *
    #      QRemoteObjectNodePrivate::registry
    address = self.uglySide.call(
        'ritual_get_24QRemoteObjectNodePrivate8registry',
    )
    from . import QRemoteObjectRegistry
    return QRemoteObjectRegistry._cuteAt(address)

  @retryInterval.GET
  def _getRetryInterval(self) -> int:
    """
    Reads Qt's data member 'int QRemoteObjectNodePrivate::retryInterval'.
    """
    #  reads the data member int QRemoteObjectNodePrivate::retryInterval
    return self.uglySide.call(
        'ritual_get_24QRemoteObjectNodePrivate13retryInterval',
    )

  @lastError.GET
  def _getLastError(self) -> QRemoteObjectNode.ErrorCode:
    """
    Reads Qt's data member 'QRemoteObjectNode::ErrorCode
    QRemoteObjectNodePrivate::lastError'.
    """
    #  reads the data member QRemoteObjectNode::ErrorCode
    #      QRemoteObjectNodePrivate::lastError
    return QRemoteObjectNode.ErrorCode(self.uglySide.call(
        'ritual_get_24QRemoteObjectNodePrivate9lastError',
    ))

  @rxName.GET
  def _getRxName(self) -> str:
    """
    Reads Qt's data member 'QString QRemoteObjectNodePrivate::rxName'.
    """
    #  reads the data member QString QRemoteObjectNodePrivate::rxName
    return self.uglySide.call('ritual_get_24QRemoteObjectNodePrivate6rxName')

  @rxObjects.GET
  def _getRxObjects(self) -> QList[QRemoteObjectPackets.ObjectInfo]:
    """
    Reads Qt's data member 'QRemoteObjectPackets::ObjectInfoList
    QRemoteObjectNodePrivate::rxObjects' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QRemoteObjectNodePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QRemoteObjectPackets::ObjectInfoList
    #      QRemoteObjectNodePrivate::rxObjects
    address = self.uglySide.call(
        'ritual_get_24QRemoteObjectNodePrivate9rxObjects',
    )
    return QList[QRemoteObjectPackets.ObjectInfo]._cuteInside(address, self)

  @rxArgs.GET
  def _getRxArgs(self) -> QList[QVariant]:
    """
    Reads Qt's data member 'QVariantList QRemoteObjectNodePrivate::rxArgs' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QRemoteObjectNodePrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVariantList QRemoteObjectNodePrivate::rxArgs
    address = self.uglySide.call(
        'ritual_get_24QRemoteObjectNodePrivate6rxArgs',
    )
    from ..QtCore import QVariant
    return QList[QVariant]._cuteInside(address, self)

  @rxValue.GET
  def _getRxValue(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant QRemoteObjectNodePrivate::rxValue' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QRemoteObjectNodePrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVariant QRemoteObjectNodePrivate::rxValue
    address = self.uglySide.call(
        'ritual_get_24QRemoteObjectNodePrivate7rxValue',
    )
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  @persistedStore.GET
  def _getPersistedStore(
      self,
  ) -> Optional[QRemoteObjectAbstractPersistedStore]:
    """
    Reads Qt's data member 'QRemoteObjectAbstractPersistedStore *
    QRemoteObjectNodePrivate::persistedStore'.
    """
    #  reads the data member QRemoteObjectAbstractPersistedStore *
    #      QRemoteObjectNodePrivate::persistedStore
    address = self.uglySide.call(
        'ritual_get_24QRemoteObjectNodePrivate14persistedStore',
    )
    from . import QRemoteObjectAbstractPersistedStore
    return QRemoteObjectAbstractPersistedStore._cuteAt(address)

  @m_heartbeatInterval.GET
  def _getM_heartbeatInterval(self) -> int:
    """
    Reads Qt's data member 'int
    QRemoteObjectNodePrivate::m_heartbeatInterval'.
    """
    #  reads the data member int
    #      QRemoteObjectNodePrivate::m_heartbeatInterval
    return self.uglySide.call(
        'ritual_get_24QRemoteObjectNodePrivate19m_heartbeatInterval',
    )

  @dynamicTypeManager.GET
  def _getDynamicTypeManager(self) -> QRemoteObjectMetaObjectManager:
    """
    Reads Qt's data member 'QRemoteObjectMetaObjectManager
    QRemoteObjectNodePrivate::dynamicTypeManager' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QRemoteObjectNodePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QRemoteObjectMetaObjectManager
    #      QRemoteObjectNodePrivate::dynamicTypeManager
    address = self.uglySide.call(
        'ritual_get_24QRemoteObjectNodePrivate18dynamicTypeManager',
    )
    from . import QRemoteObjectMetaObjectManager
    return QRemoteObjectMetaObjectManager._cuteInside(address, self)

  def remoteObjectAddresses(
      self,
  ) -> QHash[str, QRemoteObjectSourceLocationInfo]:
    """
    Calls Qt's 'QRemoteObjectSourceLocations
    QRemoteObjectNodePrivate::remoteObjectAddresses() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectnodeprivate.html

    Returns
    -------

    QHash[str, QRemoteObjectSourceLocationInfo]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  QRemoteObjectSourceLocations
    #      QRemoteObjectNodePrivate::remoteObjectAddresses() const
    ritual = 'ritual_ZNK24QRemoteObjectNodePrivate21remoteObjectAddressesEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK24QRemoteObjectNodePrivate21remoteObjectAddressesE'
          'v')
    address = self.uglySide.call(ritual)
    from . import QRemoteObjectSourceLocationInfo
    return QHash[str, QRemoteObjectSourceLocationInfo]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @registryAddress.SET
  def _setRegistryAddress(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QRemoteObjectNodePrivate::registryAddress'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('registryAddress', value, QUrl)
    #  writes the data member QUrl QRemoteObjectNodePrivate::registryAddress
    self.uglySide.call(
        'ritual_set_24QRemoteObjectNodePrivate15registryAddress',
        self._valueOf(value),
    )

  @pendingReconnect.SET
  def _setPendingReconnect(self, value: QSet[QtROClientIoDevice]) -> None:
    """
    Writes Qt's data member 'QSet<QtROClientIoDevice *>
    QRemoteObjectNodePrivate::pendingReconnect'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QtROClientIoDevice
    if isinstance(value, (list, tuple)):
      value = QSet[QtROClientIoDevice](value)
    if not isinstance(value, QSet[QtROClientIoDevice]):
      raise TypeException(
          'pendingReconnect', value, QSet[QtROClientIoDevice])
    #  writes the data member QSet<QtROClientIoDevice *>
    #      QRemoteObjectNodePrivate::pendingReconnect
    self.uglySide.call(
        'ritual_set_24QRemoteObjectNodePrivate16pendingReconnect',
        self._valueOf(value),
    )

  @requestedUrls.SET
  def _setRequestedUrls(self, value: QSet[QUrl]) -> None:
    """
    Writes Qt's data member 'QSet<QUrl>
    QRemoteObjectNodePrivate::requestedUrls'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if isinstance(value, (list, tuple)):
      value = QSet[QUrl](value)
    if not isinstance(value, QSet[QUrl]):
      raise TypeException('requestedUrls', value, QSet[QUrl])
    #  writes the data member QSet<QUrl>
    #      QRemoteObjectNodePrivate::requestedUrls
    self.uglySide.call(
        'ritual_set_24QRemoteObjectNodePrivate13requestedUrls',
        self._valueOf(value),
    )

  @registry.SET
  def _setRegistry(self, value: QRemoteObjectRegistry) -> None:
    """
    Writes Qt's data member 'QRemoteObjectRegistry *
    QRemoteObjectNodePrivate::registry'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QRemoteObjectRegistry
    if not isinstance(value, (QRemoteObjectRegistry, NoneType)):
      raise TypeException('registry', value, QRemoteObjectRegistry, NoneType)
    #  writes the data member QRemoteObjectRegistry *
    #      QRemoteObjectNodePrivate::registry
    self.uglySide.call(
        'ritual_set_24QRemoteObjectNodePrivate8registry',
        self._addressOf(value),
    )

  @retryInterval.SET
  def _setRetryInterval(self, value: int) -> None:
    """
    Writes Qt's data member 'int QRemoteObjectNodePrivate::retryInterval'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('retryInterval', value, int)
    #  writes the data member int QRemoteObjectNodePrivate::retryInterval
    self.uglySide.call(
        'ritual_set_24QRemoteObjectNodePrivate13retryInterval', value,
    )

  @lastError.SET
  def _setLastError(self, value: QRemoteObjectNode.ErrorCode) -> None:
    """
    Writes Qt's data member 'QRemoteObjectNode::ErrorCode
    QRemoteObjectNodePrivate::lastError'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QRemoteObjectNode.ErrorCode):
      raise TypeException('lastError', value, QRemoteObjectNode.ErrorCode)
    #  writes the data member QRemoteObjectNode::ErrorCode
    #      QRemoteObjectNodePrivate::lastError
    self.uglySide.call(
        'ritual_set_24QRemoteObjectNodePrivate9lastError', value.value,
    )

  @rxName.SET
  def _setRxName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QRemoteObjectNodePrivate::rxName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('rxName', value, str)
    #  writes the data member QString QRemoteObjectNodePrivate::rxName
    self.uglySide.call('ritual_set_24QRemoteObjectNodePrivate6rxName', value)

  @rxObjects.SET
  def _setRxObjects(
      self,
      value: QList[QRemoteObjectPackets.ObjectInfo],
  ) -> None:
    """
    Writes Qt's data member 'QRemoteObjectPackets::ObjectInfoList
    QRemoteObjectNodePrivate::rxObjects'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QRemoteObjectPackets.ObjectInfo](value)
    if not isinstance(value, QList[QRemoteObjectPackets.ObjectInfo]):
      raise TypeException(
          'rxObjects', value, QList[QRemoteObjectPackets.ObjectInfo])
    #  writes the data member QRemoteObjectPackets::ObjectInfoList
    #      QRemoteObjectNodePrivate::rxObjects
    self.uglySide.call(
        'ritual_set_24QRemoteObjectNodePrivate9rxObjects',
        self._valueOf(value),
    )

  @rxArgs.SET
  def _setRxArgs(self, value: QList[QVariant]) -> None:
    """
    Writes Qt's data member 'QVariantList QRemoteObjectNodePrivate::rxArgs'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if isinstance(value, (list, tuple)):
      value = QList[QVariant](value)
    if not isinstance(value, QList[QVariant]):
      raise TypeException('rxArgs', value, QList[QVariant])
    #  writes the data member QVariantList QRemoteObjectNodePrivate::rxArgs
    self.uglySide.call(
        'ritual_set_24QRemoteObjectNodePrivate6rxArgs', self._valueOf(value),
    )

  @rxValue.SET
  def _setRxValue(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant QRemoteObjectNodePrivate::rxValue'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('rxValue', value, QVariant)
    #  writes the data member QVariant QRemoteObjectNodePrivate::rxValue
    self.uglySide.call(
        'ritual_set_24QRemoteObjectNodePrivate7rxValue',
        self._valueOf(value),
    )

  @persistedStore.SET
  def _setPersistedStore(
      self,
      value: QRemoteObjectAbstractPersistedStore,
  ) -> None:
    """
    Writes Qt's data member 'QRemoteObjectAbstractPersistedStore *
    QRemoteObjectNodePrivate::persistedStore'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QRemoteObjectAbstractPersistedStore
    if not isinstance(value, (QRemoteObjectAbstractPersistedStore, NoneType)):
      raise TypeException(
          'persistedStore', value, QRemoteObjectAbstractPersistedStore, NoneType)
    #  writes the data member QRemoteObjectAbstractPersistedStore *
    #      QRemoteObjectNodePrivate::persistedStore
    self.uglySide.call(
        'ritual_set_24QRemoteObjectNodePrivate14persistedStore',
        self._addressOf(value),
    )

  @m_heartbeatInterval.SET
  def _setM_heartbeatInterval(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QRemoteObjectNodePrivate::m_heartbeatInterval'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_heartbeatInterval', value, int)
    #  writes the data member int
    #      QRemoteObjectNodePrivate::m_heartbeatInterval
    self.uglySide.call(
        'ritual_set_24QRemoteObjectNodePrivate19m_heartbeatInterval', value,
    )

  @dynamicTypeManager.SET
  def _setDynamicTypeManager(
      self,
      value: QRemoteObjectMetaObjectManager,
  ) -> None:
    """
    Writes Qt's data member 'QRemoteObjectMetaObjectManager
    QRemoteObjectNodePrivate::dynamicTypeManager'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QRemoteObjectMetaObjectManager
    if not isinstance(value, QRemoteObjectMetaObjectManager):
      raise TypeException(
          'dynamicTypeManager', value, QRemoteObjectMetaObjectManager)
    #  writes the data member QRemoteObjectMetaObjectManager
    #      QRemoteObjectNodePrivate::dynamicTypeManager
    self.uglySide.call(
        'ritual_set_24QRemoteObjectNodePrivate18dynamicTypeManager',
        self._valueOf(value),
    )

  @overload(QRemoteObjectNode.ErrorCode)
  def setLastError(self, errorCode: QRemoteObjectNode.ErrorCode) -> None:
    """
    Calls Qt's 'void
    QRemoteObjectNodePrivate::setLastError(QRemoteObjectNode::ErrorCode
    errorCode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectnodeprivate.html#setLastError

    Parameters
    ----------

    errorCode : QRemoteObjectNode.ErrorCode
      Passed on as its number.
    """
    #  void QRemoteObjectNodePrivate::setLastError(QRemoteObjectNode::
    #      ErrorCode errorCode)
    self.uglySide.call(
        'ritual_ZN24QRemoteObjectNodePrivate12setLastErrorEN17QRemoteObject'
        'Node9ErrorCodeE',
        errorCode.value,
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QRemoteObjectNodePrivate::QRemoteObjectNodePrivate()': leans on
    'QRemoteObjectNodePrivate::onClientRead(QObject*)', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QRemoteObjectNodePrivate.__init__' has no cute function yet. Qt's "
        "'QRemoteObjectNodePrivate::QRemoteObjectNodePrivate()': leans on "
        "'QRemoteObjectNodePrivate::onClientRead(QObject*)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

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

  @overload(QObject, QRemoteObjectReplica)
  @overload(QObject, NoneType)
  @overload(NoneType, QRemoteObjectReplica)
  @overload(NoneType, NoneType)
  def connectReplica(
      self,
      object: Optional[QObject],
      instance: Optional[QRemoteObjectReplica],
  ) -> None:
    """
    Calls Qt's 'void QRemoteObjectNodePrivate::connectReplica(QObject
    *object, QRemoteObjectReplica *instance)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectnodeprivate.html#connectReplica

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    instance : Optional[QRemoteObjectReplica]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRemoteObjectNodePrivate::connectReplica(QObject *object,
    #      QRemoteObjectReplica *instance)
    self.uglySide.call(
        'ritual_ZN24QRemoteObjectNodePrivate14connectReplicaEP7QObjectP20QR'
        'emoteObjectReplica',
        self._addressOf(object, 'QObject'), self._addressOf(instance),
    )

  @overload(str)
  def hasInstance(self, name: str) -> bool:
    """
    Calls Qt's 'bool QRemoteObjectNodePrivate::hasInstance(const QString
    &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectnodeprivate.html#hasInstance

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QRemoteObjectNodePrivate::hasInstance(const QString &name)
    return self.uglySide.call(
        'ritual_ZN24QRemoteObjectNodePrivate11hasInstanceERK7QString', name,
    )

  @overload(QtROClientIoDevice)
  @overload(NoneType)
  def onShouldReconnect(
      self,
      ioDevice: Optional[QtROClientIoDevice],
  ) -> None:
    """
    Calls Qt's 'void
    QRemoteObjectNodePrivate::onShouldReconnect(QtROClientIoDevice
    *ioDevice)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectnodeprivate.html#onShouldReconnect

    Parameters
    ----------

    ioDevice : Optional[QtROClientIoDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRemoteObjectNodePrivate::onShouldReconnect(QtROClientIoDevice
    #      *ioDevice)
    self.uglySide.call(
        'ritual_ZN24QRemoteObjectNodePrivate17onShouldReconnectEP18QtROClie'
        'ntIoDevice',
        self._addressOf(ioDevice),
    )

  @overload(QMetaObject, QRemoteObjectReplica, str)
  @overload(QMetaObject, NoneType, str)
  @overload(NoneType, QRemoteObjectReplica, str)
  @overload(NoneType, NoneType, str)
  def handleNewAcquire(
      self,
      meta: Optional[QMetaObject],
      instance: Optional[QRemoteObjectReplica],
      name: str,
  ) -> Optional[QReplicaImplementationInterface]:
    """
    Calls Qt's 'QReplicaImplementationInterface
    *QRemoteObjectNodePrivate::handleNewAcquire(const QMetaObject *meta,
    QRemoteObjectReplica *instance, const QString &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectnodeprivate.html#handleNewAcquire

    Parameters
    ----------

    meta : Optional[QMetaObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    instance : Optional[QRemoteObjectReplica]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QReplicaImplementationInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QReplicaImplementationInterface
    #      *QRemoteObjectNodePrivate::handleNewAcquire(const QMetaObject
    #      *meta, QRemoteObjectReplica *instance, const QString &name)
    address = self.uglySide.call(
        'ritual_ZN24QRemoteObjectNodePrivate16handleNewAcquireEPK11QMetaObj'
        'ectP20QRemoteObjectReplicaRK7QString',
        self._addressOf(meta, 'QMetaObject'), self._addressOf(instance),
        name,
    )
    from . import QReplicaImplementationInterface
    return QReplicaImplementationInterface._cuteAt(address)

  @overload(QByteArray, QByteArray)
  def checkSignatures(self, a: QByteArray, b: QByteArray) -> bool:
    """
    Calls Qt's 'bool QRemoteObjectNodePrivate::checkSignatures(const
    QByteArray &a, const QByteArray &b)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectnodeprivate.html#checkSignatures

    Parameters
    ----------

    a : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    b : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  bool QRemoteObjectNodePrivate::checkSignatures(const QByteArray &a,
    #      const QByteArray &b)
    return self.uglySide.call(
        'ritual_ZN24QRemoteObjectNodePrivate15checkSignaturesERK10QByteArra'
        'yS2_',
        self._valueOf(a), self._valueOf(b),
    )

  def q_func(self) -> Optional[QRemoteObjectNode]:
    """
    Calls Qt's 'QRemoteObjectNode *QRemoteObjectNodePrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectnodeprivate.html#q_func

    Returns
    -------

    Optional[QRemoteObjectNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRemoteObjectNode *QRemoteObjectNodePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN24QRemoteObjectNodePrivate6q_funcEv',
    )
    return QRemoteObjectNode._cuteAt(address)

  @staticmethod
  def handlePointerToQObjectProperties(*__, **_) -> Never:
    """
    Qt's 'void QRemoteObjectNodePrivate::handlePointerToQObjectProperties(
    QConnectedReplicaImplementation *rep, QVariantList &properties)': leans
    on 'qRegisterNormalizedMetaType_QRemoteObjectPackets__QRO_(QByteArray
    const&)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QRemoteObjectNodePrivate.handlePointerToQObjectProperties' has no "
        "cute function yet. Qt's 'void "
        "QRemoteObjectNodePrivate::handlePointerToQObjectProperties(QConnect"
        "edReplicaImplementation *rep, QVariantList &properties)': leans on "
        "'qRegisterNormalizedMetaType_QRemoteObjectPackets__QRO_(QByteArray "
        "const&)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def handlePointerToQObjectProperty(*__, **_) -> Never:
    """
    Qt's 'QVariant QRemoteObjectNodePrivate::handlePointerToQObjectProperty(
    QConnectedReplicaImplementation *rep, int index, const QVariant
    &property)': leans on
    'qRegisterNormalizedMetaType_QRemoteObjectPackets__QRO_(QByteArray
    const&)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QRemoteObjectNodePrivate.handlePointerToQObjectProperty' has no "
        "cute function yet. Qt's 'QVariant "
        "QRemoteObjectNodePrivate::handlePointerToQObjectProperty(QConnected"
        "ReplicaImplementation *rep, int index, const QVariant &property)': "
        "leans on "
        "'qRegisterNormalizedMetaType_QRemoteObjectPackets__QRO_(QByteArray "
        "const&)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def handleReplicaConnection(*__, **_) -> Never:
    """
    - Qt's 'void QRemoteObjectNodePrivate::handleReplicaConnection(const
      QString &name)': leans on
      'QRemoteObjectPackets::CodecBase::send(QtROIoDeviceBase*)', which Qt's
      source does not mark for use from outside Qt and has no code for that
      could be taken.
    - Qt's 'void QRemoteObjectNodePrivate::handleReplicaConnection(const
      QByteArray &sourceSignature, QConnectedReplicaImplementation *rep,
      QtROIoDeviceBase *connection)': leans on
      'QRemoteObjectPackets::CodecBase::send(QtROIoDeviceBase*)', which Qt's
      source does not mark for use from outside Qt and has no code for that
      could be taken.
    """
    raise NotImplementedError(
        "'QRemoteObjectNodePrivate.handleReplicaConnection' has no cute "
        "function yet. Qt's 'void "
        "QRemoteObjectNodePrivate::handleReplicaConnection(const QString "
        "&name)': leans on "
        "'QRemoteObjectPackets::CodecBase::send(QtROIoDeviceBase*)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken. Qt's 'void "
        "QRemoteObjectNodePrivate::handleReplicaConnection(const QByteArray "
        "&sourceSignature, QConnectedReplicaImplementation *rep, "
        "QtROIoDeviceBase *connection)': leans on "
        "'QRemoteObjectPackets::CodecBase::send(QtROIoDeviceBase*)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def initConnection(*__, **_) -> Never:
    """
    Qt's 'bool QRemoteObjectNodePrivate::initConnection(const QUrl
    &address)': leans on 'QRemoteObjectNodePrivate::onClientRead(QObject*)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QRemoteObjectNodePrivate.initConnection' has no cute function "
        "yet. Qt's 'bool QRemoteObjectNodePrivate::initConnection(const "
        "QUrl &address)': leans on "
        "'QRemoteObjectNodePrivate::onClientRead(QObject*)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def initialize(*__, **_) -> Never:
    """
    Qt's 'void QRemoteObjectNodePrivate::initialize()': leans on
    'qRegisterNormalizedMetaType_QRemoteObjectPackets__QRO_(QByteArray
    const&)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QRemoteObjectNodePrivate.initialize' has no cute function yet. "
        "Qt's 'void QRemoteObjectNodePrivate::initialize()': leans on "
        "'qRegisterNormalizedMetaType_QRemoteObjectPackets__QRO_(QByteArray "
        "const&)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def onClientRead(*__, **_) -> Never:
    """
    Qt's 'void QRemoteObjectNodePrivate::onClientRead(QObject *obj)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: unknown type name 'QRemoteObjectPacketTypeEnum'; did
    you mean 'QtRemoteObjects::QRemoteObjectPacketTypeEnum'?.
    """
    raise NotImplementedError(
        "'QRemoteObjectNodePrivate.onClientRead' has no cute function yet. "
        "Qt's 'void QRemoteObjectNodePrivate::onClientRead(QObject *obj)': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: unknown type name "
        "'QRemoteObjectPacketTypeEnum'; did you mean "
        "'QtRemoteObjects::QRemoteObjectPacketTypeEnum'?.")

  @staticmethod
  def onRegistryInitialized(*__, **_) -> Never:
    """
    Qt's 'void QRemoteObjectNodePrivate::onRegistryInitialized()': leans on
    'QRemoteObjectNodePrivate::onClientRead(QObject*)', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QRemoteObjectNodePrivate.onRegistryInitialized' has no cute "
        "function yet. Qt's 'void "
        "QRemoteObjectNodePrivate::onRegistryInitialized()': leans on "
        "'QRemoteObjectNodePrivate::onClientRead(QObject*)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def onRemoteObjectSourceAdded(*__, **_) -> Never:
    """
    Qt's 'void QRemoteObjectNodePrivate::onRemoteObjectSourceAdded(const
    QRemoteObjectSourceLocation &entry)': Qt's library has no name for it,
    and its code in Qt's source does not compile apart from its file: invalid
    operands to binary expression ('QDebugIfHasDebugStream<QString,
    QRemoteObjectSourceLocationInfo>' (aka 'QDebug') and 'QHash<QString,
    QWeakPointer<QReplicaImplementationInterface>>').
    """
    raise NotImplementedError(
        "'QRemoteObjectNodePrivate.onRemoteObjectSourceAdded' has no cute "
        "function yet. Qt's 'void "
        "QRemoteObjectNodePrivate::onRemoteObjectSourceAdded(const "
        "QRemoteObjectSourceLocation &entry)': Qt's library has no name for "
        "it, and its code in Qt's source does not compile apart from its "
        "file: invalid operands to binary expression "
        "('QDebugIfHasDebugStream<QString, "
        "QRemoteObjectSourceLocationInfo>' (aka 'QDebug') and "
        "'QHash<QString, QWeakPointer<QReplicaImplementationInterface>>').")

  @staticmethod
  def onRemoteObjectSourceRemoved(*__, **_) -> Never:
    """
    Qt's 'void QRemoteObjectNodePrivate::onRemoteObjectSourceRemoved(const
    QRemoteObjectSourceLocation &entry)': names
    'QRemoteObjectSourceLocation', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QRemoteObjectNodePrivate.onRemoteObjectSourceRemoved' has no cute "
        "function yet. Qt's 'void "
        "QRemoteObjectNodePrivate::onRemoteObjectSourceRemoved(const "
        "QRemoteObjectSourceLocation &entry)': names "
        "'QRemoteObjectSourceLocation', which has no cute class yet.")

  @staticmethod
  def openConnectionIfNeeded(*__, **_) -> Never:
    """
    Qt's 'void QRemoteObjectNodePrivate::openConnectionIfNeeded(const QString
    &name)': leans on 'QRemoteObjectNodePrivate::onClientRead(QObject*)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QRemoteObjectNodePrivate.openConnectionIfNeeded' has no cute "
        "function yet. Qt's 'void "
        "QRemoteObjectNodePrivate::openConnectionIfNeeded(const QString "
        "&name)': leans on "
        "'QRemoteObjectNodePrivate::onClientRead(QObject*)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def setRegistry(*__, **_) -> Never:
    """
    Qt's 'void QRemoteObjectNodePrivate::setRegistry(QRemoteObjectRegistry
    *a0)': leans on 'QRemoteObjectNodePrivate::onClientRead(QObject*)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QRemoteObjectNodePrivate.setRegistry' has no cute function yet. "
        "Qt's 'void "
        "QRemoteObjectNodePrivate::setRegistry(QRemoteObjectRegistry *a0)': "
        "leans on 'QRemoteObjectNodePrivate::onClientRead(QObject*)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def setRegistryUrlNodeImpl(*__, **_) -> Never:
    """
    Qt's 'bool QRemoteObjectNodePrivate::setRegistryUrlNodeImpl(const QUrl
    &registryAddr)': leans on
    'QRemoteObjectNodePrivate::onClientRead(QObject*)', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QRemoteObjectNodePrivate.setRegistryUrlNodeImpl' has no cute "
        "function yet. Qt's 'bool "
        "QRemoteObjectNodePrivate::setRegistryUrlNodeImpl(const QUrl "
        "&registryAddr)': leans on "
        "'QRemoteObjectNodePrivate::onClientRead(QObject*)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def setReplicaImplementation(*__, **_) -> Never:
    """
    Qt's 'void QRemoteObjectNodePrivate::setReplicaImplementation(const
    QMetaObject *a0, QRemoteObjectReplica *a1, const QString &a2)': leans on
    'QRemoteObjectNodePrivate::onClientRead(QObject*)', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QRemoteObjectNodePrivate.setReplicaImplementation' has no cute "
        "function yet. Qt's 'void "
        "QRemoteObjectNodePrivate::setReplicaImplementation(const "
        "QMetaObject *a0, QRemoteObjectReplica *a1, const QString &a2)': "
        "leans on 'QRemoteObjectNodePrivate::onClientRead(QObject*)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")
