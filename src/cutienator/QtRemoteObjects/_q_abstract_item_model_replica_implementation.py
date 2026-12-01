"""
QAbstractItemModelReplicaImplementation binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectabstractitemmodelreplica_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QAbstractItemModelReplicaImplementation to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import Qt, QAbstractItemModel, QList
from . import QtRemoteObjects, QRemoteObjectReplica, QtPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject, QModelIndex
  from . import CacheData, CacheEntry, QRemoteObjectPendingCallWatcher
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QModelIndex = WAIT['QModelIndex']
  QRemoteObjectPendingCallWatcher = WAIT['QRemoteObjectPendingCallWatcher']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractItemModelReplicaImplementation(QRemoteObjectReplica):
  """
  The cute side of Qt's QAbstractItemModelReplicaImplementation: a plain
  Python object standing in front of one C++
  QAbstractItemModelReplicaImplementation.

  It is built on the cute 'QRemoteObjectReplica', as Qt's
  QAbstractItemModelReplicaImplementation is built on Qt's
  QRemoteObjectReplica, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QAbstractItemModelReplicaImplementation that has a
  ritual and that Python can call so far, 36 names in all: 'metaObject',
  'initialize', 'availableRoles', 'clearCache', 'availableRolesChanged',
  'dataChanged', 'rowsInserted', 'rowsRemoved', 'rowsMoved',
  'currentChanged', 'modelReset', 'headerDataChanged', 'columnsInserted',
  'layoutChanged', 'onHeaderDataChanged', 'onDataChanged', 'onRowsInserted',
  'onRowsRemoved', 'onColumnsInserted', 'onRowsMoved', 'onCurrentChanged',
  'onModelReset', 'requestedData', 'requestedHeaderData', 'init',
  'fetchPendingData', 'fetchPendingHeaderData', 'handleInitDone',
  'handleModelResetDone', 'handleSizeDone', 'onReplicaCurrentChanged',
  'fillCache', 'onLayoutChanged', 'cacheData', 'createCacheData',
  'cacheEntry'. None can be made from Python: one comes out of a function of
  another class that gives one back. The data members of Qt's
  QAbstractItemModelReplicaImplementation that Python can read are
  attributes, 9 in all: 'm_rootItem', 'm_initDone', 'm_requestedData',
  'm_requestedHeaderData', 'm_pendingRequests', 'q', 'm_availableRoles',
  'm_initialAction', 'm_initialFetchRolesHint'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QAbstractItemModelReplicaImplementation::qt_metacast(const
    char *a0)': one of Qt's own inner workings.
  - Qt's 'int
    QAbstractItemModelReplicaImplementation::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QAbstractItemModelReplicaImplementation::
    ~QAbstractItemModelReplicaImplementation()': the destructor: Python never
    removes a C++ QAbstractItemModelReplicaImplementation.

  What has no ritual
  ------------------

  16 of the 57 functions Qt declares: 6 leans on
  'qRegisterNormalizedMetaType_QtPrivate__IndexList(QByteArray const&)',
  which Qt's source does not mark for use from outside Qt and has no code for
  that could be taken; 4 leans on
  'qRegisterNormalizedMetaType_QIntHash(QByteArray const&)', which Qt's
  source does not mark for use from outside Qt and has no code for that could
  be taken; 2 not a gap; 2 leans on 'QAbstractItemModelReplicaImplementation;
  2 leans on 'qRegisterNormalizedMetaType_Qt__Orientation(QByteArray
  const&)', which Qt's source does not mark for use from outside Qt and has
  no code for that could be taken.

  What to expect
  --------------

  - The C++ QAbstractItemModelReplicaImplementation is created at the first
    use, not by 'QAbstractItemModelReplicaImplementation(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAbstractItemModelReplicaImplementation.
  - Qt tells when it has removed the C++
    QAbstractItemModelReplicaImplementation. Every call on the cute object,
    and every use of it as an argument, then raises 'RuntimeError', and
    nothing reaches C++.
  - Each name of Qt's QAbstractItemModelReplicaImplementation that has no
    cute function yet, '__init__', 'doModelReset',
    'initializeModelConnections', 'registerMetatypes', 'replicaCacheRequest',
    'replicaHeaderRequest', 'replicaRowRequest', 'replicaSetCurrentIndex',
    'replicaSetData', 'replicaSizeRequest', 'roleNames', 'setModel', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractItemModelReplicaImplementation'
  #  The signals Qt declares in QAbstractItemModelReplicaImplementation, by
  #  name; 'MetaCute' makes each a 'Signal'.
  __qt_signals__ = (
      'availableRolesChanged', 'dataChanged', 'rowsInserted', 'rowsRemoved',
      'rowsMoved', 'currentChanged', 'modelReset', 'headerDataChanged',
      'columnsInserted', 'layoutChanged',
  )

  #  A C++ QAbstractItemModelReplicaImplementation Python makes is of a C++
  #  class of ours, in which Python can take functions over. This ritual
  #  hands one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAbstractItemModelReplicaImplementation'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAbstractItemModelReplicaImplementation, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_rootItem = Field()
  m_initDone = Field()
  m_requestedData = Field()
  m_requestedHeaderData = Field()
  m_pendingRequests = Field()
  q = Field()
  m_availableRoles = Field()
  m_initialAction = Field()
  m_initialFetchRolesHint = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rootItem.GET
  def _getM_rootItem(self) -> CacheData:
    """
    Reads Qt's data member 'CacheData
    QAbstractItemModelReplicaImplementation::m_rootItem' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QAbstractItemModelReplicaImplementation. It keeps this object alive
    while it is held.
    """
    #  reads the data member CacheData
    #      QAbstractItemModelReplicaImplementation::m_rootItem
    address = self.uglySide.call(
        'ritual_get_39QAbstractItemModelReplicaImplementation10m_rootItem',
    )
    from . import CacheData
    return CacheData._cuteInside(address, self)

  @m_initDone.GET
  def _getM_initDone(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstractItemModelReplicaImplementation::m_initDone'.
    """
    #  reads the data member bool
    #      QAbstractItemModelReplicaImplementation::m_initDone
    return self.uglySide.call(
        'ritual_get_39QAbstractItemModelReplicaImplementation10m_initDone',
    )

  @m_requestedData.GET
  def _getM_requestedData(self) -> QList[RequestedData]:
    """
    Reads Qt's data member 'QList<RequestedData>
    QAbstractItemModelReplicaImplementation::m_requestedData' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QAbstractItemModelReplicaImplementation. It keeps this
    object alive while it is held.
    """
    #  reads the data member QList<RequestedData>
    #      QAbstractItemModelReplicaImplementation::m_requestedData
    address = self.uglySide.call(
        'ritual_get_39QAbstractItemModelReplicaImplementation15m_requestedD'
        'ata',
    )
    from . import RequestedData
    return QList[RequestedData]._cuteInside(address, self)

  @m_requestedHeaderData.GET
  def _getM_requestedHeaderData(self) -> QList[RequestedHeaderData]:
    """
    Reads Qt's data member 'QList<RequestedHeaderData>
    QAbstractItemModelReplicaImplementation::m_requestedHeaderData' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QAbstractItemModelReplicaImplementation. It keeps this
    object alive while it is held.
    """
    #  reads the data member QList<RequestedHeaderData>
    #      QAbstractItemModelReplicaImplementation::m_requestedHeaderData
    address = self.uglySide.call(
        'ritual_get_39QAbstractItemModelReplicaImplementation21m_requestedH'
        'eaderData',
    )
    from . import RequestedHeaderData
    return QList[RequestedHeaderData]._cuteInside(address, self)

  @m_pendingRequests.GET
  def _getM_pendingRequests(self) -> QList[QRemoteObjectPendingCallWatcher]:
    """
    Reads Qt's data member 'QList<QRemoteObjectPendingCallWatcher *>
    QAbstractItemModelReplicaImplementation::m_pendingRequests' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QAbstractItemModelReplicaImplementation. It keeps this
    object alive while it is held.
    """
    #  reads the data member QList<QRemoteObjectPendingCallWatcher *>
    #      QAbstractItemModelReplicaImplementation::m_pendingRequests
    address = self.uglySide.call(
        'ritual_get_39QAbstractItemModelReplicaImplementation17m_pendingReq'
        'uests',
    )
    from . import QRemoteObjectPendingCallWatcher
    return QList[QRemoteObjectPendingCallWatcher]._cuteInside(address, self)

  @q.GET
  def _getQ(self) -> Optional[QAbstractItemModelReplica]:
    """
    Reads Qt's data member 'QAbstractItemModelReplica *
    QAbstractItemModelReplicaImplementation::q'.
    """
    #  reads the data member QAbstractItemModelReplica *
    #      QAbstractItemModelReplicaImplementation::q
    address = self.uglySide.call(
        'ritual_get_39QAbstractItemModelReplicaImplementation1q',
    )
    from . import QAbstractItemModelReplica
    return QAbstractItemModelReplica._cuteAt(address)

  @m_availableRoles.GET
  def _getM_availableRoles(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int>
    QAbstractItemModelReplicaImplementation::m_availableRoles' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QAbstractItemModelReplicaImplementation. It keeps this
    object alive while it is held.
    """
    #  reads the data member QList<int>
    #      QAbstractItemModelReplicaImplementation::m_availableRoles
    address = self.uglySide.call(
        'ritual_get_39QAbstractItemModelReplicaImplementation16m_availableR'
        'oles',
    )
    return QList[int]._cuteInside(address, self)

  @m_initialAction.GET
  def _getM_initialAction(self) -> QtRemoteObjects.InitialAction:
    """
    Reads Qt's data member 'QtRemoteObjects::InitialAction
    QAbstractItemModelReplicaImplementation::m_initialAction'.
    """
    #  reads the data member QtRemoteObjects::InitialAction
    #      QAbstractItemModelReplicaImplementation::m_initialAction
    return QtRemoteObjects.InitialAction(self.uglySide.call(
        'ritual_get_39QAbstractItemModelReplicaImplementation15m_initialAct'
        'ion',
    ))

  @m_initialFetchRolesHint.GET
  def _getM_initialFetchRolesHint(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int>
    QAbstractItemModelReplicaImplementation::m_initialFetchRolesHint' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QAbstractItemModelReplicaImplementation. It keeps
    this object alive while it is held.
    """
    #  reads the data member QList<int>
    #      QAbstractItemModelReplicaImplementation::m_initialFetchRolesHint
    address = self.uglySide.call(
        'ritual_get_39QAbstractItemModelReplicaImplementation23m_initialFet'
        'chRolesHint',
    )
    return QList[int]._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QAbstractItemModelReplicaImplementation::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodelreplicaimplementation.html

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject
    #      *QAbstractItemModelReplicaImplementation::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK39QAbstractItemModelReplicaImplementation10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def availableRoles(self) -> QList[int]:
    """
    Calls Qt's 'const QList<int>
    &QAbstractItemModelReplicaImplementation::availableRoles() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodelreplicaimplementation.html

    Returns
    -------

    QList[int]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const QList<int>
    #      &QAbstractItemModelReplicaImplementation::availableRoles() const
    address = self.uglySide.call(
        'ritual_ZNK39QAbstractItemModelReplicaImplementation14availableRole'
        'sEv',
    )
    return QList[int]._cuteOwning(address)

  @overload(QModelIndex)
  def cacheData(self, index: QModelIndex) -> Optional[CacheData]:
    """
    Calls Qt's 'CacheData
    *QAbstractItemModelReplicaImplementation::cacheData(const QModelIndex
    &index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodelreplicaimplementation.html

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    Optional[CacheData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  CacheData *QAbstractItemModelReplicaImplementation::cacheData(const
    #      QModelIndex &index) const
    address = self.uglySide.call(
        'ritual_ZNK39QAbstractItemModelReplicaImplementation9cacheDataERK11'
        'QModelIndex',
        self._valueOf(index),
    )
    from . import CacheData
    return CacheData._cuteAt(address)

  @overload(QList[WAIT['QtPrivate.ModelIndex']])
  def cacheData(
      self,
      index: QList[QtPrivate.ModelIndex],
  ) -> Optional[CacheData]:
    """
    Calls Qt's 'CacheData
    *QAbstractItemModelReplicaImplementation::cacheData(const
    QtPrivate::IndexList &index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodelreplicaimplementation.html

    Parameters
    ----------

    index : QList[QtPrivate.ModelIndex]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    Optional[CacheData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  CacheData *QAbstractItemModelReplicaImplementation::cacheData(const
    #      QtPrivate::IndexList &index) const
    address = self.uglySide.call(
        'ritual_ZNK39QAbstractItemModelReplicaImplementation9cacheDataERK5Q'
        'ListIN9QtPrivate10ModelIndexEE',
        self._valueOf(index),
    )
    from . import CacheData
    return CacheData._cuteAt(address)

  @overload(QList[WAIT['QtPrivate.ModelIndex']])
  def createCacheData(
      self,
      index: QList[QtPrivate.ModelIndex],
  ) -> Optional[CacheData]:
    """
    Calls Qt's 'CacheData
    *QAbstractItemModelReplicaImplementation::createCacheData(const
    QtPrivate::IndexList &index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodelreplicaimplementation.html

    Parameters
    ----------

    index : QList[QtPrivate.ModelIndex]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    Optional[CacheData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  CacheData
    #      *QAbstractItemModelReplicaImplementation::createCacheData(const
    #      QtPrivate::IndexList &index) const
    address = self.uglySide.call(
        'ritual_ZNK39QAbstractItemModelReplicaImplementation15createCacheDa'
        'taERK5QListIN9QtPrivate10ModelIndexEE',
        self._valueOf(index),
    )
    from . import CacheData
    return CacheData._cuteAt(address)

  @overload(QModelIndex)
  def cacheEntry(self, index: QModelIndex) -> Optional[CacheEntry]:
    """
    Calls Qt's 'CacheEntry
    *QAbstractItemModelReplicaImplementation::cacheEntry(const QModelIndex
    &index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodelreplicaimplementation.html

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    Optional[CacheEntry]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  CacheEntry *QAbstractItemModelReplicaImplementation::cacheEntry(const
    #      QModelIndex &index) const
    address = self.uglySide.call(
        'ritual_ZNK39QAbstractItemModelReplicaImplementation10cacheEntryERK'
        '11QModelIndex',
        self._valueOf(index),
    )
    from . import CacheEntry
    return CacheEntry._cuteAt(address)

  @overload(QList[WAIT['QtPrivate.ModelIndex']])
  def cacheEntry(
      self,
      index: QList[QtPrivate.ModelIndex],
  ) -> Optional[CacheEntry]:
    """
    Calls Qt's 'CacheEntry
    *QAbstractItemModelReplicaImplementation::cacheEntry(const
    QtPrivate::IndexList &index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodelreplicaimplementation.html

    Parameters
    ----------

    index : QList[QtPrivate.ModelIndex]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    Optional[CacheEntry]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  CacheEntry *QAbstractItemModelReplicaImplementation::cacheEntry(const
    #      QtPrivate::IndexList &index) const
    address = self.uglySide.call(
        'ritual_ZNK39QAbstractItemModelReplicaImplementation10cacheEntryERK'
        '5QListIN9QtPrivate10ModelIndexEE',
        self._valueOf(index),
    )
    from . import CacheEntry
    return CacheEntry._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rootItem.SET
  def _setM_rootItem(self, value: CacheData) -> None:
    """
    Writes Qt's data member 'CacheData
    QAbstractItemModelReplicaImplementation::m_rootItem'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import CacheData
    if not isinstance(value, CacheData):
      raise TypeException('m_rootItem', value, CacheData)
    #  writes the data member CacheData
    #      QAbstractItemModelReplicaImplementation::m_rootItem
    self.uglySide.call(
        'ritual_set_39QAbstractItemModelReplicaImplementation10m_rootItem',
        self._valueOf(value),
    )

  @m_initDone.SET
  def _setM_initDone(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstractItemModelReplicaImplementation::m_initDone'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_initDone', value, bool)
    #  writes the data member bool
    #      QAbstractItemModelReplicaImplementation::m_initDone
    self.uglySide.call(
        'ritual_set_39QAbstractItemModelReplicaImplementation10m_initDone',
        value,
    )

  @m_requestedData.SET
  def _setM_requestedData(self, value: QList[RequestedData]) -> None:
    """
    Writes Qt's data member 'QList<RequestedData>
    QAbstractItemModelReplicaImplementation::m_requestedData'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import RequestedData
    if isinstance(value, (list, tuple)):
      value = QList[RequestedData](value)
    if not isinstance(value, QList[RequestedData]):
      raise TypeException('m_requestedData', value, QList[RequestedData])
    #  writes the data member QList<RequestedData>
    #      QAbstractItemModelReplicaImplementation::m_requestedData
    self.uglySide.call(
        'ritual_set_39QAbstractItemModelReplicaImplementation15m_requestedD'
        'ata',
        self._valueOf(value),
    )

  @m_requestedHeaderData.SET
  def _setM_requestedHeaderData(
      self,
      value: QList[RequestedHeaderData],
  ) -> None:
    """
    Writes Qt's data member 'QList<RequestedHeaderData>
    QAbstractItemModelReplicaImplementation::m_requestedHeaderData'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import RequestedHeaderData
    if isinstance(value, (list, tuple)):
      value = QList[RequestedHeaderData](value)
    if not isinstance(value, QList[RequestedHeaderData]):
      raise TypeException(
          'm_requestedHeaderData', value, QList[RequestedHeaderData])
    #  writes the data member QList<RequestedHeaderData>
    #      QAbstractItemModelReplicaImplementation::m_requestedHeaderData
    self.uglySide.call(
        'ritual_set_39QAbstractItemModelReplicaImplementation21m_requestedH'
        'eaderData',
        self._valueOf(value),
    )

  @m_pendingRequests.SET
  def _setM_pendingRequests(
      self,
      value: QList[QRemoteObjectPendingCallWatcher],
  ) -> None:
    """
    Writes Qt's data member 'QList<QRemoteObjectPendingCallWatcher *>
    QAbstractItemModelReplicaImplementation::m_pendingRequests'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QRemoteObjectPendingCallWatcher
    if isinstance(value, (list, tuple)):
      value = QList[QRemoteObjectPendingCallWatcher](value)
    if not isinstance(value, QList[QRemoteObjectPendingCallWatcher]):
      raise TypeException(
          'm_pendingRequests', value, QList[QRemoteObjectPendingCallWatcher])
    #  writes the data member QList<QRemoteObjectPendingCallWatcher *>
    #      QAbstractItemModelReplicaImplementation::m_pendingRequests
    self.uglySide.call(
        'ritual_set_39QAbstractItemModelReplicaImplementation17m_pendingReq'
        'uests',
        self._valueOf(value),
    )

  @q.SET
  def _setQ(self, value: QAbstractItemModelReplica) -> None:
    """
    Writes Qt's data member 'QAbstractItemModelReplica *
    QAbstractItemModelReplicaImplementation::q'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QAbstractItemModelReplica
    if not isinstance(value, (QAbstractItemModelReplica, NoneType)):
      raise TypeException('q', value, QAbstractItemModelReplica, NoneType)
    #  writes the data member QAbstractItemModelReplica *
    #      QAbstractItemModelReplicaImplementation::q
    self.uglySide.call(
        'ritual_set_39QAbstractItemModelReplicaImplementation1q',
        self._addressOf(value),
    )

  @m_availableRoles.SET
  def _setM_availableRoles(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int>
    QAbstractItemModelReplicaImplementation::m_availableRoles'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('m_availableRoles', value, QList[int])
    #  writes the data member QList<int>
    #      QAbstractItemModelReplicaImplementation::m_availableRoles
    self.uglySide.call(
        'ritual_set_39QAbstractItemModelReplicaImplementation16m_availableR'
        'oles',
        self._valueOf(value),
    )

  @m_initialAction.SET
  def _setM_initialAction(
      self,
      value: QtRemoteObjects.InitialAction,
  ) -> None:
    """
    Writes Qt's data member 'QtRemoteObjects::InitialAction
    QAbstractItemModelReplicaImplementation::m_initialAction'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QtRemoteObjects.InitialAction):
      raise TypeException(
          'm_initialAction', value, QtRemoteObjects.InitialAction)
    #  writes the data member QtRemoteObjects::InitialAction
    #      QAbstractItemModelReplicaImplementation::m_initialAction
    self.uglySide.call(
        'ritual_set_39QAbstractItemModelReplicaImplementation15m_initialAct'
        'ion',
        value.value,
    )

  @m_initialFetchRolesHint.SET
  def _setM_initialFetchRolesHint(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int>
    QAbstractItemModelReplicaImplementation::m_initialFetchRolesHint'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('m_initialFetchRolesHint', value, QList[int])
    #  writes the data member QList<int>
    #      QAbstractItemModelReplicaImplementation::m_initialFetchRolesHint
    self.uglySide.call(
        'ritual_set_39QAbstractItemModelReplicaImplementation23m_initialFet'
        'chRolesHint',
        self._valueOf(value),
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
    - Qt's 'QAbstractItemModelReplicaImplementation::
      QAbstractItemModelReplicaImplementation()': leans on
      'qRegisterNormalizedMetaType_QIntHash(QByteArray const&)', which Qt's
      source does not mark for use from outside Qt and has no code for that
      could be taken.
    - Qt's 'QAbstractItemModelReplicaImplementation::
      QAbstractItemModelReplicaImplementation(QRemoteObjectNode *node, const
      QString &name)': leans on
      'qRegisterNormalizedMetaType_QIntHash(QByteArray const&)', which Qt's
      source does not mark for use from outside Qt and has no code for that
      could be taken.
    """
    raise NotImplementedError(
        "'QAbstractItemModelReplicaImplementation.__init__' has no cute "
        "function yet. Qt's "
        "'QAbstractItemModelReplicaImplementation::QAbstractItemModelReplica"
        "Implementation()': leans on "
        "'qRegisterNormalizedMetaType_QIntHash(QByteArray const&)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken. Qt's "
        "'QAbstractItemModelReplicaImplementation::QAbstractItemModelReplica"
        "Implementation(QRemoteObjectNode *node, const QString &name)': "
        "leans on 'qRegisterNormalizedMetaType_QIntHash(QByteArray "
        "const&)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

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

  def initialize(self) -> None:
    """
    Calls Qt's 'void QAbstractItemModelReplicaImplementation::initialize()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodelreplicaimplementation.html
    """
    #  void QAbstractItemModelReplicaImplementation::initialize()
    self.uglySide.call(
        'ritual_ZN39QAbstractItemModelReplicaImplementation10initializeEv',
    )

  @overload(
      QList[WAIT['QtPrivate.ModelIndex']],
      QList[WAIT['QtPrivate.ModelIndex']], QList[int],
  )
  def clearCache(
      self,
      start: QList[QtPrivate.ModelIndex],
      end: QList[QtPrivate.ModelIndex],
      roles: QList[int],
  ) -> bool:
    """
    Calls Qt's 'bool
    QAbstractItemModelReplicaImplementation::clearCache(const
    QtPrivate::IndexList &start, const QtPrivate::IndexList &end, const
    QList<int> &roles)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodelreplicaimplementation.html

    Parameters
    ----------

    start : QList[QtPrivate.ModelIndex]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    end : QList[QtPrivate.ModelIndex]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    roles : QList[int]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  bool QAbstractItemModelReplicaImplementation::clearCache(const
    #      QtPrivate::IndexList &start, const QtPrivate::IndexList &end,
    #      const QList<int> &roles)
    return self.uglySide.call(
        'ritual_ZN39QAbstractItemModelReplicaImplementation10clearCacheERK5'
        'QListIN9QtPrivate10ModelIndexEES5_RKS0_IiE',
        self._valueOf(start), self._valueOf(end), self._valueOf(roles),
    )

  def availableRolesChanged(self) -> None:
    """
    Calls Qt's 'void
    QAbstractItemModelReplicaImplementation::availableRolesChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodelreplicaimplementation.html
    """
    #  void QAbstractItemModelReplicaImplementation::availableRolesChanged()
    self.uglySide.call(
        'ritual_ZN39QAbstractItemModelReplicaImplementation21availableRoles'
        'ChangedEv',
    )

  @overload(
      QList[WAIT['QtPrivate.ModelIndex']],
      QList[WAIT['QtPrivate.ModelIndex']], QList[int],
  )
  def dataChanged(
      self,
      topLeft: QList[QtPrivate.ModelIndex],
      bottomRight: QList[QtPrivate.ModelIndex],
      roles: QList[int],
  ) -> None:
    """
    Calls Qt's 'void
    QAbstractItemModelReplicaImplementation::dataChanged(QtPrivate::IndexList
    topLeft, QtPrivate::IndexList bottomRight, QList<int> roles)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodelreplicaimplementation.html

    Parameters
    ----------

    topLeft : QList[QtPrivate.ModelIndex]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    bottomRight : QList[QtPrivate.ModelIndex]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    roles : QList[int]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QAbstractItemModelReplicaImplementation::dataChanged(QtPrivate::
    #      IndexList topLeft, QtPrivate::IndexList bottomRight, QList<int>
    #      roles)
    self.uglySide.call(
        'ritual_ZN39QAbstractItemModelReplicaImplementation11dataChangedE5Q'
        'ListIN9QtPrivate10ModelIndexEES3_S0_IiE',
        self._valueOf(topLeft), self._valueOf(bottomRight),
        self._valueOf(roles),
    )

  @overload(QList[WAIT['QtPrivate.ModelIndex']], int, int)
  def rowsInserted(
      self,
      parent: QList[QtPrivate.ModelIndex],
      first: int,
      last: int,
  ) -> None:
    """
    Calls Qt's 'void
    QAbstractItemModelReplicaImplementation::rowsInserted(QtPrivate::
    IndexList parent, int first, int last)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodelreplicaimplementation.html

    Parameters
    ----------

    parent : QList[QtPrivate.ModelIndex]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    first : int
      Passed on as it is.

    last : int
      Passed on as it is.
    """
    #  void QAbstractItemModelReplicaImplementation::rowsInserted(QtPrivate::
    #      IndexList parent, int first, int last)
    self.uglySide.call(
        'ritual_ZN39QAbstractItemModelReplicaImplementation12rowsInsertedE5'
        'QListIN9QtPrivate10ModelIndexEEii',
        self._valueOf(parent), first, last,
    )

  @overload(QList[WAIT['QtPrivate.ModelIndex']], int, int)
  def rowsRemoved(
      self,
      parent: QList[QtPrivate.ModelIndex],
      first: int,
      last: int,
  ) -> None:
    """
    Calls Qt's 'void
    QAbstractItemModelReplicaImplementation::rowsRemoved(QtPrivate::IndexList
    parent, int first, int last)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodelreplicaimplementation.html

    Parameters
    ----------

    parent : QList[QtPrivate.ModelIndex]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    first : int
      Passed on as it is.

    last : int
      Passed on as it is.
    """
    #  void QAbstractItemModelReplicaImplementation::rowsRemoved(QtPrivate::
    #      IndexList parent, int first, int last)
    self.uglySide.call(
        'ritual_ZN39QAbstractItemModelReplicaImplementation11rowsRemovedE5Q'
        'ListIN9QtPrivate10ModelIndexEEii',
        self._valueOf(parent), first, last,
    )

  @overload(
      QList[WAIT['QtPrivate.ModelIndex']], int, int,
      QList[WAIT['QtPrivate.ModelIndex']], int,
  )
  def rowsMoved(
      self,
      parent: QList[QtPrivate.ModelIndex],
      start: int,
      end: int,
      destination: QList[QtPrivate.ModelIndex],
      row: int,
  ) -> None:
    """
    Calls Qt's 'void
    QAbstractItemModelReplicaImplementation::rowsMoved(QtPrivate::IndexList
    parent, int start, int end, QtPrivate::IndexList destination, int row)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodelreplicaimplementation.html

    Parameters
    ----------

    parent : QList[QtPrivate.ModelIndex]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.

    destination : QList[QtPrivate.ModelIndex]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    row : int
      Passed on as it is.
    """
    #  void QAbstractItemModelReplicaImplementation::rowsMoved(QtPrivate::
    #      IndexList parent, int start, int end, QtPrivate::IndexList
    #      destination, int row)
    self.uglySide.call(
        'ritual_ZN39QAbstractItemModelReplicaImplementation9rowsMovedE5QLis'
        'tIN9QtPrivate10ModelIndexEEiiS3_i',
        self._valueOf(parent), start, end, self._valueOf(destination), row,
    )

  @overload(
      QList[WAIT['QtPrivate.ModelIndex']],
      QList[WAIT['QtPrivate.ModelIndex']],
  )
  def currentChanged(
      self,
      current: QList[QtPrivate.ModelIndex],
      previous: QList[QtPrivate.ModelIndex],
  ) -> None:
    """
    Calls Qt's 'void
    QAbstractItemModelReplicaImplementation::currentChanged(QtPrivate::
    IndexList current, QtPrivate::IndexList previous)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodelreplicaimplementation.html

    Parameters
    ----------

    current : QList[QtPrivate.ModelIndex]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    previous : QList[QtPrivate.ModelIndex]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QAbstractItemModelReplicaImplementation::currentChanged(
    #      QtPrivate::IndexList current, QtPrivate::IndexList previous)
    self.uglySide.call(
        'ritual_ZN39QAbstractItemModelReplicaImplementation14currentChanged'
        'E5QListIN9QtPrivate10ModelIndexEES3_',
        self._valueOf(current), self._valueOf(previous),
    )

  def modelReset(self) -> None:
    """
    Calls Qt's 'void QAbstractItemModelReplicaImplementation::modelReset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodelreplicaimplementation.html
    """
    #  void QAbstractItemModelReplicaImplementation::modelReset()
    self.uglySide.call(
        'ritual_ZN39QAbstractItemModelReplicaImplementation10modelResetEv',
    )

  @overload(Qt.Orientation, int, int)
  def headerDataChanged(self, a0: Qt.Orientation, a1: int, a2: int) -> None:
    """
    Calls Qt's 'void
    QAbstractItemModelReplicaImplementation::headerDataChanged(Qt::
    Orientation a0, int a1, int a2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodelreplicaimplementation.html

    Parameters
    ----------

    a0 : Qt.Orientation
      Passed on as its number.

    a1 : int
      Passed on as it is.

    a2 : int
      Passed on as it is.
    """
    #  void QAbstractItemModelReplicaImplementation::headerDataChanged(Qt::
    #      Orientation a0, int a1, int a2)
    self.uglySide.call(
        'ritual_ZN39QAbstractItemModelReplicaImplementation17headerDataChan'
        'gedEN2Qt11OrientationEii',
        a0.value, a1, a2,
    )

  @overload(QList[WAIT['QtPrivate.ModelIndex']], int, int)
  def columnsInserted(
      self,
      parent: QList[QtPrivate.ModelIndex],
      first: int,
      last: int,
  ) -> None:
    """
    Calls Qt's 'void
    QAbstractItemModelReplicaImplementation::columnsInserted(QtPrivate::
    IndexList parent, int first, int last)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodelreplicaimplementation.html

    Parameters
    ----------

    parent : QList[QtPrivate.ModelIndex]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    first : int
      Passed on as it is.

    last : int
      Passed on as it is.
    """
    #  void QAbstractItemModelReplicaImplementation::columnsInserted(
    #      QtPrivate::IndexList parent, int first, int last)
    self.uglySide.call(
        'ritual_ZN39QAbstractItemModelReplicaImplementation15columnsInserte'
        'dE5QListIN9QtPrivate10ModelIndexEEii',
        self._valueOf(parent), first, last,
    )

  @overload(
      QList[WAIT['QtPrivate.ModelIndex']],
      QAbstractItemModel.LayoutChangeHint,
  )
  def layoutChanged(
      self,
      parents: QList[QtPrivate.ModelIndex],
      hint: QAbstractItemModel.LayoutChangeHint,
  ) -> None:
    """
    Calls Qt's 'void
    QAbstractItemModelReplicaImplementation::layoutChanged(QtPrivate::
    IndexList parents, QAbstractItemModel::LayoutChangeHint hint)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodelreplicaimplementation.html

    Parameters
    ----------

    parents : QList[QtPrivate.ModelIndex]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    hint : QAbstractItemModel.LayoutChangeHint
      Passed on as its number.
    """
    #  void QAbstractItemModelReplicaImplementation::layoutChanged(
    #      QtPrivate::IndexList parents, QAbstractItemModel::LayoutChangeHint
    #      hint)
    self.uglySide.call(
        'ritual_ZN39QAbstractItemModelReplicaImplementation13layoutChangedE'
        '5QListIN9QtPrivate10ModelIndexEEN18QAbstractItemModel16LayoutChang'
        'eHintE',
        self._valueOf(parents), hint.value,
    )

  @overload(Qt.Orientation, int, int)
  def onHeaderDataChanged(
      self,
      orientation: Qt.Orientation,
      first: int,
      last: int,
  ) -> None:
    """
    Calls Qt's 'void
    QAbstractItemModelReplicaImplementation::onHeaderDataChanged(Qt::
    Orientation orientation, int first, int last)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodelreplicaimplementation.html

    Parameters
    ----------

    orientation : Qt.Orientation
      Passed on as its number.

    first : int
      Passed on as it is.

    last : int
      Passed on as it is.
    """
    #  void QAbstractItemModelReplicaImplementation::onHeaderDataChanged(Qt::
    #      Orientation orientation, int first, int last)
    self.uglySide.call(
        'ritual_ZN39QAbstractItemModelReplicaImplementation19onHeaderDataCh'
        'angedEN2Qt11OrientationEii',
        orientation.value, first, last,
    )

  @overload(
      QList[WAIT['QtPrivate.ModelIndex']],
      QList[WAIT['QtPrivate.ModelIndex']], QList[int],
  )
  def onDataChanged(
      self,
      start: QList[QtPrivate.ModelIndex],
      end: QList[QtPrivate.ModelIndex],
      roles: QList[int],
  ) -> None:
    """
    Calls Qt's 'void
    QAbstractItemModelReplicaImplementation::onDataChanged(const
    QtPrivate::IndexList &start, const QtPrivate::IndexList &end, const
    QList<int> &roles)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodelreplicaimplementation.html

    Parameters
    ----------

    start : QList[QtPrivate.ModelIndex]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    end : QList[QtPrivate.ModelIndex]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    roles : QList[int]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QAbstractItemModelReplicaImplementation::onDataChanged(const
    #      QtPrivate::IndexList &start, const QtPrivate::IndexList &end,
    #      const QList<int> &roles)
    self.uglySide.call(
        'ritual_ZN39QAbstractItemModelReplicaImplementation13onDataChangedE'
        'RK5QListIN9QtPrivate10ModelIndexEES5_RKS0_IiE',
        self._valueOf(start), self._valueOf(end), self._valueOf(roles),
    )

  @overload(QList[WAIT['QtPrivate.ModelIndex']], int, int)
  def onRowsInserted(
      self,
      parent: QList[QtPrivate.ModelIndex],
      start: int,
      end: int,
  ) -> None:
    """
    Calls Qt's 'void
    QAbstractItemModelReplicaImplementation::onRowsInserted(const
    QtPrivate::IndexList &parent, int start, int end)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodelreplicaimplementation.html

    Parameters
    ----------

    parent : QList[QtPrivate.ModelIndex]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.
    """
    #  void QAbstractItemModelReplicaImplementation::onRowsInserted(const
    #      QtPrivate::IndexList &parent, int start, int end)
    self.uglySide.call(
        'ritual_ZN39QAbstractItemModelReplicaImplementation14onRowsInserted'
        'ERK5QListIN9QtPrivate10ModelIndexEEii',
        self._valueOf(parent), start, end,
    )

  @overload(QList[WAIT['QtPrivate.ModelIndex']], int, int)
  def onRowsRemoved(
      self,
      parent: QList[QtPrivate.ModelIndex],
      start: int,
      end: int,
  ) -> None:
    """
    Calls Qt's 'void
    QAbstractItemModelReplicaImplementation::onRowsRemoved(const
    QtPrivate::IndexList &parent, int start, int end)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodelreplicaimplementation.html

    Parameters
    ----------

    parent : QList[QtPrivate.ModelIndex]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.
    """
    #  void QAbstractItemModelReplicaImplementation::onRowsRemoved(const
    #      QtPrivate::IndexList &parent, int start, int end)
    self.uglySide.call(
        'ritual_ZN39QAbstractItemModelReplicaImplementation13onRowsRemovedE'
        'RK5QListIN9QtPrivate10ModelIndexEEii',
        self._valueOf(parent), start, end,
    )

  @overload(QList[WAIT['QtPrivate.ModelIndex']], int, int)
  def onColumnsInserted(
      self,
      parent: QList[QtPrivate.ModelIndex],
      start: int,
      end: int,
  ) -> None:
    """
    Calls Qt's 'void
    QAbstractItemModelReplicaImplementation::onColumnsInserted(const
    QtPrivate::IndexList &parent, int start, int end)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodelreplicaimplementation.html

    Parameters
    ----------

    parent : QList[QtPrivate.ModelIndex]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.
    """
    #  void QAbstractItemModelReplicaImplementation::onColumnsInserted(const
    #      QtPrivate::IndexList &parent, int start, int end)
    self.uglySide.call(
        'ritual_ZN39QAbstractItemModelReplicaImplementation17onColumnsInser'
        'tedERK5QListIN9QtPrivate10ModelIndexEEii',
        self._valueOf(parent), start, end,
    )

  @overload(
      QList[WAIT['QtPrivate.ModelIndex']], int, int,
      QList[WAIT['QtPrivate.ModelIndex']], int,
  )
  def onRowsMoved(
      self,
      srcParent: QList[QtPrivate.ModelIndex],
      srcRow: int,
      count: int,
      destParent: QList[QtPrivate.ModelIndex],
      destRow: int,
  ) -> None:
    """
    Calls Qt's 'void
    QAbstractItemModelReplicaImplementation::onRowsMoved(QtPrivate::IndexList
    srcParent, int srcRow, int count, QtPrivate::IndexList destParent, int
    destRow)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodelreplicaimplementation.html

    Parameters
    ----------

    srcParent : QList[QtPrivate.ModelIndex]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    srcRow : int
      Passed on as it is.

    count : int
      Passed on as it is.

    destParent : QList[QtPrivate.ModelIndex]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    destRow : int
      Passed on as it is.
    """
    #  void QAbstractItemModelReplicaImplementation::onRowsMoved(QtPrivate::
    #      IndexList srcParent, int srcRow, int count, QtPrivate::IndexList
    #      destParent, int destRow)
    self.uglySide.call(
        'ritual_ZN39QAbstractItemModelReplicaImplementation11onRowsMovedE5Q'
        'ListIN9QtPrivate10ModelIndexEEiiS3_i',
        self._valueOf(srcParent), srcRow, count, self._valueOf(destParent),
        destRow,
    )

  @overload(
      QList[WAIT['QtPrivate.ModelIndex']],
      QList[WAIT['QtPrivate.ModelIndex']],
  )
  def onCurrentChanged(
      self,
      current: QList[QtPrivate.ModelIndex],
      previous: QList[QtPrivate.ModelIndex],
  ) -> None:
    """
    Calls Qt's 'void
    QAbstractItemModelReplicaImplementation::onCurrentChanged(QtPrivate::
    IndexList current, QtPrivate::IndexList previous)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodelreplicaimplementation.html

    Parameters
    ----------

    current : QList[QtPrivate.ModelIndex]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    previous : QList[QtPrivate.ModelIndex]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QAbstractItemModelReplicaImplementation::onCurrentChanged(
    #      QtPrivate::IndexList current, QtPrivate::IndexList previous)
    self.uglySide.call(
        'ritual_ZN39QAbstractItemModelReplicaImplementation16onCurrentChang'
        'edE5QListIN9QtPrivate10ModelIndexEES3_',
        self._valueOf(current), self._valueOf(previous),
    )

  def onModelReset(self) -> None:
    """
    Calls Qt's 'void
    QAbstractItemModelReplicaImplementation::onModelReset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodelreplicaimplementation.html
    """
    #  void QAbstractItemModelReplicaImplementation::onModelReset()
    self.uglySide.call(
        'ritual_ZN39QAbstractItemModelReplicaImplementation12onModelResetEv',
    )

  @overload(QRemoteObjectPendingCallWatcher)
  @overload(NoneType)
  def requestedData(
      self,
      qobject: Optional[QRemoteObjectPendingCallWatcher],
  ) -> None:
    """
    Calls Qt's 'void QAbstractItemModelReplicaImplementation::requestedData(
    QRemoteObjectPendingCallWatcher *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodelreplicaimplementation.html

    Parameters
    ----------

    qobject : Optional[QRemoteObjectPendingCallWatcher]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstractItemModelReplicaImplementation::requestedData(
    #      QRemoteObjectPendingCallWatcher *a0)
    self.uglySide.call(
        'ritual_ZN39QAbstractItemModelReplicaImplementation13requestedDataE'
        'P31QRemoteObjectPendingCallWatcher',
        self._addressOf(qobject),
    )

  @overload(QRemoteObjectPendingCallWatcher)
  @overload(NoneType)
  def requestedHeaderData(
      self,
      qobject: Optional[QRemoteObjectPendingCallWatcher],
  ) -> None:
    """
    Calls Qt's 'void
    QAbstractItemModelReplicaImplementation::requestedHeaderData(
    QRemoteObjectPendingCallWatcher *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodelreplicaimplementation.html

    Parameters
    ----------

    qobject : Optional[QRemoteObjectPendingCallWatcher]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstractItemModelReplicaImplementation::requestedHeaderData(
    #      QRemoteObjectPendingCallWatcher *a0)
    self.uglySide.call(
        'ritual_ZN39QAbstractItemModelReplicaImplementation19requestedHeade'
        'rDataEP31QRemoteObjectPendingCallWatcher',
        self._addressOf(qobject),
    )

  def init(self) -> None:
    """
    Calls Qt's 'void QAbstractItemModelReplicaImplementation::init()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodelreplicaimplementation.html#init
    """
    #  void QAbstractItemModelReplicaImplementation::init()
    self.uglySide.call(
        'ritual_ZN39QAbstractItemModelReplicaImplementation4initEv',
    )

  def fetchPendingData(self) -> None:
    """
    Calls Qt's 'void
    QAbstractItemModelReplicaImplementation::fetchPendingData()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodelreplicaimplementation.html
    """
    #  void QAbstractItemModelReplicaImplementation::fetchPendingData()
    self.uglySide.call(
        'ritual_ZN39QAbstractItemModelReplicaImplementation16fetchPendingDa'
        'taEv',
    )

  def fetchPendingHeaderData(self) -> None:
    """
    Calls Qt's 'void
    QAbstractItemModelReplicaImplementation::fetchPendingHeaderData()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodelreplicaimplementation.html
    """
    #  void QAbstractItemModelReplicaImplementation::fetchPendingHeaderData()
    self.uglySide.call(
        'ritual_ZN39QAbstractItemModelReplicaImplementation22fetchPendingHe'
        'aderDataEv',
    )

  @overload(QRemoteObjectPendingCallWatcher)
  @overload(NoneType)
  def handleInitDone(
      self,
      watcher: Optional[QRemoteObjectPendingCallWatcher],
  ) -> None:
    """
    Calls Qt's 'void QAbstractItemModelReplicaImplementation::handleInitDone(
    QRemoteObjectPendingCallWatcher *watcher)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodelreplicaimplementation.html

    Parameters
    ----------

    watcher : Optional[QRemoteObjectPendingCallWatcher]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstractItemModelReplicaImplementation::handleInitDone(
    #      QRemoteObjectPendingCallWatcher *watcher)
    self.uglySide.call(
        'ritual_ZN39QAbstractItemModelReplicaImplementation14handleInitDone'
        'EP31QRemoteObjectPendingCallWatcher',
        self._addressOf(watcher),
    )

  @overload(QRemoteObjectPendingCallWatcher)
  @overload(NoneType)
  def handleModelResetDone(
      self,
      watcher: Optional[QRemoteObjectPendingCallWatcher],
  ) -> None:
    """
    Calls Qt's 'void
    QAbstractItemModelReplicaImplementation::handleModelResetDone(
    QRemoteObjectPendingCallWatcher *watcher)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodelreplicaimplementation.html

    Parameters
    ----------

    watcher : Optional[QRemoteObjectPendingCallWatcher]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstractItemModelReplicaImplementation::handleModelResetDone(
    #      QRemoteObjectPendingCallWatcher *watcher)
    self.uglySide.call(
        'ritual_ZN39QAbstractItemModelReplicaImplementation20handleModelRes'
        'etDoneEP31QRemoteObjectPendingCallWatcher',
        self._addressOf(watcher),
    )

  @overload(QRemoteObjectPendingCallWatcher)
  @overload(NoneType)
  def handleSizeDone(
      self,
      watcher: Optional[QRemoteObjectPendingCallWatcher],
  ) -> None:
    """
    Calls Qt's 'void QAbstractItemModelReplicaImplementation::handleSizeDone(
    QRemoteObjectPendingCallWatcher *watcher)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodelreplicaimplementation.html

    Parameters
    ----------

    watcher : Optional[QRemoteObjectPendingCallWatcher]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstractItemModelReplicaImplementation::handleSizeDone(
    #      QRemoteObjectPendingCallWatcher *watcher)
    self.uglySide.call(
        'ritual_ZN39QAbstractItemModelReplicaImplementation14handleSizeDone'
        'EP31QRemoteObjectPendingCallWatcher',
        self._addressOf(watcher),
    )

  @overload(QModelIndex, QModelIndex)
  def onReplicaCurrentChanged(
      self,
      current: QModelIndex,
      previous: QModelIndex,
  ) -> None:
    """
    Calls Qt's 'void
    QAbstractItemModelReplicaImplementation::onReplicaCurrentChanged(const
    QModelIndex &current, const QModelIndex &previous)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodelreplicaimplementation.html

    Parameters
    ----------

    current : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    previous : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  void QAbstractItemModelReplicaImplementation::onReplicaCurrentChanged(
    #      const QModelIndex &current, const QModelIndex &previous)
    self.uglySide.call(
        'ritual_ZN39QAbstractItemModelReplicaImplementation23onReplicaCurre'
        'ntChangedERK11QModelIndexS2_',
        self._valueOf(current), self._valueOf(previous),
    )

  @overload(WAIT['QtPrivate.IndexValuePair'], QList[int])
  def fillCache(
      self,
      pair: QtPrivate.IndexValuePair,
      roles: QList[int],
  ) -> None:
    """
    Calls Qt's 'void QAbstractItemModelReplicaImplementation::fillCache(const
    QtPrivate::IndexValuePair &pair, const QList<int> &roles)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodelreplicaimplementation.html

    Parameters
    ----------

    pair : QtPrivate.IndexValuePair
      Passed on as a value: Qt reads the C++ QtPrivate::IndexValuePair, which
      stays Python's own.

    roles : QList[int]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QAbstractItemModelReplicaImplementation::fillCache(const
    #      QtPrivate::IndexValuePair &pair, const QList<int> &roles)
    self.uglySide.call(
        'ritual_ZN39QAbstractItemModelReplicaImplementation9fillCacheERKN9Q'
        'tPrivate14IndexValuePairERK5QListIiE',
        self._valueOf(pair), self._valueOf(roles),
    )

  @overload(
      QList[WAIT['QtPrivate.ModelIndex']],
      QAbstractItemModel.LayoutChangeHint,
  )
  def onLayoutChanged(
      self,
      parents: QList[QtPrivate.ModelIndex],
      hint: QAbstractItemModel.LayoutChangeHint,
  ) -> None:
    """
    Calls Qt's 'void
    QAbstractItemModelReplicaImplementation::onLayoutChanged(const
    QtPrivate::IndexList &parents, QAbstractItemModel::LayoutChangeHint
    hint)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractitemmodelreplicaimplementation.html

    Parameters
    ----------

    parents : QList[QtPrivate.ModelIndex]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    hint : QAbstractItemModel.LayoutChangeHint
      Passed on as its number.
    """
    #  void QAbstractItemModelReplicaImplementation::onLayoutChanged(const
    #      QtPrivate::IndexList &parents,
    #      QAbstractItemModel::LayoutChangeHint hint)
    self.uglySide.call(
        'ritual_ZN39QAbstractItemModelReplicaImplementation15onLayoutChange'
        'dERK5QListIN9QtPrivate10ModelIndexEEN18QAbstractItemModel16LayoutC'
        'hangeHintE',
        self._valueOf(parents), hint.value,
    )

  @staticmethod
  def doModelReset(*__, **_) -> Never:
    """
    Qt's 'QRemoteObjectPendingCallWatcher
    *QAbstractItemModelReplicaImplementation::doModelReset()': leans on
    'qRegisterNormalizedMetaType_QtPrivate__IndexList(QByteArray const&)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QAbstractItemModelReplicaImplementation.doModelReset' has no cute "
        "function yet. Qt's 'QRemoteObjectPendingCallWatcher "
        "*QAbstractItemModelReplicaImplementation::doModelReset()': leans "
        "on 'qRegisterNormalizedMetaType_QtPrivate__IndexList(QByteArray "
        "const&)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def initializeModelConnections(*__, **_) -> Never:
    """
    Qt's 'void
    QAbstractItemModelReplicaImplementation::initializeModelConnections()':
    leans on 'qRegisterNormalizedMetaType_Qt__Orientation(QByteArray
    const&)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QAbstractItemModelReplicaImplementation.initializeModelConnections"
        "' has no cute function yet. Qt's 'void "
        "QAbstractItemModelReplicaImplementation::initializeModelConnections"
        "()': leans on "
        "'qRegisterNormalizedMetaType_Qt__Orientation(QByteArray const&)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def registerMetatypes(*__, **_) -> Never:
    """
    Qt's 'void QAbstractItemModelReplicaImplementation::registerMetatypes()':
    leans on 'qRegisterNormalizedMetaType_QIntHash(QByteArray const&)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QAbstractItemModelReplicaImplementation.registerMetatypes' has no "
        "cute function yet. Qt's 'void "
        "QAbstractItemModelReplicaImplementation::registerMetatypes()': "
        "leans on 'qRegisterNormalizedMetaType_QIntHash(QByteArray "
        "const&)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def replicaCacheRequest(*__, **_) -> Never:
    """
    Qt's 'QRemoteObjectPendingReply<QtPrivate::MetaAndDataEntries>
    QAbstractItemModelReplicaImplementation::replicaCacheRequest(size_t size,
    QList<int> roles)': leans on
    'QAbstractItemModelReplicaImplementation::staticMetaObject', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QAbstractItemModelReplicaImplementation.replicaCacheRequest' has "
        "no cute function yet. Qt's "
        "'QRemoteObjectPendingReply<QtPrivate::MetaAndDataEntries> "
        "QAbstractItemModelReplicaImplementation::replicaCacheRequest(size_t"
        " size, QList<int> roles)': leans on "
        "'QAbstractItemModelReplicaImplementation::staticMetaObject', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def replicaHeaderRequest(*__, **_) -> Never:
    """
    Qt's 'QRemoteObjectPendingReply<QVariantList>
    QAbstractItemModelReplicaImplementation::replicaHeaderRequest(QList<Qt::
    Orientation> orientations, QList<int> sections, QList<int> roles)': leans
    on 'qRegisterNormalizedMetaType_Qt__Orientation(QByteArray const&)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QAbstractItemModelReplicaImplementation.replicaHeaderRequest' has "
        "no cute function yet. Qt's "
        "'QRemoteObjectPendingReply<QVariantList> "
        "QAbstractItemModelReplicaImplementation::replicaHeaderRequest(QList"
        "<Qt::Orientation> orientations, QList<int> sections, QList<int> "
        "roles)': leans on "
        "'qRegisterNormalizedMetaType_Qt__Orientation(QByteArray const&)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def replicaRowRequest(*__, **_) -> Never:
    """
    Qt's 'QRemoteObjectPendingReply<QtPrivate::DataEntries>
    QAbstractItemModelReplicaImplementation::replicaRowRequest(QtPrivate::
    IndexList start, QtPrivate::IndexList end, QList<int> roles)': leans on
    'qRegisterNormalizedMetaType_QtPrivate__IndexList(QByteArray const&)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QAbstractItemModelReplicaImplementation.replicaRowRequest' has no "
        "cute function yet. Qt's "
        "'QRemoteObjectPendingReply<QtPrivate::DataEntries> "
        "QAbstractItemModelReplicaImplementation::replicaRowRequest(QtPrivat"
        "e::IndexList start, QtPrivate::IndexList end, QList<int> roles)': "
        "leans on "
        "'qRegisterNormalizedMetaType_QtPrivate__IndexList(QByteArray "
        "const&)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def replicaSetCurrentIndex(*__, **_) -> Never:
    """
    Qt's 'void
    QAbstractItemModelReplicaImplementation::replicaSetCurrentIndex(
    QtPrivate::IndexList index, QItemSelectionModel::SelectionFlags
    command)': leans on
    'qRegisterNormalizedMetaType_QtPrivate__IndexList(QByteArray const&)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QAbstractItemModelReplicaImplementation.replicaSetCurrentIndex' "
        "has no cute function yet. Qt's 'void "
        "QAbstractItemModelReplicaImplementation::replicaSetCurrentIndex(QtP"
        "rivate::IndexList index, QItemSelectionModel::SelectionFlags "
        "command)': leans on "
        "'qRegisterNormalizedMetaType_QtPrivate__IndexList(QByteArray "
        "const&)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def replicaSetData(*__, **_) -> Never:
    """
    Qt's 'void
    QAbstractItemModelReplicaImplementation::replicaSetData(QtPrivate::
    IndexList index, const QVariant &value, int role)': leans on
    'qRegisterNormalizedMetaType_QtPrivate__IndexList(QByteArray const&)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QAbstractItemModelReplicaImplementation.replicaSetData' has no "
        "cute function yet. Qt's 'void "
        "QAbstractItemModelReplicaImplementation::replicaSetData(QtPrivate::"
        "IndexList index, const QVariant &value, int role)': leans on "
        "'qRegisterNormalizedMetaType_QtPrivate__IndexList(QByteArray "
        "const&)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def replicaSizeRequest(*__, **_) -> Never:
    """
    Qt's 'QRemoteObjectPendingReply<QSize>
    QAbstractItemModelReplicaImplementation::replicaSizeRequest(QtPrivate::
    IndexList parentList)': leans on
    'qRegisterNormalizedMetaType_QtPrivate__IndexList(QByteArray const&)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QAbstractItemModelReplicaImplementation.replicaSizeRequest' has "
        "no cute function yet. Qt's 'QRemoteObjectPendingReply<QSize> "
        "QAbstractItemModelReplicaImplementation::replicaSizeRequest(QtPriva"
        "te::IndexList parentList)': leans on "
        "'qRegisterNormalizedMetaType_QtPrivate__IndexList(QByteArray "
        "const&)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def roleNames(*__, **_) -> Never:
    """
    Qt's 'QHash<int, QByteArray>
    QAbstractItemModelReplicaImplementation::roleNames() const': leans on
    'qRegisterNormalizedMetaType_QIntHash(QByteArray const&)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QAbstractItemModelReplicaImplementation.roleNames' has no cute "
        "function yet. Qt's 'QHash<int, QByteArray> "
        "QAbstractItemModelReplicaImplementation::roleNames() const': leans "
        "on 'qRegisterNormalizedMetaType_QIntHash(QByteArray const&)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def setModel(*__, **_) -> Never:
    """
    Qt's 'void QAbstractItemModelReplicaImplementation::setModel(
    QAbstractItemModelReplica *model)': leans on
    'qRegisterNormalizedMetaType_QtPrivate__IndexList(QByteArray const&)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QAbstractItemModelReplicaImplementation.setModel' has no cute "
        "function yet. Qt's 'void "
        "QAbstractItemModelReplicaImplementation::setModel(QAbstractItemMode"
        "lReplica *model)': leans on "
        "'qRegisterNormalizedMetaType_QtPrivate__IndexList(QByteArray "
        "const&)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")
