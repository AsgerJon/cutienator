"""
QQmlDelegateModelPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlModels/6.12.0/QtQmlModels/private/qqmldelegatemodel_p_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQmlDelegateModelPrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QList, QMetaObject, QObjectPrivate
from . import QQmlDelegateModelGroupEmitter, QQmlListCompositor

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QObject
  from ..QtQml import QQmlComponent
  from . import QQDMIncubationTask, QQmlChangeSet, QQmlDelegateModel
  from . import QQmlDelegateModelGroup, QQmlDelegateModelItem, QQuickPackage
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']
  QQDMIncubationTask = WAIT['QQDMIncubationTask']
  QQmlChangeSet = WAIT['QQmlChangeSet']
  QQmlDelegateModel = WAIT['QQmlDelegateModel']
  QQmlDelegateModelGroup = WAIT['QQmlDelegateModelGroup']
  QQmlDelegateModelItem = WAIT['QQmlDelegateModelItem']
  QQuickPackage = WAIT['QQuickPackage']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlDelegateModelPrivate(QObjectPrivate, QQmlDelegateModelGroupEmitter):
  """
  The cute side of Qt's QQmlDelegateModelPrivate: a plain Python object
  standing in front of one C++ QQmlDelegateModelPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QQmlDelegateModelPrivate
  is built on Qt's QObjectPrivate, and has everything that class has. It is
  built on the cute 'QQmlDelegateModelGroupEmitter' as well, as Qt's
  QQmlDelegateModelPrivate is built on Qt's QQmlDelegateModelGroupEmitter
  too, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlDelegateModelPrivate that has a ritual and that
  Python can call so far, 22 names in all: 'q_func', 'get', 'init',
  'connectToAbstractItemModel', 'disconnectFromAbstractItemModel',
  'requestMoreIfNecessary', 'emitCreatedPackage', 'emitInitPackage',
  'emitCreatedItem', 'emitInitItem', 'emitDestroyingPackage',
  'emitDestroyingItem', 'destroyCacheItem', 'drainReusableItemsPool',
  'resolveDelegate', 'emitModelUpdated', 'adaptorModelCount', 'group_append',
  'group_count', 'group_at', 'releaseIncubator', 'setInitialState'. None can
  be made from Python: one comes out of a function of another class that
  gives one back. The data members of Qt's QQmlDelegateModelPrivate that
  Python can read are attributes, 19 in all: 'm_compositor',
  'm_delegateChooser', 'm_delegateChooserChanged', 'm_context', 'm_parts',
  'm_cache', 'm_reusableItemsPool', 'm_finishedIncubating', 'm_watchedRoles',
  'm_filterGroup', 'm_count', 'm_groupCount', 'm_compositorGroup',
  'm_complete', 'm_delegateValidated', 'm_reset', 'm_transaction',
  'm_incubatorCleanupScheduled', 'm_waitingToFetchMore'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQmlDelegateModel *QQmlDelegateModelPrivate::q_func() const':
    takes in Python what 'QQmlDelegateModel
    *QQmlDelegateModelPrivate::q_func()' takes.
  - Qt's 'QQmlDelegateModelPrivate::~QQmlDelegateModelPrivate()': the
    destructor: Python never removes a C++ QQmlDelegateModelPrivate.
  - Qt's 'void QQmlDelegateModelPrivate::itemsInserted(const
    QList<Compositor::Insert> &inserts,
    QVarLengthArray<QList<QQmlChangeSet::Change>,
    Compositor::MaximumGroupCount> *translatedInserts, QHash<int,
    QList<QQmlDelegateModelItem *>> *movedItems)': names
    'QList<Compositor::Insert>', which has no cute class yet.
  - Qt's 'void QQmlDelegateModelPrivate::itemsInserted(const
    QList<Compositor::Insert> &inserts)': names 'QList<Compositor::Insert>',
    which has no cute class yet.
  - Qt's 'void QQmlDelegateModelPrivate::itemsChanged(const
    QList<Compositor::Change> &changes)': names 'QList<Compositor::Change>',
    which has no cute class yet.
  - Qt's 'writes the data member QPointer<QQmlContext>
    QQmlDelegateModelPrivate::m_context': a data member of a type Python has
    no way to hand over yet.

  What has no ritual
  ------------------

  19 of the 46 functions Qt declares: 14 leans on 'QQmlListCompositor; 2
  leans on 'QQmlDelegateModelAttached; 1 cannot be called and cannot be
  called through the meta-object and cannot be copied; 1 leans on
  'non-virtual thunk to QQmlDelegateModelPrivate; 1 leans on 'QQmlPartsModel.

  What to expect
  --------------

  - The C++ QQmlDelegateModelPrivate is created at the first use, not by
    'QQmlDelegateModelPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlDelegateModelPrivate.
  - Each name of Qt's QQmlDelegateModelPrivate that has no cute function yet,
    '__init__', 'addCacheItem', 'addGroups', 'connectModel',
    'delegateChanged', 'emitChanges', 'incubatorStatusChanged', 'insert',
    'itemsChanged', 'itemsInserted', 'itemsMoved', 'itemsRemoved', 'object',
    'release', 'removeCacheItem', 'removeGroups', 'reuseItem', 'setGroups',
    'updateFilterGroup', 'variantValue', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QQmlDelegateModelPrivate, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class InsertionResult(CuteNum, scoped=True):
    """
    The enum 'QQmlDelegateModelPrivate::InsertionResult' of Qt, with the 3
    names Qt gives in it. C++ keeps these names inside the enum, so the class
    that holds the enum does not have them.
    """

    Success = Kee[int](0)
    Error = Kee[int](1)
    Retry = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQmlDelegateModel)
  @overload(NoneType)
  def get(
      m: Optional[QQmlDelegateModel],
  ) -> Optional[QQmlDelegateModelPrivate]:
    """
    Calls Qt's 'QQmlDelegateModelPrivate
    *QQmlDelegateModelPrivate::get(QQmlDelegateModel *m)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldelegatemodelprivate.html#get

    Parameters
    ----------

    m : Optional[QQmlDelegateModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQmlDelegateModelPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlDelegateModelPrivate
    #      *QQmlDelegateModelPrivate::get(QQmlDelegateModel *m)
    address = Rituals.callFrom(
        'QtQmlModels',
        'ritual_ZN24QQmlDelegateModelPrivate3getEP17QQmlDelegateModel',
        CuteMixin._addressOf(m),
    )
    return QQmlDelegateModelPrivate._cuteAt(address)

  @staticmethod
  @overload(int, QQmlDelegateModelGroup)
  @overload(int, NoneType)
  @overload(NoneType, QQmlDelegateModelGroup)
  @overload(NoneType, NoneType)
  def group_append(
      property: Optional[int],
      group: Optional[QQmlDelegateModelGroup],
  ) -> None:
    """
    Calls Qt's 'void QQmlDelegateModelPrivate::group_append(
    QQmlListProperty<QQmlDelegateModelGroup> *property,
    QQmlDelegateModelGroup *group)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelprivate.html#group_append

    Parameters
    ----------

    property : Optional[int]
      The address of a 'QQmlListProperty<QQmlDelegateModelGroup>', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    group : Optional[QQmlDelegateModelGroup]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlDelegateModelPrivate::group_append(
    #      QQmlListProperty<QQmlDelegateModelGroup> *property,
    #      QQmlDelegateModelGroup *group)
    Rituals.callFrom(
        'QtQmlModels',
        'ritual_ZN24QQmlDelegateModelPrivate12group_appendEP16QQmlListPrope'
        'rtyI22QQmlDelegateModelGroupEPS1_',
        property, CuteMixin._addressOf(group),
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def group_count(property: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype QQmlDelegateModelPrivate::group_count(
    QQmlListProperty<QQmlDelegateModelGroup> *property)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelprivate.html#group_count

    Parameters
    ----------

    property : Optional[int]
      The address of a 'QQmlListProperty<QQmlDelegateModelGroup>', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  qsizetype QQmlDelegateModelPrivate::group_count(
    #      QQmlListProperty<QQmlDelegateModelGroup> *property)
    return Rituals.callFrom(
        'QtQmlModels',
        'ritual_ZN24QQmlDelegateModelPrivate11group_countEP16QQmlListProper'
        'tyI22QQmlDelegateModelGroupE',
        property,
    )

  @staticmethod
  @overload(int, int)
  @overload(NoneType, int)
  def group_at(
      property: Optional[int],
      index: int,
  ) -> Optional[QQmlDelegateModelGroup]:
    """
    Calls Qt's 'QQmlDelegateModelGroup *QQmlDelegateModelPrivate::group_at(
    QQmlListProperty<QQmlDelegateModelGroup> *property, qsizetype index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelprivate.html#group_at

    Parameters
    ----------

    property : Optional[int]
      The address of a 'QQmlListProperty<QQmlDelegateModelGroup>', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QQmlDelegateModelGroup]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlDelegateModelGroup *QQmlDelegateModelPrivate::group_at(
    #      QQmlListProperty<QQmlDelegateModelGroup> *property, qsizetype
    #      index)
    address = Rituals.callFrom(
        'QtQmlModels',
        'ritual_ZN24QQmlDelegateModelPrivate8group_atEP16QQmlListPropertyI2'
        '2QQmlDelegateModelGroupEx',
        property, index,
    )
    from . import QQmlDelegateModelGroup
    return QQmlDelegateModelGroup._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlDelegateModelPrivate'

  #  Qt's QQmlDelegateModelPrivate is built on more than one class. The part
  #  of a C++ QQmlDelegateModelPrivate that belongs to a class after the
  #  first begins somewhere inside the object, and the ritual named for that
  #  class gives where; see 'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QQmlDelegateModelGroupEmitter':
          'ritual_cast_QQmlDelegateModelPrivate_QQmlDelegateModelGroupEmitter',
  }

  #  A C++ QQmlDelegateModelPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlDelegateModelPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlDelegateModelPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_compositor = Field()
  m_delegateChooser = Field()
  m_delegateChooserChanged = Field()
  m_context = Field()
  m_parts = Field()
  m_cache = Field()
  m_reusableItemsPool = Field()
  m_finishedIncubating = Field()
  m_watchedRoles = Field()
  m_filterGroup = Field()
  m_count = Field()
  m_groupCount = Field()
  m_compositorGroup = Field()
  m_complete = Field()
  m_delegateValidated = Field()
  m_reset = Field()
  m_transaction = Field()
  m_incubatorCleanupScheduled = Field()
  m_waitingToFetchMore = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_compositor.GET
  def _getM_compositor(self) -> QQmlListCompositor:
    """
    Reads Qt's data member 'QQmlListCompositor
    QQmlDelegateModelPrivate::m_compositor' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlDelegateModelPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QQmlListCompositor
    #      QQmlDelegateModelPrivate::m_compositor
    address = self.uglySide.call(
        'ritual_get_24QQmlDelegateModelPrivate12m_compositor',
    )
    return QQmlListCompositor._cuteInside(address, self)

  @m_delegateChooser.GET
  def _getM_delegateChooser(self) -> Optional[QQmlAbstractDelegateComponent]:
    """
    Reads Qt's data member 'QQmlAbstractDelegateComponent *
    QQmlDelegateModelPrivate::m_delegateChooser'.
    """
    #  reads the data member QQmlAbstractDelegateComponent *
    #      QQmlDelegateModelPrivate::m_delegateChooser
    address = self.uglySide.call(
        'ritual_get_24QQmlDelegateModelPrivate17m_delegateChooser',
    )
    from . import QQmlAbstractDelegateComponent
    return QQmlAbstractDelegateComponent._cuteAt(address)

  @m_delegateChooserChanged.GET
  def _getM_delegateChooserChanged(self) -> QMetaObject.Connection:
    """
    Reads Qt's data member 'QMetaObject::Connection
    QQmlDelegateModelPrivate::m_delegateChooserChanged' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQmlDelegateModelPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QMetaObject::Connection
    #      QQmlDelegateModelPrivate::m_delegateChooserChanged
    address = self.uglySide.call(
        'ritual_get_24QQmlDelegateModelPrivate24m_delegateChooserChanged',
    )
    return QMetaObject.Connection._cuteInside(address, self)

  @m_context.GET
  def _getM_context(self) -> Optional[QQmlContext]:
    """
    Reads Qt's data member 'QPointer<QQmlContext>
    QQmlDelegateModelPrivate::m_context'.
    """
    #  reads the data member QPointer<QQmlContext>
    #      QQmlDelegateModelPrivate::m_context
    address = self.uglySide.call(
        'ritual_get_24QQmlDelegateModelPrivate9m_context',
    )
    from ..QtQml import QQmlContext
    return QQmlContext._cuteAt(address)

  @m_parts.GET
  def _getM_parts(self) -> Optional[QQmlDelegateModelParts]:
    """
    Reads Qt's data member 'QQmlDelegateModelParts *
    QQmlDelegateModelPrivate::m_parts'.
    """
    #  reads the data member QQmlDelegateModelParts *
    #      QQmlDelegateModelPrivate::m_parts
    address = self.uglySide.call(
        'ritual_get_24QQmlDelegateModelPrivate7m_parts',
    )
    from . import QQmlDelegateModelParts
    return QQmlDelegateModelParts._cuteAt(address)

  @m_cache.GET
  def _getM_cache(self) -> QList[QQmlDelegateModelItem]:
    """
    Reads Qt's data member 'QList<QQmlDelegateModelItem *>
    QQmlDelegateModelPrivate::m_cache' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQmlDelegateModelPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQmlDelegateModelItem *>
    #      QQmlDelegateModelPrivate::m_cache
    address = self.uglySide.call(
        'ritual_get_24QQmlDelegateModelPrivate7m_cache',
    )
    from . import QQmlDelegateModelItem
    return QList[QQmlDelegateModelItem]._cuteInside(address, self)

  @m_reusableItemsPool.GET
  def _getM_reusableItemsPool(self) -> QQmlReusableDelegateModelItemsPool:
    """
    Reads Qt's data member 'QQmlReusableDelegateModelItemsPool
    QQmlDelegateModelPrivate::m_reusableItemsPool' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlDelegateModelPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QQmlReusableDelegateModelItemsPool
    #      QQmlDelegateModelPrivate::m_reusableItemsPool
    address = self.uglySide.call(
        'ritual_get_24QQmlDelegateModelPrivate19m_reusableItemsPool',
    )
    from . import QQmlReusableDelegateModelItemsPool
    return QQmlReusableDelegateModelItemsPool._cuteInside(address, self)

  @m_finishedIncubating.GET
  def _getM_finishedIncubating(self) -> QList[QQDMIncubationTask]:
    """
    Reads Qt's data member 'QList<QQDMIncubationTask *>
    QQmlDelegateModelPrivate::m_finishedIncubating' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlDelegateModelPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQDMIncubationTask *>
    #      QQmlDelegateModelPrivate::m_finishedIncubating
    address = self.uglySide.call(
        'ritual_get_24QQmlDelegateModelPrivate20m_finishedIncubating',
    )
    from . import QQDMIncubationTask
    return QList[QQDMIncubationTask]._cuteInside(address, self)

  @m_watchedRoles.GET
  def _getM_watchedRoles(self) -> QList[QByteArray]:
    """
    Reads Qt's data member 'QList<QByteArray>
    QQmlDelegateModelPrivate::m_watchedRoles' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlDelegateModelPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QByteArray>
    #      QQmlDelegateModelPrivate::m_watchedRoles
    address = self.uglySide.call(
        'ritual_get_24QQmlDelegateModelPrivate14m_watchedRoles',
    )
    from ..QtCore import QByteArray
    return QList[QByteArray]._cuteInside(address, self)

  @m_filterGroup.GET
  def _getM_filterGroup(self) -> str:
    """
    Reads Qt's data member 'QString QQmlDelegateModelPrivate::m_filterGroup'.
    """
    #  reads the data member QString QQmlDelegateModelPrivate::m_filterGroup
    return self.uglySide.call(
        'ritual_get_24QQmlDelegateModelPrivate13m_filterGroup',
    )

  @m_count.GET
  def _getM_count(self) -> int:
    """
    Reads Qt's data member 'int QQmlDelegateModelPrivate::m_count'.
    """
    #  reads the data member int QQmlDelegateModelPrivate::m_count
    return self.uglySide.call(
        'ritual_get_24QQmlDelegateModelPrivate7m_count',
    )

  @m_groupCount.GET
  def _getM_groupCount(self) -> int:
    """
    Reads Qt's data member 'int QQmlDelegateModelPrivate::m_groupCount'.
    """
    #  reads the data member int QQmlDelegateModelPrivate::m_groupCount
    return self.uglySide.call(
        'ritual_get_24QQmlDelegateModelPrivate12m_groupCount',
    )

  @m_compositorGroup.GET
  def _getM_compositorGroup(self) -> QQmlListCompositor.Group:
    """
    Reads Qt's data member 'QQmlListCompositor::Group
    QQmlDelegateModelPrivate::m_compositorGroup'.
    """
    #  reads the data member QQmlListCompositor::Group
    #      QQmlDelegateModelPrivate::m_compositorGroup
    return QQmlListCompositor.Group(self.uglySide.call(
        'ritual_get_24QQmlDelegateModelPrivate17m_compositorGroup',
    ))

  @m_complete.GET
  def _getM_complete(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlDelegateModelPrivate::m_complete'.
    """
    #  reads the data member bool QQmlDelegateModelPrivate::m_complete
    return self.uglySide.call(
        'ritual_get_24QQmlDelegateModelPrivate10m_complete',
    )

  @m_delegateValidated.GET
  def _getM_delegateValidated(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQmlDelegateModelPrivate::m_delegateValidated'.
    """
    #  reads the data member bool
    #      QQmlDelegateModelPrivate::m_delegateValidated
    return self.uglySide.call(
        'ritual_get_24QQmlDelegateModelPrivate19m_delegateValidated',
    )

  @m_reset.GET
  def _getM_reset(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlDelegateModelPrivate::m_reset'.
    """
    #  reads the data member bool QQmlDelegateModelPrivate::m_reset
    return self.uglySide.call(
        'ritual_get_24QQmlDelegateModelPrivate7m_reset',
    )

  @m_transaction.GET
  def _getM_transaction(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlDelegateModelPrivate::m_transaction'.
    """
    #  reads the data member bool QQmlDelegateModelPrivate::m_transaction
    return self.uglySide.call(
        'ritual_get_24QQmlDelegateModelPrivate13m_transaction',
    )

  @m_incubatorCleanupScheduled.GET
  def _getM_incubatorCleanupScheduled(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQmlDelegateModelPrivate::m_incubatorCleanupScheduled'.
    """
    #  reads the data member bool
    #      QQmlDelegateModelPrivate::m_incubatorCleanupScheduled
    return self.uglySide.call(
        'ritual_get_24QQmlDelegateModelPrivate27m_incubatorCleanupScheduled',
    )

  @m_waitingToFetchMore.GET
  def _getM_waitingToFetchMore(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQmlDelegateModelPrivate::m_waitingToFetchMore'.
    """
    #  reads the data member bool
    #      QQmlDelegateModelPrivate::m_waitingToFetchMore
    return self.uglySide.call(
        'ritual_get_24QQmlDelegateModelPrivate20m_waitingToFetchMore',
    )

  def adaptorModelCount(self) -> int:
    """
    Calls Qt's 'int QQmlDelegateModelPrivate::adaptorModelCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelprivate.html#adaptorModelCount
    """
    #  int QQmlDelegateModelPrivate::adaptorModelCount() const
    return self.uglySide.call(
        'ritual_ZNK24QQmlDelegateModelPrivate17adaptorModelCountEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_compositor.SET
  def _setM_compositor(self, value: QQmlListCompositor) -> None:
    """
    Writes Qt's data member 'QQmlListCompositor
    QQmlDelegateModelPrivate::m_compositor'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlListCompositor):
      raise TypeException('m_compositor', value, QQmlListCompositor)
    #  writes the data member QQmlListCompositor
    #      QQmlDelegateModelPrivate::m_compositor
    self.uglySide.call(
        'ritual_set_24QQmlDelegateModelPrivate12m_compositor',
        self._valueOf(value),
    )

  @m_delegateChooser.SET
  def _setM_delegateChooser(
      self,
      value: QQmlAbstractDelegateComponent,
  ) -> None:
    """
    Writes Qt's data member 'QQmlAbstractDelegateComponent *
    QQmlDelegateModelPrivate::m_delegateChooser'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QQmlAbstractDelegateComponent
    if not isinstance(value, (QQmlAbstractDelegateComponent, NoneType)):
      raise TypeException(
          'm_delegateChooser', value, QQmlAbstractDelegateComponent, NoneType)
    #  writes the data member QQmlAbstractDelegateComponent *
    #      QQmlDelegateModelPrivate::m_delegateChooser
    self.uglySide.call(
        'ritual_set_24QQmlDelegateModelPrivate17m_delegateChooser',
        self._addressOf(value),
    )

  @m_delegateChooserChanged.SET
  def _setM_delegateChooserChanged(
      self,
      value: QMetaObject.Connection,
  ) -> None:
    """
    Writes Qt's data member 'QMetaObject::Connection
    QQmlDelegateModelPrivate::m_delegateChooserChanged'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMetaObject.Connection):
      raise TypeException(
          'm_delegateChooserChanged', value, QMetaObject.Connection)
    #  writes the data member QMetaObject::Connection
    #      QQmlDelegateModelPrivate::m_delegateChooserChanged
    self.uglySide.call(
        'ritual_set_24QQmlDelegateModelPrivate24m_delegateChooserChanged',
        self._valueOf(value),
    )

  @m_parts.SET
  def _setM_parts(self, value: QQmlDelegateModelParts) -> None:
    """
    Writes Qt's data member 'QQmlDelegateModelParts *
    QQmlDelegateModelPrivate::m_parts'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQmlDelegateModelParts
    if not isinstance(value, (QQmlDelegateModelParts, NoneType)):
      raise TypeException('m_parts', value, QQmlDelegateModelParts, NoneType)
    #  writes the data member QQmlDelegateModelParts *
    #      QQmlDelegateModelPrivate::m_parts
    self.uglySide.call(
        'ritual_set_24QQmlDelegateModelPrivate7m_parts',
        self._addressOf(value),
    )

  @m_cache.SET
  def _setM_cache(self, value: QList[QQmlDelegateModelItem]) -> None:
    """
    Writes Qt's data member 'QList<QQmlDelegateModelItem *>
    QQmlDelegateModelPrivate::m_cache'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQmlDelegateModelItem
    if isinstance(value, (list, tuple)):
      value = QList[QQmlDelegateModelItem](value)
    if not isinstance(value, QList[QQmlDelegateModelItem]):
      raise TypeException('m_cache', value, QList[QQmlDelegateModelItem])
    #  writes the data member QList<QQmlDelegateModelItem *>
    #      QQmlDelegateModelPrivate::m_cache
    self.uglySide.call(
        'ritual_set_24QQmlDelegateModelPrivate7m_cache',
        self._valueOf(value),
    )

  @m_reusableItemsPool.SET
  def _setM_reusableItemsPool(
      self,
      value: QQmlReusableDelegateModelItemsPool,
  ) -> None:
    """
    Writes Qt's data member 'QQmlReusableDelegateModelItemsPool
    QQmlDelegateModelPrivate::m_reusableItemsPool'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QQmlReusableDelegateModelItemsPool
    if not isinstance(value, QQmlReusableDelegateModelItemsPool):
      raise TypeException(
          'm_reusableItemsPool', value, QQmlReusableDelegateModelItemsPool)
    #  writes the data member QQmlReusableDelegateModelItemsPool
    #      QQmlDelegateModelPrivate::m_reusableItemsPool
    self.uglySide.call(
        'ritual_set_24QQmlDelegateModelPrivate19m_reusableItemsPool',
        self._valueOf(value),
    )

  @m_finishedIncubating.SET
  def _setM_finishedIncubating(
      self,
      value: QList[QQDMIncubationTask],
  ) -> None:
    """
    Writes Qt's data member 'QList<QQDMIncubationTask *>
    QQmlDelegateModelPrivate::m_finishedIncubating'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QQDMIncubationTask
    if isinstance(value, (list, tuple)):
      value = QList[QQDMIncubationTask](value)
    if not isinstance(value, QList[QQDMIncubationTask]):
      raise TypeException(
          'm_finishedIncubating', value, QList[QQDMIncubationTask])
    #  writes the data member QList<QQDMIncubationTask *>
    #      QQmlDelegateModelPrivate::m_finishedIncubating
    self.uglySide.call(
        'ritual_set_24QQmlDelegateModelPrivate20m_finishedIncubating',
        self._valueOf(value),
    )

  @m_watchedRoles.SET
  def _setM_watchedRoles(self, value: QList[QByteArray]) -> None:
    """
    Writes Qt's data member 'QList<QByteArray>
    QQmlDelegateModelPrivate::m_watchedRoles'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if isinstance(value, (list, tuple)):
      value = QList[QByteArray](value)
    if not isinstance(value, QList[QByteArray]):
      raise TypeException('m_watchedRoles', value, QList[QByteArray])
    #  writes the data member QList<QByteArray>
    #      QQmlDelegateModelPrivate::m_watchedRoles
    self.uglySide.call(
        'ritual_set_24QQmlDelegateModelPrivate14m_watchedRoles',
        self._valueOf(value),
    )

  @m_filterGroup.SET
  def _setM_filterGroup(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QQmlDelegateModelPrivate::m_filterGroup'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_filterGroup', value, str)
    #  writes the data member QString QQmlDelegateModelPrivate::m_filterGroup
    self.uglySide.call(
        'ritual_set_24QQmlDelegateModelPrivate13m_filterGroup', value,
    )

  @m_count.SET
  def _setM_count(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlDelegateModelPrivate::m_count'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_count', value, int)
    #  writes the data member int QQmlDelegateModelPrivate::m_count
    self.uglySide.call(
        'ritual_set_24QQmlDelegateModelPrivate7m_count', value,
    )

  @m_groupCount.SET
  def _setM_groupCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlDelegateModelPrivate::m_groupCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_groupCount', value, int)
    #  writes the data member int QQmlDelegateModelPrivate::m_groupCount
    self.uglySide.call(
        'ritual_set_24QQmlDelegateModelPrivate12m_groupCount', value,
    )

  @m_compositorGroup.SET
  def _setM_compositorGroup(self, value: QQmlListCompositor.Group) -> None:
    """
    Writes Qt's data member 'QQmlListCompositor::Group
    QQmlDelegateModelPrivate::m_compositorGroup'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlListCompositor.Group):
      raise TypeException(
          'm_compositorGroup', value, QQmlListCompositor.Group)
    #  writes the data member QQmlListCompositor::Group
    #      QQmlDelegateModelPrivate::m_compositorGroup
    self.uglySide.call(
        'ritual_set_24QQmlDelegateModelPrivate17m_compositorGroup',
        value.value,
    )

  @m_complete.SET
  def _setM_complete(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlDelegateModelPrivate::m_complete'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_complete', value, bool)
    #  writes the data member bool QQmlDelegateModelPrivate::m_complete
    self.uglySide.call(
        'ritual_set_24QQmlDelegateModelPrivate10m_complete', value,
    )

  @m_delegateValidated.SET
  def _setM_delegateValidated(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQmlDelegateModelPrivate::m_delegateValidated'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_delegateValidated', value, bool)
    #  writes the data member bool
    #      QQmlDelegateModelPrivate::m_delegateValidated
    self.uglySide.call(
        'ritual_set_24QQmlDelegateModelPrivate19m_delegateValidated', value,
    )

  @m_reset.SET
  def _setM_reset(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlDelegateModelPrivate::m_reset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_reset', value, bool)
    #  writes the data member bool QQmlDelegateModelPrivate::m_reset
    self.uglySide.call(
        'ritual_set_24QQmlDelegateModelPrivate7m_reset', value,
    )

  @m_transaction.SET
  def _setM_transaction(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlDelegateModelPrivate::m_transaction'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_transaction', value, bool)
    #  writes the data member bool QQmlDelegateModelPrivate::m_transaction
    self.uglySide.call(
        'ritual_set_24QQmlDelegateModelPrivate13m_transaction', value,
    )

  @m_incubatorCleanupScheduled.SET
  def _setM_incubatorCleanupScheduled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQmlDelegateModelPrivate::m_incubatorCleanupScheduled'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_incubatorCleanupScheduled', value, bool)
    #  writes the data member bool
    #      QQmlDelegateModelPrivate::m_incubatorCleanupScheduled
    self.uglySide.call(
        'ritual_set_24QQmlDelegateModelPrivate27m_incubatorCleanupScheduled',
        value,
    )

  @m_waitingToFetchMore.SET
  def _setM_waitingToFetchMore(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQmlDelegateModelPrivate::m_waitingToFetchMore'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_waitingToFetchMore', value, bool)
    #  writes the data member bool
    #      QQmlDelegateModelPrivate::m_waitingToFetchMore
    self.uglySide.call(
        'ritual_set_24QQmlDelegateModelPrivate20m_waitingToFetchMore', value,
    )

  @overload(QQDMIncubationTask, QObject)
  @overload(QQDMIncubationTask, NoneType)
  @overload(NoneType, QObject)
  @overload(NoneType, NoneType)
  def setInitialState(
      self,
      incubationTask: Optional[QQDMIncubationTask],
      o: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    QQmlDelegateModelPrivate::setInitialState(QQDMIncubationTask
    *incubationTask, QObject *o)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelprivate.html#setInitialState

    Parameters
    ----------

    incubationTask : Optional[QQDMIncubationTask]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    o : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlDelegateModelPrivate::setInitialState(QQDMIncubationTask
    #      *incubationTask, QObject *o)
    self.uglySide.call(
        'ritual_ZN24QQmlDelegateModelPrivate15setInitialStateEP18QQDMIncuba'
        'tionTaskP7QObject',
        self._addressOf(incubationTask), self._addressOf(o, 'QObject'),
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
    Qt's 'QQmlDelegateModelPrivate::QQmlDelegateModelPrivate(QQmlContext
    *a0)': leans on 'non-virtual thunk to
    QQmlDelegateModelPrivate::emitModelUpdated(QQmlChangeSet const&, bool)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QQmlDelegateModelPrivate.__init__' has no cute function yet. Qt's "
        "'QQmlDelegateModelPrivate::QQmlDelegateModelPrivate(QQmlContext "
        "*a0)': leans on 'non-virtual thunk to "
        "QQmlDelegateModelPrivate::emitModelUpdated(QQmlChangeSet const&, "
        "bool)', which Qt's source does not mark for use from outside Qt "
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

  def q_func(self) -> Optional[QQmlDelegateModel]:
    """
    Calls Qt's 'QQmlDelegateModel *QQmlDelegateModelPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelprivate.html#q_func

    Returns
    -------

    Optional[QQmlDelegateModel]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlDelegateModel *QQmlDelegateModelPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN24QQmlDelegateModelPrivate6q_funcEv',
    )
    from . import QQmlDelegateModel
    return QQmlDelegateModel._cuteAt(address)

  def init(self) -> None:
    """
    Calls Qt's 'void QQmlDelegateModelPrivate::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldelegatemodelprivate.html#init
    """
    #  void QQmlDelegateModelPrivate::init()
    self.uglySide.call('ritual_ZN24QQmlDelegateModelPrivate4initEv')

  def connectToAbstractItemModel(self) -> None:
    """
    Calls Qt's 'void QQmlDelegateModelPrivate::connectToAbstractItemModel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelprivate.html
    """
    #  void QQmlDelegateModelPrivate::connectToAbstractItemModel()
    self.uglySide.call(
        'ritual_ZN24QQmlDelegateModelPrivate26connectToAbstractItemModelEv',
    )

  def disconnectFromAbstractItemModel(self) -> None:
    """
    Calls Qt's 'void
    QQmlDelegateModelPrivate::disconnectFromAbstractItemModel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelprivate.html
    """
    #  void QQmlDelegateModelPrivate::disconnectFromAbstractItemModel()
    self.uglySide.call(
        'ritual_ZN24QQmlDelegateModelPrivate31disconnectFromAbstractItemMod'
        'elEv',
    )

  def requestMoreIfNecessary(self) -> None:
    """
    Calls Qt's 'void QQmlDelegateModelPrivate::requestMoreIfNecessary()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelprivate.html
    """
    #  void QQmlDelegateModelPrivate::requestMoreIfNecessary()
    self.uglySide.call(
        'ritual_ZN24QQmlDelegateModelPrivate22requestMoreIfNecessaryEv',
    )

  @overload(QQDMIncubationTask, QQuickPackage)
  @overload(QQDMIncubationTask, NoneType)
  @overload(NoneType, QQuickPackage)
  @overload(NoneType, NoneType)
  def emitCreatedPackage(
      self,
      incubationTask: Optional[QQDMIncubationTask],
      package: Optional[QQuickPackage],
  ) -> None:
    """
    Calls Qt's 'void
    QQmlDelegateModelPrivate::emitCreatedPackage(QQDMIncubationTask
    *incubationTask, QQuickPackage *package)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelprivate.html#emitCreatedPackage

    Parameters
    ----------

    incubationTask : Optional[QQDMIncubationTask]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    package : Optional[QQuickPackage]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlDelegateModelPrivate::emitCreatedPackage(QQDMIncubationTask
    #      *incubationTask, QQuickPackage *package)
    self.uglySide.call(
        'ritual_ZN24QQmlDelegateModelPrivate18emitCreatedPackageEP18QQDMInc'
        'ubationTaskP13QQuickPackage',
        self._addressOf(incubationTask), self._addressOf(package),
    )

  @overload(QQDMIncubationTask, QQuickPackage)
  @overload(QQDMIncubationTask, NoneType)
  @overload(NoneType, QQuickPackage)
  @overload(NoneType, NoneType)
  def emitInitPackage(
      self,
      incubationTask: Optional[QQDMIncubationTask],
      package: Optional[QQuickPackage],
  ) -> None:
    """
    Calls Qt's 'void
    QQmlDelegateModelPrivate::emitInitPackage(QQDMIncubationTask
    *incubationTask, QQuickPackage *package)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelprivate.html#emitInitPackage

    Parameters
    ----------

    incubationTask : Optional[QQDMIncubationTask]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    package : Optional[QQuickPackage]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlDelegateModelPrivate::emitInitPackage(QQDMIncubationTask
    #      *incubationTask, QQuickPackage *package)
    self.uglySide.call(
        'ritual_ZN24QQmlDelegateModelPrivate15emitInitPackageEP18QQDMIncuba'
        'tionTaskP13QQuickPackage',
        self._addressOf(incubationTask), self._addressOf(package),
    )

  @overload(QQDMIncubationTask, QObject)
  @overload(QQDMIncubationTask, NoneType)
  @overload(NoneType, QObject)
  @overload(NoneType, NoneType)
  def emitCreatedItem(
      self,
      incubationTask: Optional[QQDMIncubationTask],
      item: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    QQmlDelegateModelPrivate::emitCreatedItem(QQDMIncubationTask
    *incubationTask, QObject *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelprivate.html#emitCreatedItem

    Parameters
    ----------

    incubationTask : Optional[QQDMIncubationTask]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    item : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlDelegateModelPrivate::emitCreatedItem(QQDMIncubationTask
    #      *incubationTask, QObject *item)
    self.uglySide.call(
        'ritual_ZN24QQmlDelegateModelPrivate15emitCreatedItemEP18QQDMIncuba'
        'tionTaskP7QObject',
        self._addressOf(incubationTask), self._addressOf(item, 'QObject'),
    )

  @overload(QQDMIncubationTask, QObject)
  @overload(QQDMIncubationTask, NoneType)
  @overload(NoneType, QObject)
  @overload(NoneType, NoneType)
  def emitInitItem(
      self,
      incubationTask: Optional[QQDMIncubationTask],
      item: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    QQmlDelegateModelPrivate::emitInitItem(QQDMIncubationTask
    *incubationTask, QObject *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelprivate.html#emitInitItem

    Parameters
    ----------

    incubationTask : Optional[QQDMIncubationTask]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    item : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlDelegateModelPrivate::emitInitItem(QQDMIncubationTask
    #      *incubationTask, QObject *item)
    self.uglySide.call(
        'ritual_ZN24QQmlDelegateModelPrivate12emitInitItemEP18QQDMIncubatio'
        'nTaskP7QObject',
        self._addressOf(incubationTask), self._addressOf(item, 'QObject'),
    )

  @overload(QQuickPackage)
  @overload(NoneType)
  def emitDestroyingPackage(self, package: Optional[QQuickPackage]) -> None:
    """
    Calls Qt's 'void
    QQmlDelegateModelPrivate::emitDestroyingPackage(QQuickPackage *package)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelprivate.html

    Parameters
    ----------

    package : Optional[QQuickPackage]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlDelegateModelPrivate::emitDestroyingPackage(QQuickPackage
    #      *package)
    self.uglySide.call(
        'ritual_ZN24QQmlDelegateModelPrivate21emitDestroyingPackageEP13QQui'
        'ckPackage',
        self._addressOf(package),
    )

  @overload(QObject)
  @overload(NoneType)
  def emitDestroyingItem(self, item: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QQmlDelegateModelPrivate::emitDestroyingItem(QObject
    *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelprivate.html#emitDestroyingItem

    Parameters
    ----------

    item : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlDelegateModelPrivate::emitDestroyingItem(QObject *item)
    self.uglySide.call(
        'ritual_ZN24QQmlDelegateModelPrivate18emitDestroyingItemEP7QObject',
        self._addressOf(item, 'QObject'),
    )

  @overload(QQmlDelegateModelItem)
  @overload(NoneType)
  def destroyCacheItem(
      self,
      cacheItem: Optional[QQmlDelegateModelItem],
  ) -> None:
    """
    Calls Qt's 'void
    QQmlDelegateModelPrivate::destroyCacheItem(QQmlDelegateModelItem
    *cacheItem)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelprivate.html#destroyCacheItem

    Parameters
    ----------

    cacheItem : Optional[QQmlDelegateModelItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlDelegateModelPrivate::destroyCacheItem(QQmlDelegateModelItem
    #      *cacheItem)
    self.uglySide.call(
        'ritual_ZN24QQmlDelegateModelPrivate16destroyCacheItemEP21QQmlDeleg'
        'ateModelItem',
        self._addressOf(cacheItem),
    )

  @overload(int)
  def drainReusableItemsPool(self, maxPoolTime: int) -> None:
    """
    Calls Qt's 'void QQmlDelegateModelPrivate::drainReusableItemsPool(int
    maxPoolTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelprivate.html

    Parameters
    ----------

    maxPoolTime : int
      Passed on as it is.
    """
    #  void QQmlDelegateModelPrivate::drainReusableItemsPool(int maxPoolTime)
    self.uglySide.call(
        'ritual_ZN24QQmlDelegateModelPrivate22drainReusableItemsPoolEi',
        maxPoolTime,
    )

  @overload(int)
  def resolveDelegate(self, index: int) -> Optional[QQmlComponent]:
    """
    Calls Qt's 'QQmlComponent *QQmlDelegateModelPrivate::resolveDelegate(int
    index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelprivate.html#resolveDelegate

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QQmlComponent]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlComponent *QQmlDelegateModelPrivate::resolveDelegate(int index)
    address = self.uglySide.call(
        'ritual_ZN24QQmlDelegateModelPrivate15resolveDelegateEi', index,
    )
    from ..QtQml import QQmlComponent
    return QQmlComponent._cuteAt(address)

  @overload(QQmlChangeSet, bool)
  def emitModelUpdated(self, changeSet: QQmlChangeSet, reset: bool) -> None:
    """
    Calls Qt's 'void QQmlDelegateModelPrivate::emitModelUpdated(const
    QQmlChangeSet &changeSet, bool reset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelprivate.html#emitModelUpdated

    Parameters
    ----------

    changeSet : QQmlChangeSet
      Passed on as a value: Qt reads the C++ QQmlChangeSet, which stays
      Python's own.

    reset : bool
      Passed on as it is.
    """
    #  void QQmlDelegateModelPrivate::emitModelUpdated(const QQmlChangeSet
    #      &changeSet, bool reset)
    ritual = (
        'ritual_ZN24QQmlDelegateModelPrivate16emitModelUpdatedERK13QQmlChan'
        'geSetb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QQmlDelegateModelPrivate16emitModelUpdatedERK13QQ'
          'mlChangeSetb')
    self.uglySide.call(ritual, self._valueOf(changeSet), reset)

  @overload(QQDMIncubationTask)
  @overload(NoneType)
  def releaseIncubator(
      self,
      incubationTask: Optional[QQDMIncubationTask],
  ) -> None:
    """
    Calls Qt's 'void
    QQmlDelegateModelPrivate::releaseIncubator(QQDMIncubationTask
    *incubationTask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatemodelprivate.html#releaseIncubator

    Parameters
    ----------

    incubationTask : Optional[QQDMIncubationTask]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlDelegateModelPrivate::releaseIncubator(QQDMIncubationTask
    #      *incubationTask)
    self.uglySide.call(
        'ritual_ZN24QQmlDelegateModelPrivate16releaseIncubatorEP18QQDMIncub'
        'ationTask',
        self._addressOf(incubationTask),
    )

  @staticmethod
  def addCacheItem(*__, **_) -> Never:
    """
    Qt's 'void QQmlDelegateModelPrivate::addCacheItem(QQmlDelegateModelItem
    *item, Compositor::iterator it)': leans on
    'QQmlListCompositor::setFlags(QQmlListCompositor::iterator, int,
    QQmlListCompositor::Group, unsigned int,
    QList<QQmlListCompositor::Insert>*)', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQmlDelegateModelPrivate.addCacheItem' has no cute function yet. "
        "Qt's 'void "
        "QQmlDelegateModelPrivate::addCacheItem(QQmlDelegateModelItem "
        "*item, Compositor::iterator it)': leans on "
        "'QQmlListCompositor::setFlags(QQmlListCompositor::iterator, int, "
        "QQmlListCompositor::Group, unsigned int, "
        "QList<QQmlListCompositor::Insert>*)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def addGroups(*__, **_) -> Never:
    """
    Qt's 'void QQmlDelegateModelPrivate::addGroups(Compositor::iterator from,
    int count, Compositor::Group group, int groupFlags)': leans on
    'QQmlListCompositor::setFlags(QQmlListCompositor::iterator, int,
    QQmlListCompositor::Group, unsigned int,
    QList<QQmlListCompositor::Insert>*)', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQmlDelegateModelPrivate.addGroups' has no cute function yet. "
        "Qt's 'void "
        "QQmlDelegateModelPrivate::addGroups(Compositor::iterator from, int "
        "count, Compositor::Group group, int groupFlags)': leans on "
        "'QQmlListCompositor::setFlags(QQmlListCompositor::iterator, int, "
        "QQmlListCompositor::Group, unsigned int, "
        "QList<QQmlListCompositor::Insert>*)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def connectModel(*__, **_) -> Never:
    """
    Qt's 'void QQmlDelegateModelPrivate::connectModel(QQmlAdaptorModel
    *model)': cannot be called and cannot be called through the meta-object
    and cannot be copied: no header file has its code, Qt's source does not
    mark it or its class for use from outside Qt or writes it 'inline' or
    nowhere, and it is no signal, slot or invokable function giving back
    nothing, of a class built on QObject, and Qt's source has no code for it
    that could be told from the rest.
    """
    raise NotImplementedError(
        "'QQmlDelegateModelPrivate.connectModel' has no cute function yet. "
        "Qt's 'void QQmlDelegateModelPrivate::connectModel(QQmlAdaptorModel "
        "*model)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def delegateChanged(*__, **_) -> Never:
    """
    Qt's 'void QQmlDelegateModelPrivate::delegateChanged(bool add, bool
    remove)': leans on 'QQmlDelegateModelAttached::groupsChanged()', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QQmlDelegateModelPrivate.delegateChanged' has no cute function "
        "yet. Qt's 'void QQmlDelegateModelPrivate::delegateChanged(bool "
        "add, bool remove)': leans on "
        "'QQmlDelegateModelAttached::groupsChanged()', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def emitChanges(*__, **_) -> Never:
    """
    Qt's 'void QQmlDelegateModelPrivate::emitChanges()': leans on
    'QQmlDelegateModelAttached::groupsChanged()', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQmlDelegateModelPrivate.emitChanges' has no cute function yet. "
        "Qt's 'void QQmlDelegateModelPrivate::emitChanges()': leans on "
        "'QQmlDelegateModelAttached::groupsChanged()', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def incubatorStatusChanged(*__, **_) -> Never:
    """
    Qt's 'void
    QQmlDelegateModelPrivate::incubatorStatusChanged(QQDMIncubationTask
    *incubationTask, QQmlIncubator::Status status)': leans on
    'QQmlListCompositor::clearFlags(QQmlListCompositor::Group, int, int,
    QQmlListCompositor::Group, unsigned int,
    QList<QQmlListCompositor::Remove>*)', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQmlDelegateModelPrivate.incubatorStatusChanged' has no cute "
        "function yet. Qt's 'void "
        "QQmlDelegateModelPrivate::incubatorStatusChanged(QQDMIncubationTask"
        " *incubationTask, QQmlIncubator::Status status)': leans on "
        "'QQmlListCompositor::clearFlags(QQmlListCompositor::Group, int, "
        "int, QQmlListCompositor::Group, unsigned int, "
        "QList<QQmlListCompositor::Remove>*)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def insert(*__, **_) -> Never:
    """
    Qt's 'InsertionResult
    QQmlDelegateModelPrivate::insert(Compositor::insert_iterator &before,
    const QV4::Value &object, int groups)': leans on
    'QQmlListCompositor::insert(QQmlListCompositor::iterator, void*, int,
    int, unsigned int, QList<QQmlListCompositor::Insert>*)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QQmlDelegateModelPrivate.insert' has no cute function yet. Qt's "
        "'InsertionResult "
        "QQmlDelegateModelPrivate::insert(Compositor::insert_iterator "
        "&before, const QV4::Value &object, int groups)': leans on "
        "'QQmlListCompositor::insert(QQmlListCompositor::iterator, void*, "
        "int, int, unsigned int, QList<QQmlListCompositor::Insert>*)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def itemsChanged(*__, **_) -> Never:
    """
    Qt's 'void QQmlDelegateModelPrivate::itemsChanged(const
    QList<Compositor::Change> &changes)': names 'QList<Compositor::Change>',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlDelegateModelPrivate.itemsChanged' has no cute function yet. "
        "Qt's 'void QQmlDelegateModelPrivate::itemsChanged(const "
        "QList<Compositor::Change> &changes)': names "
        "'QList<Compositor::Change>', which has no cute class yet.")

  @staticmethod
  def itemsInserted(*__, **_) -> Never:
    """
    - Qt's 'void QQmlDelegateModelPrivate::itemsInserted(const
      QList<Compositor::Insert> &inserts,
      QVarLengthArray<QList<QQmlChangeSet::Change>,
      Compositor::MaximumGroupCount> *translatedInserts, QHash<int,
      QList<QQmlDelegateModelItem *>> *movedItems)': names
      'QList<Compositor::Insert>', which has no cute class yet.
    - Qt's 'void QQmlDelegateModelPrivate::itemsInserted(const
      QList<Compositor::Insert> &inserts)': names
      'QList<Compositor::Insert>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlDelegateModelPrivate.itemsInserted' has no cute function yet. "
        "Qt's 'void QQmlDelegateModelPrivate::itemsInserted(const "
        "QList<Compositor::Insert> &inserts, "
        "QVarLengthArray<QList<QQmlChangeSet::Change>, "
        "Compositor::MaximumGroupCount> *translatedInserts, QHash<int, "
        "QList<QQmlDelegateModelItem *>> *movedItems)': names "
        "'QList<Compositor::Insert>', which has no cute class yet. Qt's "
        "'void QQmlDelegateModelPrivate::itemsInserted(const "
        "QList<Compositor::Insert> &inserts)': names "
        "'QList<Compositor::Insert>', which has no cute class yet.")

  @staticmethod
  def itemsMoved(*__, **_) -> Never:
    """
    Qt's 'void QQmlDelegateModelPrivate::itemsMoved(const
    QList<Compositor::Remove> &removes, const QList<Compositor::Insert>
    &inserts)': leans on
    'QQmlListCompositor::clearFlags(QQmlListCompositor::Group, int, int,
    QQmlListCompositor::Group, unsigned int,
    QList<QQmlListCompositor::Remove>*)', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQmlDelegateModelPrivate.itemsMoved' has no cute function yet. "
        "Qt's 'void QQmlDelegateModelPrivate::itemsMoved(const "
        "QList<Compositor::Remove> &removes, const "
        "QList<Compositor::Insert> &inserts)': leans on "
        "'QQmlListCompositor::clearFlags(QQmlListCompositor::Group, int, "
        "int, QQmlListCompositor::Group, unsigned int, "
        "QList<QQmlListCompositor::Remove>*)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def itemsRemoved(*__, **_) -> Never:
    """
    - Qt's 'void QQmlDelegateModelPrivate::itemsRemoved(const
      QList<Compositor::Remove> &removes,
      QVarLengthArray<QList<QQmlChangeSet::Change>,
      Compositor::MaximumGroupCount> *translatedRemoves, QHash<int,
      QList<QQmlDelegateModelItem *>> *movedItems)': leans on
      'QQmlListCompositor::clearFlags(QQmlListCompositor::Group, int, int,
      QQmlListCompositor::Group, unsigned int,
      QList<QQmlListCompositor::Remove>*)', which Qt's source does not mark
      for use from outside Qt and has no code for that could be taken.
    - Qt's 'void QQmlDelegateModelPrivate::itemsRemoved(const
      QList<Compositor::Remove> &removes)': leans on
      'QQmlListCompositor::clearFlags(QQmlListCompositor::Group, int, int,
      QQmlListCompositor::Group, unsigned int,
      QList<QQmlListCompositor::Remove>*)', which Qt's source does not mark
      for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQmlDelegateModelPrivate.itemsRemoved' has no cute function yet. "
        "Qt's 'void QQmlDelegateModelPrivate::itemsRemoved(const "
        "QList<Compositor::Remove> &removes, "
        "QVarLengthArray<QList<QQmlChangeSet::Change>, "
        "Compositor::MaximumGroupCount> *translatedRemoves, QHash<int, "
        "QList<QQmlDelegateModelItem *>> *movedItems)': leans on "
        "'QQmlListCompositor::clearFlags(QQmlListCompositor::Group, int, "
        "int, QQmlListCompositor::Group, unsigned int, "
        "QList<QQmlListCompositor::Remove>*)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken. Qt's 'void QQmlDelegateModelPrivate::itemsRemoved(const "
        "QList<Compositor::Remove> &removes)': leans on "
        "'QQmlListCompositor::clearFlags(QQmlListCompositor::Group, int, "
        "int, QQmlListCompositor::Group, unsigned int, "
        "QList<QQmlListCompositor::Remove>*)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def object(*__, **_) -> Never:
    """
    Qt's 'QObject *QQmlDelegateModelPrivate::object(Compositor::Group group,
    int index, QQmlIncubator::IncubationMode incubationMode)': leans on
    'QQmlListCompositor::clearFlags(QQmlListCompositor::Group, int, int,
    QQmlListCompositor::Group, unsigned int,
    QList<QQmlListCompositor::Remove>*)', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQmlDelegateModelPrivate.object' has no cute function yet. Qt's "
        "'QObject *QQmlDelegateModelPrivate::object(Compositor::Group "
        "group, int index, QQmlIncubator::IncubationMode incubationMode)': "
        "leans on "
        "'QQmlListCompositor::clearFlags(QQmlListCompositor::Group, int, "
        "int, QQmlListCompositor::Group, unsigned int, "
        "QList<QQmlListCompositor::Remove>*)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def release(*__, **_) -> Never:
    """
    Qt's 'QQmlDelegateModel::ReleaseFlags
    QQmlDelegateModelPrivate::release(QObject *object,
    QQmlInstanceModel::ReusableFlag reusable)': leans on
    'QQmlListCompositor::clearFlags(QQmlListCompositor::Group, int, int,
    QQmlListCompositor::Group, unsigned int,
    QList<QQmlListCompositor::Remove>*)', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQmlDelegateModelPrivate.release' has no cute function yet. Qt's "
        "'QQmlDelegateModel::ReleaseFlags "
        "QQmlDelegateModelPrivate::release(QObject *object, "
        "QQmlInstanceModel::ReusableFlag reusable)': leans on "
        "'QQmlListCompositor::clearFlags(QQmlListCompositor::Group, int, "
        "int, QQmlListCompositor::Group, unsigned int, "
        "QList<QQmlListCompositor::Remove>*)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def removeCacheItem(*__, **_) -> Never:
    """
    Qt's 'void
    QQmlDelegateModelPrivate::removeCacheItem(QQmlDelegateModelItem
    *cacheItem)': leans on
    'QQmlListCompositor::clearFlags(QQmlListCompositor::Group, int, int,
    QQmlListCompositor::Group, unsigned int,
    QList<QQmlListCompositor::Remove>*)', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQmlDelegateModelPrivate.removeCacheItem' has no cute function "
        "yet. Qt's 'void "
        "QQmlDelegateModelPrivate::removeCacheItem(QQmlDelegateModelItem "
        "*cacheItem)': leans on "
        "'QQmlListCompositor::clearFlags(QQmlListCompositor::Group, int, "
        "int, QQmlListCompositor::Group, unsigned int, "
        "QList<QQmlListCompositor::Remove>*)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def removeGroups(*__, **_) -> Never:
    """
    Qt's 'void QQmlDelegateModelPrivate::removeGroups(Compositor::iterator
    from, int count, Compositor::Group group, int groupFlags)': leans on
    'QQmlListCompositor::clearFlags(QQmlListCompositor::Group, int, int,
    QQmlListCompositor::Group, unsigned int,
    QList<QQmlListCompositor::Remove>*)', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQmlDelegateModelPrivate.removeGroups' has no cute function yet. "
        "Qt's 'void "
        "QQmlDelegateModelPrivate::removeGroups(Compositor::iterator from, "
        "int count, Compositor::Group group, int groupFlags)': leans on "
        "'QQmlListCompositor::clearFlags(QQmlListCompositor::Group, int, "
        "int, QQmlListCompositor::Group, unsigned int, "
        "QList<QQmlListCompositor::Remove>*)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def reuseItem(*__, **_) -> Never:
    """
    Qt's 'void QQmlDelegateModelPrivate::reuseItem(QQmlDelegateModelItem
    *item, int newModelIndex, int newGroups)': leans on
    'QQmlListCompositor::find(QQmlListCompositor::Group, int)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QQmlDelegateModelPrivate.reuseItem' has no cute function yet. "
        "Qt's 'void "
        "QQmlDelegateModelPrivate::reuseItem(QQmlDelegateModelItem *item, "
        "int newModelIndex, int newGroups)': leans on "
        "'QQmlListCompositor::find(QQmlListCompositor::Group, int)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def setGroups(*__, **_) -> Never:
    """
    Qt's 'void QQmlDelegateModelPrivate::setGroups(Compositor::iterator from,
    int count, Compositor::Group group, int groupFlags)': leans on
    'QQmlListCompositor::clearFlags(QQmlListCompositor::Group, int, int,
    QQmlListCompositor::Group, unsigned int,
    QList<QQmlListCompositor::Remove>*)', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQmlDelegateModelPrivate.setGroups' has no cute function yet. "
        "Qt's 'void "
        "QQmlDelegateModelPrivate::setGroups(Compositor::iterator from, int "
        "count, Compositor::Group group, int groupFlags)': leans on "
        "'QQmlListCompositor::clearFlags(QQmlListCompositor::Group, int, "
        "int, QQmlListCompositor::Group, unsigned int, "
        "QList<QQmlListCompositor::Remove>*)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def updateFilterGroup(*__, **_) -> Never:
    """
    Qt's 'void QQmlDelegateModelPrivate::updateFilterGroup()': leans on
    'QQmlPartsModel::filterGroupChanged()', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQmlDelegateModelPrivate.updateFilterGroup' has no cute function "
        "yet. Qt's 'void QQmlDelegateModelPrivate::updateFilterGroup()': "
        "leans on 'QQmlPartsModel::filterGroupChanged()', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def variantValue(*__, **_) -> Never:
    """
    Qt's 'QVariant QQmlDelegateModelPrivate::variantValue(Compositor::Group
    group, int index, const QString &name)': leans on
    'QQmlListCompositor::find(QQmlListCompositor::Group, int)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QQmlDelegateModelPrivate.variantValue' has no cute function yet. "
        "Qt's 'QVariant "
        "QQmlDelegateModelPrivate::variantValue(Compositor::Group group, "
        "int index, const QString &name)': leans on "
        "'QQmlListCompositor::find(QQmlListCompositor::Group, int)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")
