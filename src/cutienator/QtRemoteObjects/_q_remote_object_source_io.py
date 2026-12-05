"""
QRemoteObjectSourceIo binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectsourceio_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QRemoteObjectSourceIo to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QHash, QList, QMap, QObject, QSet

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject, QUrl
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QUrl = WAIT['QUrl']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRemoteObjectSourceIo(QObject):
  """
  The cute side of Qt's QRemoteObjectSourceIo: a plain Python object standing
  in front of one C++ QRemoteObjectSourceIo.

  It is built on the cute 'QObject', as Qt's QRemoteObjectSourceIo is built
  on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QRemoteObjectSourceIo that has a ritual and that
  Python can call so far, 7 names in all: 'metaObject', 'disableRemoting',
  'serverAddress', 'handleConnection', 'onServerDisconnect', 'onServerRead',
  'serverRemoved'. None can be made from Python: one comes out of a function
  of another class that gives one back. The data members of Qt's
  QRemoteObjectSourceIo that Python can read are attributes, 9 in all:
  'm_readSize', 'm_connections', 'm_objectToSourceMap', 'm_sourceObjects',
  'm_sourceRoots', 'm_registryMapping', 'm_rxName', 'm_rxArgs', 'm_address';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QRemoteObjectSourceIo::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QRemoteObjectSourceIo::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QRemoteObjectSourceIo::~QRemoteObjectSourceIo()': the destructor:
    Python never removes a C++ QRemoteObjectSourceIo.
  - Qt's 'void QRemoteObjectSourceIo::remoteObjectAdded(const
    QRemoteObjectSourceLocation &a0)': names 'QRemoteObjectSourceLocation',
    which has no cute class yet.
  - Qt's 'void QRemoteObjectSourceIo::remoteObjectRemoved(const
    QRemoteObjectSourceLocation &a0)': names 'QRemoteObjectSourceLocation',
    which has no cute class yet.

  What has no ritual
  ------------------

  12 of the 24 functions Qt declares: 5 leans on 'QRemoteObjectSourceIo; 4
  leans on 'QRemoteObjectPackets; 2 not a gap; 1 leans on 'LocalServerImpl.

  What to expect
  --------------

  - The C++ QRemoteObjectSourceIo is created at the first use, not by
    'QRemoteObjectSourceIo(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QRemoteObjectSourceIo.
  - Qt tells when it has removed the C++ QRemoteObjectSourceIo. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QRemoteObjectSourceIo that has no cute function yet,
    '__init__', 'enableRemoting', 'newConnection', 'registerSource',
    'remoteObjectAdded', 'remoteObjectRemoved', 'setSocketOptions',
    'startListening', 'unregisterSource', holds a function that raises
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
  __qt_class__ = 'QRemoteObjectSourceIo'
  #  The signals Qt declares in QRemoteObjectSourceIo, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = (
      'remoteObjectAdded', 'remoteObjectRemoved', 'serverRemoved',
  )

  #  A C++ QRemoteObjectSourceIo Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QRemoteObjectSourceIo'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRemoteObjectSourceIo, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_readSize = Field()
  m_connections = Field()
  m_objectToSourceMap = Field()
  m_sourceObjects = Field()
  m_sourceRoots = Field()
  m_registryMapping = Field()
  m_rxName = Field()
  m_rxArgs = Field()
  m_address = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_readSize.GET
  def _getM_readSize(self) -> QHash[QIODevice, 'quint32']:
    """
    Reads Qt's data member 'QHash<QIODevice *, quint32>
    QRemoteObjectSourceIo::m_readSize' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QRemoteObjectSourceIo. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<QIODevice *, quint32>
    #      QRemoteObjectSourceIo::m_readSize
    address = self.uglySide.call(
        'ritual_get_21QRemoteObjectSourceIo10m_readSize',
    )
    from ..QtCore import QIODevice
    return QHash[QIODevice, 'quint32']._cuteInside(address, self)

  @m_connections.GET
  def _getM_connections(self) -> QSet[QtROIoDeviceBase]:
    """
    Reads Qt's data member 'QSet<QtROIoDeviceBase *>
    QRemoteObjectSourceIo::m_connections' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QRemoteObjectSourceIo. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<QtROIoDeviceBase *>
    #      QRemoteObjectSourceIo::m_connections
    address = self.uglySide.call(
        'ritual_get_21QRemoteObjectSourceIo13m_connections',
    )
    from . import QtROIoDeviceBase
    return QSet[QtROIoDeviceBase]._cuteInside(address, self)

  @m_objectToSourceMap.GET
  def _getM_objectToSourceMap(
      self,
  ) -> QHash[QObject, QRemoteObjectRootSource]:
    """
    Reads Qt's data member 'QHash<QObject *, QRemoteObjectRootSource *>
    QRemoteObjectSourceIo::m_objectToSourceMap' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QRemoteObjectSourceIo. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<QObject *, QRemoteObjectRootSource *>
    #      QRemoteObjectSourceIo::m_objectToSourceMap
    address = self.uglySide.call(
        'ritual_get_21QRemoteObjectSourceIo19m_objectToSourceMap',
    )
    from . import QRemoteObjectRootSource
    return QHash[QObject, QRemoteObjectRootSource]._cuteInside(address, self)

  @m_sourceObjects.GET
  def _getM_sourceObjects(self) -> QMap[str, QRemoteObjectSourceBase]:
    """
    Reads Qt's data member 'QMap<QString, QRemoteObjectSourceBase *>
    QRemoteObjectSourceIo::m_sourceObjects' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QRemoteObjectSourceIo. It keeps this object alive while it is held.
    """
    #  reads the data member QMap<QString, QRemoteObjectSourceBase *>
    #      QRemoteObjectSourceIo::m_sourceObjects
    address = self.uglySide.call(
        'ritual_get_21QRemoteObjectSourceIo15m_sourceObjects',
    )
    from . import QRemoteObjectSourceBase
    return QMap[str, QRemoteObjectSourceBase]._cuteInside(address, self)

  @m_sourceRoots.GET
  def _getM_sourceRoots(self) -> QMap[str, QRemoteObjectRootSource]:
    """
    Reads Qt's data member 'QMap<QString, QRemoteObjectRootSource *>
    QRemoteObjectSourceIo::m_sourceRoots' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QRemoteObjectSourceIo. It keeps this object alive while it is held.
    """
    #  reads the data member QMap<QString, QRemoteObjectRootSource *>
    #      QRemoteObjectSourceIo::m_sourceRoots
    address = self.uglySide.call(
        'ritual_get_21QRemoteObjectSourceIo13m_sourceRoots',
    )
    from . import QRemoteObjectRootSource
    return QMap[str, QRemoteObjectRootSource]._cuteInside(address, self)

  @m_registryMapping.GET
  def _getM_registryMapping(self) -> QHash[QtROIoDeviceBase, QUrl]:
    """
    Reads Qt's data member 'QHash<QtROIoDeviceBase *, QUrl>
    QRemoteObjectSourceIo::m_registryMapping' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QRemoteObjectSourceIo. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<QtROIoDeviceBase *, QUrl>
    #      QRemoteObjectSourceIo::m_registryMapping
    address = self.uglySide.call(
        'ritual_get_21QRemoteObjectSourceIo17m_registryMapping',
    )
    from ..QtCore import QUrl
    return QHash[QtROIoDeviceBase, QUrl]._cuteInside(address, self)

  @m_rxName.GET
  def _getM_rxName(self) -> str:
    """
    Reads Qt's data member 'QString QRemoteObjectSourceIo::m_rxName'.
    """
    #  reads the data member QString QRemoteObjectSourceIo::m_rxName
    return self.uglySide.call('ritual_get_21QRemoteObjectSourceIo8m_rxName')

  @m_rxArgs.GET
  def _getM_rxArgs(self) -> QList[QVariant]:
    """
    Reads Qt's data member 'QVariantList QRemoteObjectSourceIo::m_rxArgs' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QRemoteObjectSourceIo. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVariantList QRemoteObjectSourceIo::m_rxArgs
    address = self.uglySide.call(
        'ritual_get_21QRemoteObjectSourceIo8m_rxArgs',
    )
    from ..QtCore import QVariant
    return QList[QVariant]._cuteInside(address, self)

  @m_address.GET
  def _getM_address(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QRemoteObjectSourceIo::m_address' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QRemoteObjectSourceIo. It keeps this object alive while it
    is held.
    """
    #  reads the data member QUrl QRemoteObjectSourceIo::m_address
    address = self.uglySide.call(
        'ritual_get_21QRemoteObjectSourceIo9m_address',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QRemoteObjectSourceIo::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectsourceio.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QRemoteObjectSourceIo::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK21QRemoteObjectSourceIo10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def serverAddress(self) -> QUrl:
    """
    Calls Qt's 'QUrl QRemoteObjectSourceIo::serverAddress() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectsourceio.html#serverAddress

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QRemoteObjectSourceIo::serverAddress() const
    address = self.uglySide.call(
        'ritual_ZNK21QRemoteObjectSourceIo13serverAddressEv',
    )
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_readSize.SET
  def _setM_readSize(self, value: QHash[QIODevice, 'quint32']) -> None:
    """
    Writes Qt's data member 'QHash<QIODevice *, quint32>
    QRemoteObjectSourceIo::m_readSize'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtCore import QIODevice
    if isinstance(value, (list, tuple)):
      value = QHash[QIODevice, 'quint32'](value)
    if not isinstance(value, QHash[QIODevice, 'quint32']):
      raise TypeException('m_readSize', value, QHash[QIODevice, 'quint32'])
    #  writes the data member QHash<QIODevice *, quint32>
    #      QRemoteObjectSourceIo::m_readSize
    self.uglySide.call(
        'ritual_set_21QRemoteObjectSourceIo10m_readSize',
        self._valueOf(value),
    )

  @m_connections.SET
  def _setM_connections(self, value: QSet[QtROIoDeviceBase]) -> None:
    """
    Writes Qt's data member 'QSet<QtROIoDeviceBase *>
    QRemoteObjectSourceIo::m_connections'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QtROIoDeviceBase
    if isinstance(value, (list, tuple)):
      value = QSet[QtROIoDeviceBase](value)
    if not isinstance(value, QSet[QtROIoDeviceBase]):
      raise TypeException('m_connections', value, QSet[QtROIoDeviceBase])
    #  writes the data member QSet<QtROIoDeviceBase *>
    #      QRemoteObjectSourceIo::m_connections
    self.uglySide.call(
        'ritual_set_21QRemoteObjectSourceIo13m_connections',
        self._valueOf(value),
    )

  @m_objectToSourceMap.SET
  def _setM_objectToSourceMap(
      self,
      value: QHash[QObject, QRemoteObjectRootSource],
  ) -> None:
    """
    Writes Qt's data member 'QHash<QObject *, QRemoteObjectRootSource *>
    QRemoteObjectSourceIo::m_objectToSourceMap'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QRemoteObjectRootSource
    if isinstance(value, (list, tuple)):
      value = QHash[QObject, QRemoteObjectRootSource](value)
    if not isinstance(value, QHash[QObject, QRemoteObjectRootSource]):
      raise TypeException(
          'm_objectToSourceMap', value, QHash[QObject, QRemoteObjectRootSource])
    #  writes the data member QHash<QObject *, QRemoteObjectRootSource *>
    #      QRemoteObjectSourceIo::m_objectToSourceMap
    self.uglySide.call(
        'ritual_set_21QRemoteObjectSourceIo19m_objectToSourceMap',
        self._valueOf(value),
    )

  @m_sourceObjects.SET
  def _setM_sourceObjects(
      self,
      value: QMap[str, QRemoteObjectSourceBase],
  ) -> None:
    """
    Writes Qt's data member 'QMap<QString, QRemoteObjectSourceBase *>
    QRemoteObjectSourceIo::m_sourceObjects'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QRemoteObjectSourceBase
    if isinstance(value, (list, tuple)):
      value = QMap[str, QRemoteObjectSourceBase](value)
    if not isinstance(value, QMap[str, QRemoteObjectSourceBase]):
      raise TypeException(
          'm_sourceObjects', value, QMap[str, QRemoteObjectSourceBase])
    #  writes the data member QMap<QString, QRemoteObjectSourceBase *>
    #      QRemoteObjectSourceIo::m_sourceObjects
    self.uglySide.call(
        'ritual_set_21QRemoteObjectSourceIo15m_sourceObjects',
        self._valueOf(value),
    )

  @m_sourceRoots.SET
  def _setM_sourceRoots(
      self,
      value: QMap[str, QRemoteObjectRootSource],
  ) -> None:
    """
    Writes Qt's data member 'QMap<QString, QRemoteObjectRootSource *>
    QRemoteObjectSourceIo::m_sourceRoots'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QRemoteObjectRootSource
    if isinstance(value, (list, tuple)):
      value = QMap[str, QRemoteObjectRootSource](value)
    if not isinstance(value, QMap[str, QRemoteObjectRootSource]):
      raise TypeException(
          'm_sourceRoots', value, QMap[str, QRemoteObjectRootSource])
    #  writes the data member QMap<QString, QRemoteObjectRootSource *>
    #      QRemoteObjectSourceIo::m_sourceRoots
    self.uglySide.call(
        'ritual_set_21QRemoteObjectSourceIo13m_sourceRoots',
        self._valueOf(value),
    )

  @m_registryMapping.SET
  def _setM_registryMapping(
      self,
      value: QHash[QtROIoDeviceBase, QUrl],
  ) -> None:
    """
    Writes Qt's data member 'QHash<QtROIoDeviceBase *, QUrl>
    QRemoteObjectSourceIo::m_registryMapping'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if isinstance(value, (list, tuple)):
      value = QHash[QtROIoDeviceBase, QUrl](value)
    if not isinstance(value, QHash[QtROIoDeviceBase, QUrl]):
      raise TypeException(
          'm_registryMapping', value, QHash[QtROIoDeviceBase, QUrl])
    #  writes the data member QHash<QtROIoDeviceBase *, QUrl>
    #      QRemoteObjectSourceIo::m_registryMapping
    self.uglySide.call(
        'ritual_set_21QRemoteObjectSourceIo17m_registryMapping',
        self._valueOf(value),
    )

  @m_rxName.SET
  def _setM_rxName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QRemoteObjectSourceIo::m_rxName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_rxName', value, str)
    #  writes the data member QString QRemoteObjectSourceIo::m_rxName
    self.uglySide.call('ritual_set_21QRemoteObjectSourceIo8m_rxName', value)

  @m_rxArgs.SET
  def _setM_rxArgs(self, value: QList[QVariant]) -> None:
    """
    Writes Qt's data member 'QVariantList QRemoteObjectSourceIo::m_rxArgs'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if isinstance(value, (list, tuple)):
      value = QList[QVariant](value)
    if not isinstance(value, QList[QVariant]):
      raise TypeException('m_rxArgs', value, QList[QVariant])
    #  writes the data member QVariantList QRemoteObjectSourceIo::m_rxArgs
    self.uglySide.call(
        'ritual_set_21QRemoteObjectSourceIo8m_rxArgs', self._valueOf(value),
    )

  @m_address.SET
  def _setM_address(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QRemoteObjectSourceIo::m_address'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('m_address', value, QUrl)
    #  writes the data member QUrl QRemoteObjectSourceIo::m_address
    self.uglySide.call(
        'ritual_set_21QRemoteObjectSourceIo9m_address', self._valueOf(value),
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
    - Qt's 'QRemoteObjectSourceIo::QRemoteObjectSourceIo(const QUrl &address,
      QObject *parent)': leans on
      'QRemoteObjectSourceIo::qt_metacall(QMetaObject::Call, int, void**)',
      which Qt's source does not mark for use from outside Qt and has no code
      for that could be taken.
    - Qt's 'QRemoteObjectSourceIo::QRemoteObjectSourceIo(QObject *parent)':
      leans on 'QRemoteObjectSourceIo::qt_metacall(QMetaObject::Call, int,
      void**)', which Qt's source does not mark for use from outside Qt and
      has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QRemoteObjectSourceIo.__init__' has no cute function yet. Qt's "
        "'QRemoteObjectSourceIo::QRemoteObjectSourceIo(const QUrl &address, "
        "QObject *parent)': leans on "
        "'QRemoteObjectSourceIo::qt_metacall(QMetaObject::Call, int, "
        "void**)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken. Qt's "
        "'QRemoteObjectSourceIo::QRemoteObjectSourceIo(QObject *parent)': "
        "leans on 'QRemoteObjectSourceIo::qt_metacall(QMetaObject::Call, "
        "int, void**)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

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

  @overload(QObject)
  @overload(NoneType)
  def disableRemoting(self, object: Optional[QObject]) -> bool:
    """
    Calls Qt's 'bool QRemoteObjectSourceIo::disableRemoting(QObject
    *object)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectsourceio.html#disableRemoting

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QRemoteObjectSourceIo::disableRemoting(QObject *object)
    return self.uglySide.call(
        'ritual_ZN21QRemoteObjectSourceIo15disableRemotingEP7QObject',
        self._addressOf(object, 'QObject'),
    )

  def handleConnection(self) -> None:
    """
    Calls Qt's 'void QRemoteObjectSourceIo::handleConnection()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectsourceio.html#handleConnection
    """
    #  void QRemoteObjectSourceIo::handleConnection()
    self.uglySide.call(
        'ritual_ZN21QRemoteObjectSourceIo16handleConnectionEv',
    )

  @overload()
  @overload(QObject)
  @overload(NoneType)
  def onServerDisconnect(self, obj: Optional[QObject] = None) -> None:
    """
    Calls Qt's 'void QRemoteObjectSourceIo::onServerDisconnect(QObject
    *obj)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectsourceio.html#onServerDisconnect

    Parameters
    ----------

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  void QRemoteObjectSourceIo::onServerDisconnect(QObject *obj)
    self.uglySide.call(
        'ritual_ZN21QRemoteObjectSourceIo18onServerDisconnectEP7QObject',
        self._addressOf(obj, 'QObject'),
    )

  @overload(QObject)
  @overload(NoneType)
  def onServerRead(self, obj: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QRemoteObjectSourceIo::onServerRead(QObject *obj)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectsourceio.html#onServerRead

    Parameters
    ----------

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRemoteObjectSourceIo::onServerRead(QObject *obj)
    self.uglySide.call(
        'ritual_ZN21QRemoteObjectSourceIo12onServerReadEP7QObject',
        self._addressOf(obj, 'QObject'),
    )

  @overload(QUrl)
  def serverRemoved(self, url: QUrl) -> None:
    """
    Calls Qt's 'void QRemoteObjectSourceIo::serverRemoved(const QUrl &url)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectsourceio.html#serverRemoved

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QRemoteObjectSourceIo::serverRemoved(const QUrl &url)
    self.uglySide.call(
        'ritual_ZN21QRemoteObjectSourceIo13serverRemovedERK4QUrl',
        self._valueOf(url),
    )

  @staticmethod
  def enableRemoting(*__, **_) -> Never:
    """
    - Qt's 'bool QRemoteObjectSourceIo::enableRemoting(QObject *object, const
      QMetaObject *meta, const QString &name, const QString &typeName)':
      leans on 'QRemoteObjectPackets::CodecBase::send(QSet<QtROIoDeviceBase*>
      const&)', which Qt's source does not mark for use from outside Qt and
      has no code for that could be taken.
    - Qt's 'bool QRemoteObjectSourceIo::enableRemoting(QObject *object, const
      SourceApiMap *api, QObject *adapter)': leans on
      'QRemoteObjectPackets::CodecBase::send(QSet<QtROIoDeviceBase*>
      const&)', which Qt's source does not mark for use from outside Qt and
      has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QRemoteObjectSourceIo.enableRemoting' has no cute function yet. "
        "Qt's 'bool QRemoteObjectSourceIo::enableRemoting(QObject *object, "
        "const QMetaObject *meta, const QString &name, const QString "
        "&typeName)': leans on "
        "'QRemoteObjectPackets::CodecBase::send(QSet<QtROIoDeviceBase*> "
        "const&)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken. Qt's 'bool "
        "QRemoteObjectSourceIo::enableRemoting(QObject *object, const "
        "SourceApiMap *api, QObject *adapter)': leans on "
        "'QRemoteObjectPackets::CodecBase::send(QSet<QtROIoDeviceBase*> "
        "const&)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def newConnection(*__, **_) -> Never:
    """
    Qt's 'void QRemoteObjectSourceIo::newConnection(QtROIoDeviceBase *conn)':
    leans on 'QRemoteObjectPackets::CodecBase::send(QtROIoDeviceBase*)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QRemoteObjectSourceIo.newConnection' has no cute function yet. "
        "Qt's 'void QRemoteObjectSourceIo::newConnection(QtROIoDeviceBase "
        "*conn)': leans on "
        "'QRemoteObjectPackets::CodecBase::send(QtROIoDeviceBase*)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def registerSource(*__, **_) -> Never:
    """
    Qt's 'void QRemoteObjectSourceIo::registerSource(QRemoteObjectSourceBase
    *source)': leans on
    'QRemoteObjectSourceIo::remoteObjectAdded(std::pair<QString,
    QRemoteObjectSourceLocationInfo> const&)', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QRemoteObjectSourceIo.registerSource' has no cute function yet. "
        "Qt's 'void "
        "QRemoteObjectSourceIo::registerSource(QRemoteObjectSourceBase "
        "*source)': leans on "
        "'QRemoteObjectSourceIo::remoteObjectAdded(std::pair<QString, "
        "QRemoteObjectSourceLocationInfo> const&)', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def remoteObjectAdded(*__, **_) -> Never:
    """
    Qt's 'void QRemoteObjectSourceIo::remoteObjectAdded(const
    QRemoteObjectSourceLocation &a0)': names 'QRemoteObjectSourceLocation',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QRemoteObjectSourceIo.remoteObjectAdded' has no cute function "
        "yet. Qt's 'void QRemoteObjectSourceIo::remoteObjectAdded(const "
        "QRemoteObjectSourceLocation &a0)': names "
        "'QRemoteObjectSourceLocation', which has no cute class yet.")

  @staticmethod
  def remoteObjectRemoved(*__, **_) -> Never:
    """
    Qt's 'void QRemoteObjectSourceIo::remoteObjectRemoved(const
    QRemoteObjectSourceLocation &a0)': names 'QRemoteObjectSourceLocation',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QRemoteObjectSourceIo.remoteObjectRemoved' has no cute function "
        "yet. Qt's 'void QRemoteObjectSourceIo::remoteObjectRemoved(const "
        "QRemoteObjectSourceLocation &a0)': names "
        "'QRemoteObjectSourceLocation', which has no cute class yet.")

  @staticmethod
  def setSocketOptions(*__, **_) -> Never:
    """
    Qt's 'void
    QRemoteObjectSourceIo::setSocketOptions(QLocalServer::SocketOptions
    options)': leans on 'LocalServerImpl::staticMetaObject', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QRemoteObjectSourceIo.setSocketOptions' has no cute function yet. "
        "Qt's 'void "
        "QRemoteObjectSourceIo::setSocketOptions(QLocalServer::SocketOptions"
        " options)': leans on 'LocalServerImpl::staticMetaObject', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def startListening(*__, **_) -> Never:
    """
    Qt's 'bool QRemoteObjectSourceIo::startListening()': leans on
    'QRemoteObjectPackets::CodecBase::send(QtROIoDeviceBase*)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QRemoteObjectSourceIo.startListening' has no cute function yet. "
        "Qt's 'bool QRemoteObjectSourceIo::startListening()': leans on "
        "'QRemoteObjectPackets::CodecBase::send(QtROIoDeviceBase*)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def unregisterSource(*__, **_) -> Never:
    """
    Qt's 'void
    QRemoteObjectSourceIo::unregisterSource(QRemoteObjectSourceBase
    *source)': leans on
    'QRemoteObjectSourceIo::remoteObjectRemoved(std::pair<QString,
    QRemoteObjectSourceLocationInfo> const&)', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QRemoteObjectSourceIo.unregisterSource' has no cute function yet. "
        "Qt's 'void "
        "QRemoteObjectSourceIo::unregisterSource(QRemoteObjectSourceBase "
        "*source)': leans on "
        "'QRemoteObjectSourceIo::remoteObjectRemoved(std::pair<QString, "
        "QRemoteObjectSourceLocationInfo> const&)', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")
