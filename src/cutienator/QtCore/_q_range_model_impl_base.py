"""
QRangeModelImplBase binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qrangemodel_impl.h, Qt 6.12.0. Changes made here are lost, save
#  'adjustSupportedDragActions', 'adjustSupportedDropActions',
#  'canDropMimeData', 'clearItemData', 'columnCount', 'data',
#  'dropMimeData', 'flags', 'headerData', 'index', 'insertColumns',
#  'insertRows', 'interfaceVersion', 'invalidateCaches', 'itemData',
#  'match', 'mimeData', 'mimeTypes', 'moveColumns', 'moveRows',
#  'multiData', 'parent', 'removeColumns', 'removeRows', 'rowCount',
#  'setAutoConnectPolicy', 'setData', 'setHeaderData', 'setItemData',
#  'sibling', 'sort', '_requireFilledIn', '__bare_interface__', '__init__',
#  written by hand on 2026-12-12, and 'blockDataChangedDispatch',
#  'getImplementation', '_getUglySide', written by hand on 2026-12-19, all
#  kept by hand; see bin/dev_tooling/by_hand.txt. The first 31 are the
#  functions that the class template QRangeModelImpl of Qt fills in, two
#  forms each of data and match; of __init__ the line setting
#  __bare_interface__.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from . import Qt, QHash, QList, QRangeModelDetails, QMap

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional

  from . import QAbstractItemModel, QByteArray, QCollator, QMetaObject
  from . import QMetaProperty, QMimeData, QModelIndex, QObject, QRangeModel
  from . import QModelRoleDataSpan, QScopedValueRollback, QStringList
  from . import QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractItemModel = WAIT['QAbstractItemModel']
  QCollator = WAIT['QCollator']
  QMetaObject = WAIT['QMetaObject']
  QMetaProperty = WAIT['QMetaProperty']
  QMimeData = WAIT['QMimeData']
  QModelIndex = WAIT['QModelIndex']
  QModelRoleDataSpan = WAIT['QModelRoleDataSpan']
  QObject = WAIT['QObject']
  QRangeModel = WAIT['QRangeModel']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRangeModelImplBase(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRangeModelImplBase: a plain Python object standing
  in front of one C++ QRangeModelImplBase.

  What exists
  -----------

  Every function of Qt's QRangeModelImplBase that has a ritual and that
  Python can call so far, 70 names in all: 'roleNames', 'getImplementation',
  'createIndex', 'persistentIndexList', 'changePersistentIndex',
  'dataChanged', 'beginResetModel', 'endResetModel', 'beginInsertColumns',
  'endInsertColumns', 'beginRemoveColumns', 'endRemoveColumns',
  'beginMoveColumns', 'endMoveColumns', 'beginInsertRows', 'endInsertRows',
  'beginRemoveRows', 'endRemoveRows', 'beginMoveRows', 'endMoveRows',
  'beginLayoutChange', 'endLayoutChange', 'autoConnectPolicy', 'compareData',
  'itemModel', 'roleNamesForMetaObject', 'roleNamesForSimpleType',
  'roleProperties', 'columnProperties', 'connectProperty',
  'connectPropertyConst', 'connectProperties', 'connectPropertiesConst',
  'sortRole', 'sortCollator', 'convertMatchValue', 'matchValue',
  'dropDataOnItem', 'blockDataChangedDispatch', and, written by hand, the 31
  Qt's QRangeModelImpl fills in: 'invalidateCaches', 'setHeaderData',
  'setData', 'setItemData', 'clearItemData', 'insertColumns',
  'removeColumns', 'moveColumns', 'insertRows', 'removeRows', 'moveRows',
  'index', 'sibling', 'rowCount', 'columnCount', 'flags', 'headerData',
  'data', 'itemData', 'parent', 'multiData', 'setAutoConnectPolicy',
  'interfaceVersion', 'sort', 'match', 'adjustSupportedDragActions',
  'adjustSupportedDropActions', 'mimeTypes', 'canDropMimeData',
  'dropMimeData', 'mimeData'. It can be made from Python, in 1 way; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QRangeModelImplBase
    *QRangeModelImplBase::getImplementation(const QRangeModel *model)': takes
    in Python what 'QRangeModelImplBase
    *QRangeModelImplBase::getImplementation(QRangeModel *model)' takes.
  - Qt's 'const QAbstractItemModel &QRangeModelImplBase::itemModel() const':
    takes in Python what 'QAbstractItemModel
    &QRangeModelImplBase::itemModel()' takes.

  What has no ritual
  ------------------

  31 of the 74 functions Qt declares, the ones Qt declares and defines
  nowhere, have no ritual of their name: Qt's QRangeModelImpl fills them
  in, and each has a ritual written by hand reaching them as Qt does; see
  '_requireFilledIn'.

  What to expect
  --------------

  - The C++ QRangeModelImplBase is created at the first use, not by
    'QRangeModelImplBase(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++, but for 'getImplementation', which refuses None: Qt reads
    the model there without a look.
  - Python never removes the C++ QRangeModelImplBase.
  - Qt declares 31 functions in QRangeModelImplBase and defines none of
    them: Qt's class template QRangeModelImpl fills them in for the range
    of each QRangeModel, and Qt's QRangeModel calls them through the table
    of its implementation, 'call<QRangeModelImplBase::RowCount>(parent)'.
    Each is written by hand on such a call, on an implementation Qt gives,
    as 'QRangeModelImplBase.getImplementation(model)' does, and refused
    with 'TypeError' on one Python made itself, 'QRangeModelImplBase(...)',
    which has no table; see '_requireFilledIn'.
  - An implementation 'getImplementation' gives lives inside its QRangeModel,
    as in C++, and holds it, so Python never removes the model first. Once Qt
    has removed the model, as its parent went or after 'deleteLater', Qt has
    removed the implementation with it, and each use raises RuntimeError,
    where C++ would read memory that is no implementation's any more; see
    '_getUglySide'.
  """

  #  The enums Qt writes inside QRangeModelImplBase, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class AutoConnectPolicy(CuteNum, scoped=True):
    """
    The enum 'QRangeModelImplBase::AutoConnectPolicy' of Qt, with the 3 names
    Qt gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    NULL = Kee[int](0)
    Full = Kee[int](1)
    OnRead = Kee[int](2)

  class DropOperation(CuteNum, scoped=True):
    """
    The enum 'QRangeModelImplBase::DropOperation' of Qt, with the 6 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    DontDrop = Kee[int](0)
    Automatic = Kee[int](1)
    OverwriteAndIgnore = Kee[int](2)
    OverwriteAndExtend = Kee[int](3)
    InsertAsSiblings = Kee[int](4)
    InsertAsChildren = Kee[int](5)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QRangeModel)
  def getImplementation(model: QRangeModel) -> QRangeModelImplBase:
    """
    Calls Qt's 'QRangeModelImplBase
    *QRangeModelImplBase::getImplementation(QRangeModel *model)'. Edited by
    hand on 2026-12-19: Qt reads the model for the call alone, and reads it
    without a look, so None is refused; what comes back holds the model,
    and asks for it before each use; see '_getUglySide'.

    Parameters
    ----------

    model : QRangeModel
      Lent to Qt for the call: Python goes on owning it, as before.

    Returns
    -------

    QRangeModelImplBase
      The cute object standing for the implementation inside 'model',
      which Qt owns and removes with it. It holds 'model'.
    """
    #  QRangeModelImplBase
    #      *QRangeModelImplBase::getImplementation(QRangeModel *model)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN19QRangeModelImplBase17getImplementationEP11QRangeModel',
        CuteMixin._lentAddressOf(model),
    )
    return QRangeModelImplBase._cuteInside(address, model)

  @staticmethod
  @overload(QVariant, QVariant, QCollator)
  @overload(QVariant, QVariant, NoneType)
  def compareData(
      lhs: QVariant,
      rhs: QVariant,
      collator: Optional[QCollator],
  ) -> Qt.weak_ordering:
    """
    Calls Qt's 'Qt::weak_ordering QRangeModelImplBase::compareData(const
    QVariant &lhs, const QVariant &rhs, const QCollator *collator)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodelimplbase.html#compareData

    Parameters
    ----------

    lhs : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    rhs : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    collator : Optional[QCollator]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Qt.weak_ordering
      A new cute Qt::weak_ordering around the copy Qt gave back. Python owns
      it.
    """
    #  Qt::weak_ordering QRangeModelImplBase::compareData(const QVariant
    #      &lhs, const QVariant &rhs, const QCollator *collator)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN19QRangeModelImplBase11compareDataERK8QVariantS2_PK9QColl'
        'ator',
        CuteMixin._valueOf(lhs), CuteMixin._valueOf(rhs),
        CuteMixin._addressOf(collator),
    )
    return Qt.weak_ordering._cuteOwning(address)

  @staticmethod
  @overload(QAbstractItemModel, QMetaObject)
  def roleNamesForMetaObject(
      model: QAbstractItemModel,
      metaObject: QMetaObject,
  ) -> QHash[int, QByteArray]:
    """
    Calls Qt's 'QHash<int, QByteArray>
    QRangeModelImplBase::roleNamesForMetaObject(const QAbstractItemModel
    &model, const QMetaObject &metaObject)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodelimplbase.html#roleNamesForMetaObject

    Parameters
    ----------

    model : QAbstractItemModel
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    metaObject : QMetaObject
      Passed on as a value: Qt reads the C++ QMetaObject, which stays
      Python's own.

    Returns
    -------

    QHash[int, QByteArray]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  QHash<int, QByteArray>
    #      QRangeModelImplBase::roleNamesForMetaObject(const
    #      QAbstractItemModel &model, const QMetaObject &metaObject)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN19QRangeModelImplBase22roleNamesForMetaObjectERK18QAbstra'
        'ctItemModelRK11QMetaObject',
        CuteMixin._addressOf(model), CuteMixin._valueOf(metaObject),
    )
    from . import QByteArray
    return QHash[int, QByteArray]._cuteOwning(address)

  @staticmethod
  def roleNamesForSimpleType() -> QHash[int, QByteArray]:
    """
    Calls Qt's 'QHash<int, QByteArray>
    QRangeModelImplBase::roleNamesForSimpleType()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodelimplbase.html#roleNamesForSimpleType

    Returns
    -------

    QHash[int, QByteArray]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  QHash<int, QByteArray> QRangeModelImplBase::roleNamesForSimpleType()
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN19QRangeModelImplBase22roleNamesForSimpleTypeEv',
    )
    from . import QByteArray
    return QHash[int, QByteArray]._cuteOwning(address)

  @staticmethod
  @overload(QAbstractItemModel, QMetaObject)
  def roleProperties(
      model: QAbstractItemModel,
      metaObject: QMetaObject,
  ) -> QHash[int, QMetaProperty]:
    """
    Calls Qt's 'QHash<int, QMetaProperty>
    QRangeModelImplBase::roleProperties(const QAbstractItemModel &model,
    const QMetaObject &metaObject)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodelimplbase.html#roleProperties

    Parameters
    ----------

    model : QAbstractItemModel
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    metaObject : QMetaObject
      Passed on as a value: Qt reads the C++ QMetaObject, which stays
      Python's own.

    Returns
    -------

    QHash[int, QMetaProperty]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  QHash<int, QMetaProperty> QRangeModelImplBase::roleProperties(const
    #      QAbstractItemModel &model, const QMetaObject &metaObject)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN19QRangeModelImplBase14rolePropertiesERK18QAbstractItemMo'
        'delRK11QMetaObject',
        CuteMixin._addressOf(model), CuteMixin._valueOf(metaObject),
    )
    from . import QMetaProperty
    return QHash[int, QMetaProperty]._cuteOwning(address)

  @staticmethod
  @overload(QMetaObject)
  def columnProperties(metaObject: QMetaObject) -> QHash[int, QMetaProperty]:
    """
    Calls Qt's 'QHash<int, QMetaProperty>
    QRangeModelImplBase::columnProperties(const QMetaObject &metaObject)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodelimplbase.html#columnProperties

    Parameters
    ----------

    metaObject : QMetaObject
      Passed on as a value: Qt reads the C++ QMetaObject, which stays
      Python's own.

    Returns
    -------

    QHash[int, QMetaProperty]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  QHash<int, QMetaProperty> QRangeModelImplBase::columnProperties(const
    #      QMetaObject &metaObject)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN19QRangeModelImplBase16columnPropertiesERK11QMetaObject',
        CuteMixin._valueOf(metaObject),
    )
    from . import QMetaProperty
    return QHash[int, QMetaProperty]._cuteOwning(address)

  @staticmethod
  @overload(
      QModelIndex, QObject, WAIT['QRangeModelDetails.AutoConnectContext'],
      int, QMetaProperty,
  )
  @overload(QModelIndex, QObject, NoneType, int, QMetaProperty)
  @overload(
      QModelIndex, NoneType, WAIT['QRangeModelDetails.AutoConnectContext'],
      int, QMetaProperty,
  )
  @overload(QModelIndex, NoneType, NoneType, int, QMetaProperty)
  def connectProperty(
      index: QModelIndex,
      item: Optional[QObject],
      context: Optional[QRangeModelDetails.AutoConnectContext],
      role: int,
      property: QMetaProperty,
  ) -> bool:
    """
    Calls Qt's 'bool QRangeModelImplBase::connectProperty(const QModelIndex
    &index, const QObject *item, QRangeModelDetails::AutoConnectContext
    *context, int role, const QMetaProperty &property)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodelimplbase.html#connectProperty

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    item : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    context : Optional[QRangeModelDetails.AutoConnectContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    role : int
      Passed on as it is.

    property : QMetaProperty
      Passed on as a value: Qt reads the C++ QMetaProperty, which stays
      Python's own.
    """
    #  bool QRangeModelImplBase::connectProperty(const QModelIndex &index,
    #      const QObject *item, QRangeModelDetails::AutoConnectContext
    #      *context, int role, const QMetaProperty &property)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN19QRangeModelImplBase15connectPropertyERK11QModelIndexPK7'
        'QObjectPN18QRangeModelDetails18AutoConnectContextEiRK13QMetaProper'
        'ty',
        CuteMixin._valueOf(index), CuteMixin._addressOf(item),
        CuteMixin._addressOf(context), role, CuteMixin._valueOf(property),
    )

  @staticmethod
  @overload(
      QModelIndex, QObject, WAIT['QRangeModelDetails.AutoConnectContext'],
      int, QMetaProperty,
  )
  @overload(QModelIndex, QObject, NoneType, int, QMetaProperty)
  @overload(
      QModelIndex, NoneType, WAIT['QRangeModelDetails.AutoConnectContext'],
      int, QMetaProperty,
  )
  @overload(QModelIndex, NoneType, NoneType, int, QMetaProperty)
  def connectPropertyConst(
      index: QModelIndex,
      item: Optional[QObject],
      context: Optional[QRangeModelDetails.AutoConnectContext],
      role: int,
      property: QMetaProperty,
  ) -> bool:
    """
    Calls Qt's 'bool QRangeModelImplBase::connectPropertyConst(const
    QModelIndex &index, const QObject *item,
    QRangeModelDetails::AutoConnectContext *context, int role, const
    QMetaProperty &property)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodelimplbase.html#connectPropertyConst

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    item : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    context : Optional[QRangeModelDetails.AutoConnectContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    role : int
      Passed on as it is.

    property : QMetaProperty
      Passed on as a value: Qt reads the C++ QMetaProperty, which stays
      Python's own.
    """
    #  bool QRangeModelImplBase::connectPropertyConst(const QModelIndex
    #      &index, const QObject *item,
    #      QRangeModelDetails::AutoConnectContext *context, int role, const
    #      QMetaProperty &property)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN19QRangeModelImplBase20connectPropertyConstERK11QModelInd'
        'exPK7QObjectPN18QRangeModelDetails18AutoConnectContextEiRK13QMetaP'
        'roperty',
        CuteMixin._valueOf(index), CuteMixin._addressOf(item),
        CuteMixin._addressOf(context), role, CuteMixin._valueOf(property),
    )

  @staticmethod
  @overload(
      QModelIndex, QObject, WAIT['QRangeModelDetails.AutoConnectContext'],
      QHash[int, QMetaProperty],
  )
  @overload(QModelIndex, QObject, NoneType, QHash[int, QMetaProperty])
  @overload(
      QModelIndex, NoneType, WAIT['QRangeModelDetails.AutoConnectContext'],
      QHash[int, QMetaProperty],
  )
  @overload(QModelIndex, NoneType, NoneType, QHash[int, QMetaProperty])
  def connectProperties(
      index: QModelIndex,
      item: Optional[QObject],
      context: Optional[QRangeModelDetails.AutoConnectContext],
      properties: QHash[int, QMetaProperty],
  ) -> bool:
    """
    Calls Qt's 'bool QRangeModelImplBase::connectProperties(const QModelIndex
    &index, const QObject *item, QRangeModelDetails::AutoConnectContext
    *context, const QHash<int, QMetaProperty> &properties)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodelimplbase.html#connectProperties

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    item : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    context : Optional[QRangeModelDetails.AutoConnectContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    properties : QHash[int, QMetaProperty]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.
    """
    #  bool QRangeModelImplBase::connectProperties(const QModelIndex &index,
    #      const QObject *item, QRangeModelDetails::AutoConnectContext
    #      *context, const QHash<int, QMetaProperty> &properties)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN19QRangeModelImplBase17connectPropertiesERK11QModelIndexP'
        'K7QObjectPN18QRangeModelDetails18AutoConnectContextERK5QHashIi13QM'
        'etaPropertyE',
        CuteMixin._valueOf(index), CuteMixin._addressOf(item),
        CuteMixin._addressOf(context), CuteMixin._valueOf(properties),
    )

  @staticmethod
  @overload(
      QModelIndex, QObject, WAIT['QRangeModelDetails.AutoConnectContext'],
      QHash[int, QMetaProperty],
  )
  @overload(QModelIndex, QObject, NoneType, QHash[int, QMetaProperty])
  @overload(
      QModelIndex, NoneType, WAIT['QRangeModelDetails.AutoConnectContext'],
      QHash[int, QMetaProperty],
  )
  @overload(QModelIndex, NoneType, NoneType, QHash[int, QMetaProperty])
  def connectPropertiesConst(
      index: QModelIndex,
      item: Optional[QObject],
      context: Optional[QRangeModelDetails.AutoConnectContext],
      properties: QHash[int, QMetaProperty],
  ) -> bool:
    """
    Calls Qt's 'bool QRangeModelImplBase::connectPropertiesConst(const
    QModelIndex &index, const QObject *item,
    QRangeModelDetails::AutoConnectContext *context, const QHash<int,
    QMetaProperty> &properties)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodelimplbase.html#connectPropertiesConst

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    item : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    context : Optional[QRangeModelDetails.AutoConnectContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    properties : QHash[int, QMetaProperty]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.
    """
    #  bool QRangeModelImplBase::connectPropertiesConst(const QModelIndex
    #      &index, const QObject *item,
    #      QRangeModelDetails::AutoConnectContext *context, const QHash<int,
    #      QMetaProperty> &properties)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN19QRangeModelImplBase22connectPropertiesConstERK11QModelI'
        'ndexPK7QObjectPN18QRangeModelDetails18AutoConnectContextERK5QHashI'
        'i13QMetaPropertyE',
        CuteMixin._valueOf(index), CuteMixin._addressOf(item),
        CuteMixin._addressOf(context), CuteMixin._valueOf(properties),
    )

  @staticmethod
  @overload(QVariant, Qt.MatchFlags)
  def convertMatchValue(value: QVariant, flags: Qt.MatchFlags) -> QVariant:
    """
    Calls Qt's 'QVariant QRangeModelImplBase::convertMatchValue(const
    QVariant &value, Qt::MatchFlags flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodelimplbase.html#convertMatchValue

    Parameters
    ----------

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    flags : Qt.MatchFlags
      Passed on as its number.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QRangeModelImplBase::convertMatchValue(const QVariant &value,
    #      Qt::MatchFlags flags)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN19QRangeModelImplBase17convertMatchValueERK8QVariant6QFla'
        'gsIN2Qt9MatchFlagEE',
        CuteMixin._valueOf(value), flags.value,
    )
    from . import QVariant
    return QVariant._cuteOwning(address)

  @staticmethod
  @overload(str, QVariant, Qt.MatchFlags)
  def matchValue(
      itemData: str,
      value: QVariant,
      flags: Qt.MatchFlags,
  ) -> bool:
    """
    Calls Qt's 'bool QRangeModelImplBase::matchValue(const QString &itemData,
    const QVariant &value, Qt::MatchFlags flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodelimplbase.html#matchValue

    Parameters
    ----------

    itemData : str
      Passed on as it is: a QString is made of it for the call.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    flags : Qt.MatchFlags
      Passed on as its number.
    """
    #  bool QRangeModelImplBase::matchValue(const QString &itemData, const
    #      QVariant &value, Qt::MatchFlags flags)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN19QRangeModelImplBase10matchValueERK7QStringRK8QVariant6Q'
        'FlagsIN2Qt9MatchFlagEE',
        itemData, CuteMixin._valueOf(value), flags.value,
    )

  @staticmethod
  @overload(QVariant, QVariant, Qt.MatchFlags)
  def matchValue(
      itemData: QVariant,
      value: QVariant,
      flags: Qt.MatchFlags,
  ) -> bool:
    """
    Calls Qt's 'bool QRangeModelImplBase::matchValue(const QVariant
    &itemData, const QVariant &value, Qt::MatchFlags flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodelimplbase.html#matchValue

    Parameters
    ----------

    itemData : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    flags : Qt.MatchFlags
      Passed on as its number.
    """
    #  bool QRangeModelImplBase::matchValue(const QVariant &itemData, const
    #      QVariant &value, Qt::MatchFlags flags)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN19QRangeModelImplBase10matchValueERK8QVariantS2_6QFlagsIN'
        '2Qt9MatchFlagEE',
        CuteMixin._valueOf(itemData), CuteMixin._valueOf(value), flags.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRangeModelImplBase'

  #  Whether Python made the C++ QRangeModelImplBase itself, by '__init__':
  #  a QRangeModelImplBase alone, which no QRangeModelImpl filled in, so
  #  that the functions it fills in have nothing to run; see
  #  '_requireFilledIn'. Written by hand on 2026-12-12.
  __bare_interface__ = False

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def roleNames(self) -> QHash[int, QByteArray]:
    """
    Calls Qt's 'QHash<int, QByteArray> QRangeModelImplBase::roleNames()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodelimplbase.html#roleNames

    Returns
    -------

    QHash[int, QByteArray]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  QHash<int, QByteArray> QRangeModelImplBase::roleNames() const
    address = self.uglySide.call(
        'ritual_ZNK19QRangeModelImplBase9roleNamesEv',
    )
    from . import QByteArray
    return QHash[int, QByteArray]._cuteOwning(address)

  @overload(int, int)
  @overload(int, int, object)
  def createIndex(
      self,
      row: int,
      column: int,
      ptr: object = None,
  ) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex QRangeModelImplBase::createIndex(int row, int
    column, const void *ptr) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodelimplbase.html#createIndex

    Parameters
    ----------

    row : int
      Passed on as it is.

    column : int
      Passed on as it is.

    ptr : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address. May be left out, as in
      Qt: it is then None.

    Returns
    -------

    QModelIndex
      A new cute QModelIndex around the copy Qt gave back. Python owns it.
    """
    #  QModelIndex QRangeModelImplBase::createIndex(int row, int column,
    #      const void *ptr) const
    ptr = self._memoryOf(ptr, None, False)
    address = self.uglySide.call(
        'ritual_ZNK19QRangeModelImplBase11createIndexEiiPKv',
        row, column, ptr[0],
    )
    from . import QModelIndex
    return QModelIndex._cuteOwning(address)

  def persistentIndexList(self) -> QList[QModelIndex]:
    """
    Calls Qt's 'QModelIndexList QRangeModelImplBase::persistentIndexList()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodelimplbase.html#persistentIndexList

    Returns
    -------

    QList[QModelIndex]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QModelIndexList QRangeModelImplBase::persistentIndexList() const
    address = self.uglySide.call(
        'ritual_ZNK19QRangeModelImplBase19persistentIndexListEv',
    )
    from . import QModelIndex
    return QList[QModelIndex]._cuteOwning(address)

  def autoConnectPolicy(self) -> AutoConnectPolicy:
    """
    Calls Qt's 'AutoConnectPolicy QRangeModelImplBase::autoConnectPolicy()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodelimplbase.html#autoConnectPolicy

    Returns
    -------

    AutoConnectPolicy
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'AutoConnectPolicy(number)' gives.
    """
    #  AutoConnectPolicy QRangeModelImplBase::autoConnectPolicy() const
    return QRangeModelImplBase.AutoConnectPolicy(self.uglySide.call(
        'ritual_ZNK19QRangeModelImplBase17autoConnectPolicyEv',
    ))

  def sortRole(self) -> int:
    """
    Calls Qt's 'int QRangeModelImplBase::sortRole() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodelimplbase.html#sortRole
    """
    #  int QRangeModelImplBase::sortRole() const
    return self.uglySide.call('ritual_ZNK19QRangeModelImplBase8sortRoleEv')

  def sortCollator(self) -> Optional[QCollator]:
    """
    Calls Qt's 'const QCollator *QRangeModelImplBase::sortCollator() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodelimplbase.html#sortCollator

    Returns
    -------

    Optional[QCollator]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QCollator *QRangeModelImplBase::sortCollator() const
    address = self.uglySide.call(
        'ritual_ZNK19QRangeModelImplBase12sortCollatorEv',
    )
    from . import QCollator
    return QCollator._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QRangeModel)
  @overload(NoneType)
  def __init__(self, itemModel: Optional[QRangeModel]) -> None:
    """
    Notes what was given, for Qt's
    'QRangeModelImplBase::QRangeModelImplBase(QRangeModel *itemModel)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodelimplbase.html#QRangeModelImplBase

    Parameters
    ----------

    itemModel : Optional[QRangeModel]
      Passed on as the address of its C++ object. None is passed on as no
      object. Qt goes on reading it, so the object made holds it for as long
      as it lives itself; the program may let go of it.
    """
    #  QRangeModelImplBase::QRangeModelImplBase(QRangeModel *itemModel)
    #  Written by hand on 2026-12-12: no QRangeModelImpl fills this one in;
    #  see '_requireFilledIn'.
    self.__bare_interface__ = True
    self._noteCreation(QRangeModelImplBase, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN19QRangeModelImplBaseC1EP11QRangeModel',
        self._madeOnAddress(itemModel),
    ))

  def _requireFilledIn(self, name: str, since: int = 0) -> None:
    """
    Refuses a call of one of the 31 functions Qt declares in
    QRangeModelImplBase and defines nowhere, where nothing stands behind
    this object to run it. Written by hand on 2026-12-12, for each of
    them.

    Qt's QRangeModelImplBase is built on Qt's QQuasiVirtualInterface: in
    the place of the functions C++ looks up in an object, it holds a table,
    a function its class template QRangeModelImpl fills in for each range,
    and 'call<QRangeModelImplBase::RowCount>(parent)' calls the function of
    that table. The rituals written by hand for these functions call so,
    as Qt's QRangeModel does. A QRangeModelImplBase Python made itself, by
    'QRangeModelImplBase(...)', has no table: C++ would call through
    nothing, and the program ends. That is refused here, before C++.

    Qt adds functions to the table as it grows. An implementation tells the
    version of Qt it was written for, 'interfaceVersion'; one written for a
    Qt older than 6.12 tells none, -1, and has no function Qt added later
    in its table, where C++'s call does nothing, or reads a result nobody
    wrote. Qt's QRangeModel does without such a function then; Python
    refuses it. As in Qt's QRangeModel, an implementation written for Qt
    6.11 tells no version either, so 'multiData', which came with 6.11, is
    refused there too, though its table has it.

    Parameters
    ----------

    name : str
      The name of the function, for the message.

    since : int
      The version of Qt the function came with, as QT_VERSION has it, as
      0x060C00 for 6.12; 0 for the functions every implementation has.

    Raises
    ------

    TypeError
      Python made this QRangeModelImplBase itself.

    RuntimeError
      The implementation tells a version older than 'since'.
    """
    if self.__bare_interface__:
      infoSpec = """This QRangeModelImplBase was made by Python,
      'QRangeModelImplBase(...)': no QRangeModelImpl of Qt filled it in,
      so it has no '%s' to run. Qt gives one that is filled in, as
      'QRangeModelImplBase.getImplementation(model)' does."""
      raise TypeError(' '.join((infoSpec % name).split()))
    if not since:
      return
    version = self.interfaceVersion()
    if version < since:
      infoSpec = """The implementation behind this QRangeModelImplBase
      was written for a Qt older than %d.%d (it tells %s), whose table has
      no '%s'."""
      info = infoSpec % (
          since >> 16, (since >> 8) & 0xFF,
          'no version' if version < 0 else '0x%06X' % version, name)
      raise RuntimeError(' '.join(info.split()))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _getUglySide(self, **kwargs) -> Any:
    """
    Gives the Ugly, as 'CuteMixin._getUglySide', which every call and every
    use as an argument asks for, once the QRangeModel this implementation
    is of is there still. Written by hand on 2026-12-19: Qt removes the
    implementation with its model, and says nothing.

    Raises
    ------

    RuntimeError
      Qt has removed the QRangeModel, as its parent went or after
      'deleteLater', and the implementation with it.
    """
    model = self.__held_inside__
    if model is not None and model.__ugly_side__.isGone():
      infoSpec = """Qt has removed the QRangeModel this implementation was
      of, as its parent went or after 'deleteLater', and the implementation
      with it. 'QRangeModelImplBase.getImplementation(model)' gives that of
      a model there is."""
      raise RuntimeError(' '.join(infoSpec.split()))
    return super()._getUglySide(**kwargs)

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

  @overload(QModelIndex, QModelIndex)
  def changePersistentIndex(
      self,
      from_: QModelIndex,
      to: QModelIndex,
  ) -> None:
    """
    Calls Qt's 'void QRangeModelImplBase::changePersistentIndex(const
    QModelIndex &from, const QModelIndex &to)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodelimplbase.html#changePersistentIndex

    Parameters
    ----------

    from_ : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    to : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  void QRangeModelImplBase::changePersistentIndex(const QModelIndex
    #      &from, const QModelIndex &to)
    self.uglySide.call(
        'ritual_ZN19QRangeModelImplBase21changePersistentIndexERK11QModelIn'
        'dexS2_',
        self._valueOf(from_), self._valueOf(to),
    )

  @overload(QModelIndex, QModelIndex, QList[int])
  def dataChanged(
      self,
      from_: QModelIndex,
      to: QModelIndex,
      roles: QList[int],
  ) -> None:
    """
    Calls Qt's 'void QRangeModelImplBase::dataChanged(const QModelIndex
    &from, const QModelIndex &to, const QList<int> &roles)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodelimplbase.html#dataChanged

    Parameters
    ----------

    from_ : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    to : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    roles : QList[int]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QRangeModelImplBase::dataChanged(const QModelIndex &from, const
    #      QModelIndex &to, const QList<int> &roles)
    self.uglySide.call(
        'ritual_ZN19QRangeModelImplBase11dataChangedERK11QModelIndexS2_RK5Q'
        'ListIiE',
        self._valueOf(from_), self._valueOf(to), self._valueOf(roles),
    )

  def beginResetModel(self) -> None:
    """
    Calls Qt's 'void QRangeModelImplBase::beginResetModel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodelimplbase.html#beginResetModel
    """
    #  void QRangeModelImplBase::beginResetModel()
    self.uglySide.call('ritual_ZN19QRangeModelImplBase15beginResetModelEv')

  def endResetModel(self) -> None:
    """
    Calls Qt's 'void QRangeModelImplBase::endResetModel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodelimplbase.html#endResetModel
    """
    #  void QRangeModelImplBase::endResetModel()
    self.uglySide.call('ritual_ZN19QRangeModelImplBase13endResetModelEv')

  @overload(QModelIndex, int, int)
  def beginInsertColumns(
      self,
      parent: QModelIndex,
      start: int,
      count: int,
  ) -> None:
    """
    Calls Qt's 'void QRangeModelImplBase::beginInsertColumns(const
    QModelIndex &parent, int start, int count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodelimplbase.html#beginInsertColumns

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    start : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void QRangeModelImplBase::beginInsertColumns(const QModelIndex
    #      &parent, int start, int count)
    self.uglySide.call(
        'ritual_ZN19QRangeModelImplBase18beginInsertColumnsERK11QModelIndex'
        'ii',
        self._valueOf(parent), start, count,
    )

  def endInsertColumns(self) -> None:
    """
    Calls Qt's 'void QRangeModelImplBase::endInsertColumns()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodelimplbase.html#endInsertColumns
    """
    #  void QRangeModelImplBase::endInsertColumns()
    self.uglySide.call('ritual_ZN19QRangeModelImplBase16endInsertColumnsEv')

  @overload(QModelIndex, int, int)
  def beginRemoveColumns(
      self,
      parent: QModelIndex,
      start: int,
      count: int,
  ) -> None:
    """
    Calls Qt's 'void QRangeModelImplBase::beginRemoveColumns(const
    QModelIndex &parent, int start, int count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodelimplbase.html#beginRemoveColumns

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    start : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void QRangeModelImplBase::beginRemoveColumns(const QModelIndex
    #      &parent, int start, int count)
    self.uglySide.call(
        'ritual_ZN19QRangeModelImplBase18beginRemoveColumnsERK11QModelIndex'
        'ii',
        self._valueOf(parent), start, count,
    )

  def endRemoveColumns(self) -> None:
    """
    Calls Qt's 'void QRangeModelImplBase::endRemoveColumns()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodelimplbase.html#endRemoveColumns
    """
    #  void QRangeModelImplBase::endRemoveColumns()
    self.uglySide.call('ritual_ZN19QRangeModelImplBase16endRemoveColumnsEv')

  @overload(QModelIndex, int, int, QModelIndex, int)
  def beginMoveColumns(
      self,
      sourceParent: QModelIndex,
      sourceFirst: int,
      sourceLast: int,
      destParent: QModelIndex,
      destRow: int,
  ) -> bool:
    """
    Calls Qt's 'bool QRangeModelImplBase::beginMoveColumns(const QModelIndex
    &sourceParent, int sourceFirst, int sourceLast, const QModelIndex
    &destParent, int destRow)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodelimplbase.html#beginMoveColumns

    Parameters
    ----------

    sourceParent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    sourceFirst : int
      Passed on as it is.

    sourceLast : int
      Passed on as it is.

    destParent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    destRow : int
      Passed on as it is.
    """
    #  bool QRangeModelImplBase::beginMoveColumns(const QModelIndex
    #      &sourceParent, int sourceFirst, int sourceLast, const QModelIndex
    #      &destParent, int destRow)
    return self.uglySide.call(
        'ritual_ZN19QRangeModelImplBase16beginMoveColumnsERK11QModelIndexii'
        'S2_i',
        self._valueOf(sourceParent), sourceFirst, sourceLast,
        self._valueOf(destParent), destRow,
    )

  def endMoveColumns(self) -> None:
    """
    Calls Qt's 'void QRangeModelImplBase::endMoveColumns()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodelimplbase.html#endMoveColumns
    """
    #  void QRangeModelImplBase::endMoveColumns()
    self.uglySide.call('ritual_ZN19QRangeModelImplBase14endMoveColumnsEv')

  @overload(QModelIndex, int, int)
  def beginInsertRows(
      self,
      parent: QModelIndex,
      start: int,
      count: int,
  ) -> None:
    """
    Calls Qt's 'void QRangeModelImplBase::beginInsertRows(const QModelIndex
    &parent, int start, int count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodelimplbase.html#beginInsertRows

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    start : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void QRangeModelImplBase::beginInsertRows(const QModelIndex &parent,
    #      int start, int count)
    self.uglySide.call(
        'ritual_ZN19QRangeModelImplBase15beginInsertRowsERK11QModelIndexii',
        self._valueOf(parent), start, count,
    )

  def endInsertRows(self) -> None:
    """
    Calls Qt's 'void QRangeModelImplBase::endInsertRows()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodelimplbase.html#endInsertRows
    """
    #  void QRangeModelImplBase::endInsertRows()
    self.uglySide.call('ritual_ZN19QRangeModelImplBase13endInsertRowsEv')

  @overload(QModelIndex, int, int)
  def beginRemoveRows(
      self,
      parent: QModelIndex,
      start: int,
      count: int,
  ) -> None:
    """
    Calls Qt's 'void QRangeModelImplBase::beginRemoveRows(const QModelIndex
    &parent, int start, int count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodelimplbase.html#beginRemoveRows

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    start : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void QRangeModelImplBase::beginRemoveRows(const QModelIndex &parent,
    #      int start, int count)
    self.uglySide.call(
        'ritual_ZN19QRangeModelImplBase15beginRemoveRowsERK11QModelIndexii',
        self._valueOf(parent), start, count,
    )

  def endRemoveRows(self) -> None:
    """
    Calls Qt's 'void QRangeModelImplBase::endRemoveRows()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodelimplbase.html#endRemoveRows
    """
    #  void QRangeModelImplBase::endRemoveRows()
    self.uglySide.call('ritual_ZN19QRangeModelImplBase13endRemoveRowsEv')

  @overload(QModelIndex, int, int, QModelIndex, int)
  def beginMoveRows(
      self,
      sourceParent: QModelIndex,
      sourceFirst: int,
      sourceLast: int,
      destParent: QModelIndex,
      destRow: int,
  ) -> bool:
    """
    Calls Qt's 'bool QRangeModelImplBase::beginMoveRows(const QModelIndex
    &sourceParent, int sourceFirst, int sourceLast, const QModelIndex
    &destParent, int destRow)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodelimplbase.html#beginMoveRows

    Parameters
    ----------

    sourceParent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    sourceFirst : int
      Passed on as it is.

    sourceLast : int
      Passed on as it is.

    destParent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    destRow : int
      Passed on as it is.
    """
    #  bool QRangeModelImplBase::beginMoveRows(const QModelIndex
    #      &sourceParent, int sourceFirst, int sourceLast, const QModelIndex
    #      &destParent, int destRow)
    return self.uglySide.call(
        'ritual_ZN19QRangeModelImplBase13beginMoveRowsERK11QModelIndexiiS2_'
        'i',
        self._valueOf(sourceParent), sourceFirst, sourceLast,
        self._valueOf(destParent), destRow,
    )

  def endMoveRows(self) -> None:
    """
    Calls Qt's 'void QRangeModelImplBase::endMoveRows()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodelimplbase.html#endMoveRows
    """
    #  void QRangeModelImplBase::endMoveRows()
    self.uglySide.call('ritual_ZN19QRangeModelImplBase11endMoveRowsEv')

  def beginLayoutChange(self) -> None:
    """
    Calls Qt's 'void QRangeModelImplBase::beginLayoutChange()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodelimplbase.html#beginLayoutChange
    """
    #  void QRangeModelImplBase::beginLayoutChange()
    self.uglySide.call('ritual_ZN19QRangeModelImplBase17beginLayoutChangeEv')

  def endLayoutChange(self) -> None:
    """
    Calls Qt's 'void QRangeModelImplBase::endLayoutChange()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodelimplbase.html#endLayoutChange
    """
    #  void QRangeModelImplBase::endLayoutChange()
    self.uglySide.call('ritual_ZN19QRangeModelImplBase15endLayoutChangeEv')

  def itemModel(self) -> Optional[QAbstractItemModel]:
    """
    Calls Qt's 'QAbstractItemModel &QRangeModelImplBase::itemModel()'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodelimplbase.html#itemModel

    Returns
    -------

    Optional[QAbstractItemModel]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QAbstractItemModel &QRangeModelImplBase::itemModel()
    address = self.uglySide.call(
        'ritual_ZN19QRangeModelImplBase9itemModelEv',
    )
    from . import QAbstractItemModel
    return QAbstractItemModel._cuteAt(address)

  @overload(QMimeData, QModelIndex)
  @overload(NoneType, QModelIndex)
  def dropDataOnItem(
      self,
      data: Optional[QMimeData],
      index: QModelIndex,
  ) -> bool:
    """
    Calls Qt's 'bool QRangeModelImplBase::dropDataOnItem(const QMimeData
    *data, const QModelIndex &index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodelimplbase.html#dropDataOnItem

    Parameters
    ----------

    data : Optional[QMimeData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool QRangeModelImplBase::dropDataOnItem(const QMimeData *data, const
    #      QModelIndex &index)
    return self.uglySide.call(
        'ritual_ZN19QRangeModelImplBase14dropDataOnItemEPK9QMimeDataRK11QMo'
        'delIndex',
        self._addressOf(data), self._valueOf(index),
    )

  @overload(Qt.DropActions)
  def adjustSupportedDragActions(
      self,
      dragActions: Qt.DropActions,
  ) -> Qt.DropActions:
    """
    Calls Qt's 'Qt::DropActions
    QRangeModelImplBase::adjustSupportedDragActions(Qt::DropActions
    dragActions)' through Qt's
    'call<QRangeModelImplBase::AdjustSupportedDragActions>', as Qt's
    QRangeModel calls it. Written by hand on 2026-12-12, on the ritual
    written by hand
    'ritual_cute_range_model_impl_adjust_supported_drag_actions'.

    Qt declares the function in QRangeModelImplBase and defines it nowhere:
    its class template QRangeModelImpl fills it in for the range of each
    QRangeModel, and Qt reaches it through the table of that implementation
    alone; see '_requireFilledIn'.

    Qt added it to the table in Qt 6.12: on an implementation written for an
    older Qt, as 'interfaceVersion' tells, it is refused, where Qt's
    QRangeModel does without it. Such a table has no such function, and C++'s
    call would read a result nobody wrote.

    Qt's own words: Qt keeps QRangeModelImplBase out of its documentation.

    Parameters
    ----------

    dragActions : Qt.DropActions
      Passed on as its number.

    Returns
    -------

    Qt.DropActions
      The value standing for the combination Qt gave back.

    Raises
    ------

    TypeError
      Python made this QRangeModelImplBase itself, by
      'QRangeModelImplBase(...)': no implementation stands behind it.

    RuntimeError
      The implementation was written for a Qt older than 6.12.
    """
    #  Qt::DropActions
    #      QRangeModelImplBase::adjustSupportedDragActions(Qt::DropActions
    #      dragActions)
    self._requireFilledIn('adjustSupportedDragActions', 0x060C00)
    return Qt.DropActions(self.uglySide.call(
        'ritual_cute_range_model_impl_adjust_supported_drag_actions',
        dragActions.value,
    ))

  @overload(Qt.DropActions)
  def adjustSupportedDropActions(
      self,
      dropActions: Qt.DropActions,
  ) -> Qt.DropActions:
    """
    Calls Qt's 'Qt::DropActions
    QRangeModelImplBase::adjustSupportedDropActions(Qt::DropActions
    dropActions)' through Qt's
    'call<QRangeModelImplBase::AdjustSupportedDropActions>', as Qt's
    QRangeModel calls it. Written by hand on 2026-12-12, on the ritual
    written by hand
    'ritual_cute_range_model_impl_adjust_supported_drop_actions'.

    Qt declares the function in QRangeModelImplBase and defines it nowhere:
    its class template QRangeModelImpl fills it in for the range of each
    QRangeModel, and Qt reaches it through the table of that implementation
    alone; see '_requireFilledIn'.

    Qt added it to the table in Qt 6.12: on an implementation written for an
    older Qt, as 'interfaceVersion' tells, it is refused, where Qt's
    QRangeModel does without it. Such a table has no such function, and C++'s
    call would read a result nobody wrote.

    Qt's own words: Qt keeps QRangeModelImplBase out of its documentation.

    Parameters
    ----------

    dropActions : Qt.DropActions
      Passed on as its number.

    Returns
    -------

    Qt.DropActions
      The value standing for the combination Qt gave back.

    Raises
    ------

    TypeError
      Python made this QRangeModelImplBase itself, by
      'QRangeModelImplBase(...)': no implementation stands behind it.

    RuntimeError
      The implementation was written for a Qt older than 6.12.
    """
    #  Qt::DropActions
    #      QRangeModelImplBase::adjustSupportedDropActions(Qt::DropActions
    #      dropActions)
    self._requireFilledIn('adjustSupportedDropActions', 0x060C00)
    return Qt.DropActions(self.uglySide.call(
        'ritual_cute_range_model_impl_adjust_supported_drop_actions',
        dropActions.value,
    ))

  def blockDataChangedDispatch(self) -> QScopedValueRollback:
    """
    Calls Qt's 'QScopedValueRollback<bool>
    QRangeModelImplBase::blockDataChangedDispatch()': while what it gives
    lives, the QRangeModel of this implementation tells no 'dataChanged' as
    a property of an object in its range changes. Written by hand on
    2026-12-19.

      with impl.blockDataChangedDispatch():
        ...

    Qt tells such a 'dataChanged' for a range of QObjects whose properties
    it watches ('setAutoConnectPolicy'); a QRangeModel of cutienator holds
    texts and numbers, of which Qt watches nothing, so there it changes
    nothing a program sees.

    Returns
    -------

    QScopedValueRollback
      A 'QScopedValueRollback[bool]', Python's own: the block ends at the
      end of its 'with' block, or when it goes, whichever comes first. It
      holds the QRangeModel.

    Raises
    ------

    TypeError
      Python made this QRangeModelImplBase itself,
      'QRangeModelImplBase(...)': Qt reads the QRangeModel behind it, and
      there is none.

    RuntimeError
      Qt has removed the QRangeModel of this implementation.
    """
    #  QScopedValueRollback<bool>
    #      QRangeModelImplBase::blockDataChangedDispatch()
    if self.__bare_interface__:
      infoSpec = """This QRangeModelImplBase was made by Python,
      'QRangeModelImplBase(...)': Qt's 'blockDataChangedDispatch' reads the
      QRangeModel behind it, and there is none. Qt gives one that has a
      model, as 'QRangeModelImplBase.getImplementation(model)' does."""
      raise TypeError(' '.join(infoSpec.split()))
    address = self.uglySide.call(
        'ritual_ZN19QRangeModelImplBase24blockDataChangedDispatchEv',
    )
    from . import QScopedValueRollback
    return QScopedValueRollback[bool]._cuteRolling(
        address, self.__held_inside__)

  @overload(QMimeData, Qt.DropAction, int, int, QModelIndex)
  @overload(NoneType, Qt.DropAction, int, int, QModelIndex)
  def canDropMimeData(
      self,
      data: Optional[QMimeData],
      action: Qt.DropAction,
      row: int,
      column: int,
      parent: QModelIndex,
  ) -> bool:
    """
    Calls Qt's 'bool QRangeModelImplBase::canDropMimeData(const QMimeData
    *data, Qt::DropAction action, int row, int column, const QModelIndex
    &parent) const' through Qt's
    'call<QRangeModelImplBase::CanDropMimeData>', as Qt's QRangeModel calls
    it. Written by hand on 2026-12-12, on the ritual written by hand
    'ritual_cute_range_model_impl_can_drop_mime_data'.

    Qt declares the function in QRangeModelImplBase and defines it nowhere:
    its class template QRangeModelImpl fills it in for the range of each
    QRangeModel, and Qt reaches it through the table of that implementation
    alone; see '_requireFilledIn'.

    Qt added it to the table in Qt 6.12: on an implementation written for an
    older Qt, as 'interfaceVersion' tells, it is refused, where Qt's
    QRangeModel does without it. Such a table has no such function, and C++'s
    call would read a result nobody wrote.

    Qt's own words: Qt keeps QRangeModelImplBase out of its documentation.

    Parameters
    ----------

    data : Optional[QMimeData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    action : Qt.DropAction
      Passed on as its number.

    row : int
      Passed on as it is.

    column : int
      Passed on as it is.

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Raises
    ------

    TypeError
      Python made this QRangeModelImplBase itself, by
      'QRangeModelImplBase(...)': no implementation stands behind it.

    RuntimeError
      The implementation was written for a Qt older than 6.12.
    """
    #  bool QRangeModelImplBase::canDropMimeData(const QMimeData *data,
    #      Qt::DropAction action, int row, int column, const QModelIndex
    #      &parent) const
    self._requireFilledIn('canDropMimeData', 0x060C00)
    return self.uglySide.call(
        'ritual_cute_range_model_impl_can_drop_mime_data',
        self._addressOf(data), action.value, row, column,
        self._valueOf(parent),
    )

  @overload(QModelIndex)
  def clearItemData(self, index: QModelIndex) -> bool:
    """
    Calls Qt's 'bool QRangeModelImplBase::clearItemData(const QModelIndex
    &index)' through Qt's 'call<QRangeModelImplBase::ClearItemData>', as Qt's
    QRangeModel calls it. Written by hand on 2026-12-12, on the ritual
    written by hand 'ritual_cute_range_model_impl_clear_item_data'.

    Qt declares the function in QRangeModelImplBase and defines it nowhere:
    its class template QRangeModelImpl fills it in for the range of each
    QRangeModel, and Qt reaches it through the table of that implementation
    alone; see '_requireFilledIn'.

    Qt's own words: Qt keeps QRangeModelImplBase out of its documentation.

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Raises
    ------

    TypeError
      Python made this QRangeModelImplBase itself, by
      'QRangeModelImplBase(...)': no implementation stands behind it.
    """
    #  bool QRangeModelImplBase::clearItemData(const QModelIndex &index)
    self._requireFilledIn('clearItemData')
    return self.uglySide.call(
        'ritual_cute_range_model_impl_clear_item_data',
        self._valueOf(index),
    )

  @overload(QModelIndex)
  def columnCount(self, parent: QModelIndex) -> int:
    """
    Calls Qt's 'int QRangeModelImplBase::columnCount(const QModelIndex
    &parent) const' through Qt's 'call<QRangeModelImplBase::ColumnCount>', as
    Qt's QRangeModel calls it. Written by hand on 2026-12-12, on the ritual
    written by hand 'ritual_cute_range_model_impl_column_count'.

    Qt declares the function in QRangeModelImplBase and defines it nowhere:
    its class template QRangeModelImpl fills it in for the range of each
    QRangeModel, and Qt reaches it through the table of that implementation
    alone; see '_requireFilledIn'.

    Qt's own words: Qt keeps QRangeModelImplBase out of its documentation.

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Raises
    ------

    TypeError
      Python made this QRangeModelImplBase itself, by
      'QRangeModelImplBase(...)': no implementation stands behind it.
    """
    #  int QRangeModelImplBase::columnCount(const QModelIndex &parent)
    #      const
    self._requireFilledIn('columnCount')
    return self.uglySide.call(
        'ritual_cute_range_model_impl_column_count',
        self._valueOf(parent),
    )

  @overload(QModelIndex, Qt.ItemDataRole)
  def data(self, index: QModelIndex, role: Qt.ItemDataRole) -> QVariant:
    """
    Calls Qt's 'QVariant QRangeModelImplBase::data(const QModelIndex &index,
    int role) const' through Qt's 'call<QRangeModelImplBase::Data>', as Qt's
    QRangeModel calls it, with a role Qt names, as 'Qt.DisplayRole': Qt
    declares an 'int' where its callers pass a member of 'Qt::ItemDataRole',
    and C++ makes the number of the member unasked. Written by hand on
    2026-12-12, on the ritual written by hand
    'ritual_cute_range_model_impl_data'.

    Qt declares the function in QRangeModelImplBase and defines it nowhere:
    its class template QRangeModelImpl fills it in for the range of each
    QRangeModel, and Qt reaches it through the table of that implementation
    alone; see '_requireFilledIn'.

    Qt's own words: Qt keeps QRangeModelImplBase out of its documentation.

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    role : Qt.ItemDataRole
      Passed on as its number.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.

    Raises
    ------

    TypeError
      Python made this QRangeModelImplBase itself, by
      'QRangeModelImplBase(...)': no implementation stands behind it.
    """
    #  QVariant QRangeModelImplBase::data(const QModelIndex &index, int
    #      role) const
    self._requireFilledIn('data')
    address = self.uglySide.call(
        'ritual_cute_range_model_impl_data',
        self._valueOf(index), role.value,
    )
    from . import QVariant
    return QVariant._cuteOwning(address)

  @overload(QModelIndex, int)
  def data(self, index: QModelIndex, role: int) -> QVariant:
    """
    Calls Qt's 'QVariant QRangeModelImplBase::data(const QModelIndex &index,
    int role) const' through Qt's 'call<QRangeModelImplBase::Data>', as Qt's
    QRangeModel calls it, with a role given by its number, as a role of a
    program's own, 'Qt.UserRole + 1'. Written by hand on 2026-12-12, on the
    ritual written by hand 'ritual_cute_range_model_impl_data'.

    Qt declares the function in QRangeModelImplBase and defines it nowhere:
    its class template QRangeModelImpl fills it in for the range of each
    QRangeModel, and Qt reaches it through the table of that implementation
    alone; see '_requireFilledIn'.

    Qt's own words: Qt keeps QRangeModelImplBase out of its documentation.

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    role : int
      Passed on as it is.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.

    Raises
    ------

    TypeError
      Python made this QRangeModelImplBase itself, by
      'QRangeModelImplBase(...)': no implementation stands behind it.
    """
    #  QVariant QRangeModelImplBase::data(const QModelIndex &index, int
    #      role) const
    self._requireFilledIn('data')
    address = self.uglySide.call(
        'ritual_cute_range_model_impl_data',
        self._valueOf(index), role,
    )
    from . import QVariant
    return QVariant._cuteOwning(address)

  @overload(QMimeData, Qt.DropAction, int, int, QModelIndex)
  @overload(NoneType, Qt.DropAction, int, int, QModelIndex)
  def dropMimeData(
      self,
      data: Optional[QMimeData],
      action: Qt.DropAction,
      row: int,
      column: int,
      parent: QModelIndex,
  ) -> bool:
    """
    Calls Qt's 'bool QRangeModelImplBase::dropMimeData(const QMimeData *data,
    Qt::DropAction action, int row, int column, const QModelIndex &parent)'
    through Qt's 'call<QRangeModelImplBase::DropMimeData>', as Qt's
    QRangeModel calls it. Written by hand on 2026-12-12, on the ritual
    written by hand 'ritual_cute_range_model_impl_drop_mime_data'.

    Qt declares the function in QRangeModelImplBase and defines it nowhere:
    its class template QRangeModelImpl fills it in for the range of each
    QRangeModel, and Qt reaches it through the table of that implementation
    alone; see '_requireFilledIn'.

    Qt added it to the table in Qt 6.12: on an implementation written for an
    older Qt, as 'interfaceVersion' tells, it is refused, where Qt's
    QRangeModel does without it. Such a table has no such function, and C++'s
    call would read a result nobody wrote.

    Qt's own words: Qt keeps QRangeModelImplBase out of its documentation.

    Parameters
    ----------

    data : Optional[QMimeData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    action : Qt.DropAction
      Passed on as its number.

    row : int
      Passed on as it is.

    column : int
      Passed on as it is.

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Raises
    ------

    TypeError
      Python made this QRangeModelImplBase itself, by
      'QRangeModelImplBase(...)': no implementation stands behind it.

    RuntimeError
      The implementation was written for a Qt older than 6.12.
    """
    #  bool QRangeModelImplBase::dropMimeData(const QMimeData *data,
    #      Qt::DropAction action, int row, int column, const QModelIndex
    #      &parent)
    self._requireFilledIn('dropMimeData', 0x060C00)
    return self.uglySide.call(
        'ritual_cute_range_model_impl_drop_mime_data',
        self._addressOf(data), action.value, row, column,
        self._valueOf(parent),
    )

  @overload(QModelIndex)
  def flags(self, index: QModelIndex) -> Qt.ItemFlags:
    """
    Calls Qt's 'Qt::ItemFlags QRangeModelImplBase::flags(const QModelIndex
    &index) const' through Qt's 'call<QRangeModelImplBase::Flags>', as Qt's
    QRangeModel calls it. Written by hand on 2026-12-12, on the ritual
    written by hand 'ritual_cute_range_model_impl_flags'.

    Qt declares the function in QRangeModelImplBase and defines it nowhere:
    its class template QRangeModelImpl fills it in for the range of each
    QRangeModel, and Qt reaches it through the table of that implementation
    alone; see '_requireFilledIn'.

    Qt's own words: Qt keeps QRangeModelImplBase out of its documentation.

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    Qt.ItemFlags
      The value standing for the combination Qt gave back.

    Raises
    ------

    TypeError
      Python made this QRangeModelImplBase itself, by
      'QRangeModelImplBase(...)': no implementation stands behind it.
    """
    #  Qt::ItemFlags QRangeModelImplBase::flags(const QModelIndex &index)
    #      const
    self._requireFilledIn('flags')
    return Qt.ItemFlags(self.uglySide.call(
        'ritual_cute_range_model_impl_flags',
        self._valueOf(index),
    ))

  @overload(int, Qt.Orientation, int)
  def headerData(
      self,
      section: int,
      orientation: Qt.Orientation,
      role: int,
  ) -> QVariant:
    """
    Calls Qt's 'QVariant QRangeModelImplBase::headerData(int section,
    Qt::Orientation orientation, int role) const' through Qt's
    'call<QRangeModelImplBase::HeaderData>', as Qt's QRangeModel calls it.
    Written by hand on 2026-12-12, on the ritual written by hand
    'ritual_cute_range_model_impl_header_data'.

    Qt declares the function in QRangeModelImplBase and defines it nowhere:
    its class template QRangeModelImpl fills it in for the range of each
    QRangeModel, and Qt reaches it through the table of that implementation
    alone; see '_requireFilledIn'.

    Qt's own words: Qt keeps QRangeModelImplBase out of its documentation.

    Parameters
    ----------

    section : int
      Passed on as it is.

    orientation : Qt.Orientation
      Passed on as its number.

    role : int
      Passed on as it is.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.

    Raises
    ------

    TypeError
      Python made this QRangeModelImplBase itself, by
      'QRangeModelImplBase(...)': no implementation stands behind it.
    """
    #  QVariant QRangeModelImplBase::headerData(int section,
    #      Qt::Orientation orientation, int role) const
    self._requireFilledIn('headerData')
    address = self.uglySide.call(
        'ritual_cute_range_model_impl_header_data',
        section, orientation.value, role,
    )
    from . import QVariant
    return QVariant._cuteOwning(address)

  @overload(int, int, QModelIndex)
  def index(self, row: int, column: int, parent: QModelIndex) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex QRangeModelImplBase::index(int row, int column,
    const QModelIndex &parent) const' through Qt's
    'call<QRangeModelImplBase::Index>', as Qt's QRangeModel calls it. Written
    by hand on 2026-12-12, on the ritual written by hand
    'ritual_cute_range_model_impl_index'.

    Qt declares the function in QRangeModelImplBase and defines it nowhere:
    its class template QRangeModelImpl fills it in for the range of each
    QRangeModel, and Qt reaches it through the table of that implementation
    alone; see '_requireFilledIn'.

    Qt's own words: Qt keeps QRangeModelImplBase out of its documentation.

    Parameters
    ----------

    row : int
      Passed on as it is.

    column : int
      Passed on as it is.

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    QModelIndex
      A new cute QModelIndex around the copy Qt gave back. Python owns it.

    Raises
    ------

    TypeError
      Python made this QRangeModelImplBase itself, by
      'QRangeModelImplBase(...)': no implementation stands behind it.
    """
    #  QModelIndex QRangeModelImplBase::index(int row, int column, const
    #      QModelIndex &parent) const
    self._requireFilledIn('index')
    address = self.uglySide.call(
        'ritual_cute_range_model_impl_index',
        row, column, self._valueOf(parent),
    )
    from . import QModelIndex
    return QModelIndex._cuteOwning(address)

  @overload(int, int, QModelIndex)
  def insertColumns(
      self,
      column: int,
      count: int,
      parent: QModelIndex,
  ) -> bool:
    """
    Calls Qt's 'bool QRangeModelImplBase::insertColumns(int column, int
    count, const QModelIndex &parent)' through Qt's
    'call<QRangeModelImplBase::InsertColumns>', as Qt's QRangeModel calls it.
    Written by hand on 2026-12-12, on the ritual written by hand
    'ritual_cute_range_model_impl_insert_columns'.

    Qt declares the function in QRangeModelImplBase and defines it nowhere:
    its class template QRangeModelImpl fills it in for the range of each
    QRangeModel, and Qt reaches it through the table of that implementation
    alone; see '_requireFilledIn'.

    Qt's own words: Qt keeps QRangeModelImplBase out of its documentation.

    Parameters
    ----------

    column : int
      Passed on as it is.

    count : int
      Passed on as it is.

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Raises
    ------

    TypeError
      Python made this QRangeModelImplBase itself, by
      'QRangeModelImplBase(...)': no implementation stands behind it.
    """
    #  bool QRangeModelImplBase::insertColumns(int column, int count, const
    #      QModelIndex &parent)
    self._requireFilledIn('insertColumns')
    return self.uglySide.call(
        'ritual_cute_range_model_impl_insert_columns',
        column, count, self._valueOf(parent),
    )

  @overload(int, int, QModelIndex)
  def insertRows(self, row: int, count: int, parent: QModelIndex) -> bool:
    """
    Calls Qt's 'bool QRangeModelImplBase::insertRows(int row, int count,
    const QModelIndex &parent)' through Qt's
    'call<QRangeModelImplBase::InsertRows>', as Qt's QRangeModel calls it.
    Written by hand on 2026-12-12, on the ritual written by hand
    'ritual_cute_range_model_impl_insert_rows'.

    Qt declares the function in QRangeModelImplBase and defines it nowhere:
    its class template QRangeModelImpl fills it in for the range of each
    QRangeModel, and Qt reaches it through the table of that implementation
    alone; see '_requireFilledIn'.

    Qt's own words: Qt keeps QRangeModelImplBase out of its documentation.

    Parameters
    ----------

    row : int
      Passed on as it is.

    count : int
      Passed on as it is.

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Raises
    ------

    TypeError
      Python made this QRangeModelImplBase itself, by
      'QRangeModelImplBase(...)': no implementation stands behind it.
    """
    #  bool QRangeModelImplBase::insertRows(int row, int count, const
    #      QModelIndex &parent)
    self._requireFilledIn('insertRows')
    return self.uglySide.call(
        'ritual_cute_range_model_impl_insert_rows',
        row, count, self._valueOf(parent),
    )

  def interfaceVersion(self) -> int:
    """
    Calls Qt's 'void QRangeModelImplBase::interfaceVersion(int &version)
    const' through Qt's 'call<QRangeModelImplBase::InterfaceVersion>', as
    Qt's QRangeModel calls it. Written by hand on 2026-12-12, on the ritual
    written by hand 'ritual_cute_range_model_impl_interface_version'.

    Qt declares the function in QRangeModelImplBase and defines it nowhere:
    its class template QRangeModelImpl fills it in for the range of each
    QRangeModel, and Qt reaches it through the table of that implementation
    alone; see '_requireFilledIn'.

    Qt hands the function an 'int' to write the version of Qt the
    implementation was written for into, as QT_VERSION has it (0x060C00 for
    6.12.0), and gives what it holds then: Python gives that number. As Qt's
    QRangeModel does, the 'int' holds -1 first, which is what comes back from
    an implementation written for a Qt older than 6.12, whose table has no
    such function.

    Qt's own words: Qt keeps QRangeModelImplBase out of its documentation.

    Returns
    -------

    int
      The number Qt wrote, or -1; see above.

    Raises
    ------

    TypeError
      Python made this QRangeModelImplBase itself, by
      'QRangeModelImplBase(...)': no implementation stands behind it.
    """
    #  void QRangeModelImplBase::interfaceVersion(int &version) const
    self._requireFilledIn('interfaceVersion')
    import ctypes
    version = ctypes.c_int(-1)
    self.uglySide.call(
        'ritual_cute_range_model_impl_interface_version',
        ctypes.addressof(version),
    )
    return version.value

  def invalidateCaches(self) -> None:
    """
    Calls Qt's 'void QRangeModelImplBase::invalidateCaches()' through Qt's
    'call<QRangeModelImplBase::InvalidateCaches>', as Qt's QRangeModel calls
    it. Written by hand on 2026-12-12, on the ritual written by hand
    'ritual_cute_range_model_impl_invalidate_caches'.

    Qt declares the function in QRangeModelImplBase and defines it nowhere:
    its class template QRangeModelImpl fills it in for the range of each
    QRangeModel, and Qt reaches it through the table of that implementation
    alone; see '_requireFilledIn'.

    Qt's own words: Qt keeps QRangeModelImplBase out of its documentation.

    Raises
    ------

    TypeError
      Python made this QRangeModelImplBase itself, by
      'QRangeModelImplBase(...)': no implementation stands behind it.
    """
    #  void QRangeModelImplBase::invalidateCaches()
    self._requireFilledIn('invalidateCaches')
    self.uglySide.call(
        'ritual_cute_range_model_impl_invalidate_caches',
    )

  @overload(QModelIndex)
  def itemData(self, index: QModelIndex) -> QMap[int, QVariant]:
    """
    Calls Qt's 'QMap<int, QVariant> QRangeModelImplBase::itemData(const
    QModelIndex &index) const' through Qt's
    'call<QRangeModelImplBase::ItemData>', as Qt's QRangeModel calls it.
    Written by hand on 2026-12-12, on the ritual written by hand
    'ritual_cute_range_model_impl_item_data'.

    Qt declares the function in QRangeModelImplBase and defines it nowhere:
    its class template QRangeModelImpl fills it in for the range of each
    QRangeModel, and Qt reaches it through the table of that implementation
    alone; see '_requireFilledIn'.

    Qt's own words: Qt keeps QRangeModelImplBase out of its documentation.

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    QMap[int, QVariant]
      A new cute map around the copy Qt gave back. Python owns it.

    Raises
    ------

    TypeError
      Python made this QRangeModelImplBase itself, by
      'QRangeModelImplBase(...)': no implementation stands behind it.
    """
    #  QMap<int, QVariant> QRangeModelImplBase::itemData(const QModelIndex
    #      &index) const
    self._requireFilledIn('itemData')
    address = self.uglySide.call(
        'ritual_cute_range_model_impl_item_data',
        self._valueOf(index),
    )
    from . import QMap, QVariant
    return QMap[int, QVariant]._cuteOwning(address)

  @overload(QModelIndex, Qt.ItemDataRole, QVariant, int, Qt.MatchFlags)
  def match(
      self,
      start: QModelIndex,
      role: Qt.ItemDataRole,
      value: QVariant,
      hits: int,
      flags: Qt.MatchFlags,
  ) -> QList[QModelIndex]:
    """
    Calls Qt's 'QModelIndexList QRangeModelImplBase::match(const QModelIndex
    &start, int role, const QVariant &value, int hits, Qt::MatchFlags flags)
    const' through Qt's 'call<QRangeModelImplBase::Match>', as Qt's
    QRangeModel calls it, with a role Qt names, as 'Qt.DisplayRole': Qt
    declares an 'int' where its callers pass a member of 'Qt::ItemDataRole',
    and C++ makes the number of the member unasked. Written by hand on
    2026-12-12, on the ritual written by hand
    'ritual_cute_range_model_impl_match'.

    Qt declares the function in QRangeModelImplBase and defines it nowhere:
    its class template QRangeModelImpl fills it in for the range of each
    QRangeModel, and Qt reaches it through the table of that implementation
    alone; see '_requireFilledIn'.

    Qt added it to the table in Qt 6.12: on an implementation written for an
    older Qt, as 'interfaceVersion' tells, it is refused, where Qt's
    QRangeModel does without it. Such a table has no such function, and C++'s
    call would read a result nobody wrote.

    Qt's own words: Qt keeps QRangeModelImplBase out of its documentation.

    Parameters
    ----------

    start : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    role : Qt.ItemDataRole
      Passed on as its number.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    hits : int
      Passed on as it is.

    flags : Qt.MatchFlags
      Passed on as its number.

    Returns
    -------

    QList[QModelIndex]
      A new cute list around the copy Qt gave back. Python owns it.

    Raises
    ------

    TypeError
      Python made this QRangeModelImplBase itself, by
      'QRangeModelImplBase(...)': no implementation stands behind it.

    RuntimeError
      The implementation was written for a Qt older than 6.12.
    """
    #  QModelIndexList QRangeModelImplBase::match(const QModelIndex &start,
    #      int role, const QVariant &value, int hits, Qt::MatchFlags flags)
    #      const
    self._requireFilledIn('match', 0x060C00)
    address = self.uglySide.call(
        'ritual_cute_range_model_impl_match',
        self._valueOf(start), role.value, self._valueOf(value), hits,
        flags.value,
    )
    from . import QModelIndex
    return QList[QModelIndex]._cuteOwning(address)

  @overload(QModelIndex, int, QVariant, int, Qt.MatchFlags)
  def match(
      self,
      start: QModelIndex,
      role: int,
      value: QVariant,
      hits: int,
      flags: Qt.MatchFlags,
  ) -> QList[QModelIndex]:
    """
    Calls Qt's 'QModelIndexList QRangeModelImplBase::match(const QModelIndex
    &start, int role, const QVariant &value, int hits, Qt::MatchFlags flags)
    const' through Qt's 'call<QRangeModelImplBase::Match>', as Qt's
    QRangeModel calls it, with a role given by its number, as a role of a
    program's own, 'Qt.UserRole + 1'. Written by hand on 2026-12-12, on the
    ritual written by hand 'ritual_cute_range_model_impl_match'.

    Qt declares the function in QRangeModelImplBase and defines it nowhere:
    its class template QRangeModelImpl fills it in for the range of each
    QRangeModel, and Qt reaches it through the table of that implementation
    alone; see '_requireFilledIn'.

    Qt added it to the table in Qt 6.12: on an implementation written for an
    older Qt, as 'interfaceVersion' tells, it is refused, where Qt's
    QRangeModel does without it. Such a table has no such function, and C++'s
    call would read a result nobody wrote.

    Qt's own words: Qt keeps QRangeModelImplBase out of its documentation.

    Parameters
    ----------

    start : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    role : int
      Passed on as it is.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    hits : int
      Passed on as it is.

    flags : Qt.MatchFlags
      Passed on as its number.

    Returns
    -------

    QList[QModelIndex]
      A new cute list around the copy Qt gave back. Python owns it.

    Raises
    ------

    TypeError
      Python made this QRangeModelImplBase itself, by
      'QRangeModelImplBase(...)': no implementation stands behind it.

    RuntimeError
      The implementation was written for a Qt older than 6.12.
    """
    #  QModelIndexList QRangeModelImplBase::match(const QModelIndex &start,
    #      int role, const QVariant &value, int hits, Qt::MatchFlags flags)
    #      const
    self._requireFilledIn('match', 0x060C00)
    address = self.uglySide.call(
        'ritual_cute_range_model_impl_match',
        self._valueOf(start), role, self._valueOf(value), hits, flags.value,
    )
    from . import QModelIndex
    return QList[QModelIndex]._cuteOwning(address)

  @overload(QList[QModelIndex])
  def mimeData(self, indexes: QList[QModelIndex]) -> Optional[QMimeData]:
    """
    Calls Qt's 'QMimeData *QRangeModelImplBase::mimeData(const
    QModelIndexList &indexes) const' through Qt's
    'call<QRangeModelImplBase::MimeData>', as Qt's QRangeModel calls it.
    Written by hand on 2026-12-12, on the ritual written by hand
    'ritual_cute_range_model_impl_mime_data'.

    Qt declares the function in QRangeModelImplBase and defines it nowhere:
    its class template QRangeModelImpl fills it in for the range of each
    QRangeModel, and Qt reaches it through the table of that implementation
    alone; see '_requireFilledIn'.

    Qt's QRangeModel groups the indexes by row first; this calls the
    implementation with the indexes as given.

    Qt added it to the table in Qt 6.12: on an implementation written for an
    older Qt, as 'interfaceVersion' tells, it is refused, where Qt's
    QRangeModel does without it. Such a table has no such function, and C++'s
    call would read a result nobody wrote.

    Qt's own words: Qt keeps QRangeModelImplBase out of its documentation.

    Parameters
    ----------

    indexes : QList[QModelIndex]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    Optional[QMimeData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object. The implementation makes it anew, and whoever asked owns it,
      as in C++.

    Raises
    ------

    TypeError
      Python made this QRangeModelImplBase itself, by
      'QRangeModelImplBase(...)': no implementation stands behind it.

    RuntimeError
      The implementation was written for a Qt older than 6.12.
    """
    #  QMimeData *QRangeModelImplBase::mimeData(const QModelIndexList
    #      &indexes) const
    self._requireFilledIn('mimeData', 0x060C00)
    address = self.uglySide.call(
        'ritual_cute_range_model_impl_mime_data',
        self._valueOf(indexes),
    )
    from . import QMimeData
    return QMimeData._cuteAt(address)

  def mimeTypes(self) -> QStringList:
    """
    Calls Qt's 'QStringList QRangeModelImplBase::mimeTypes() const' through
    Qt's 'call<QRangeModelImplBase::MimeTypes>', as Qt's QRangeModel calls
    it. Written by hand on 2026-12-12, on the ritual written by hand
    'ritual_cute_range_model_impl_mime_types'.

    Qt declares the function in QRangeModelImplBase and defines it nowhere:
    its class template QRangeModelImpl fills it in for the range of each
    QRangeModel, and Qt reaches it through the table of that implementation
    alone; see '_requireFilledIn'.

    Qt added it to the table in Qt 6.12: on an implementation written for an
    older Qt, as 'interfaceVersion' tells, it is refused, where Qt's
    QRangeModel does without it. Such a table has no such function, and C++'s
    call would read a result nobody wrote.

    Qt's own words: Qt keeps QRangeModelImplBase out of its documentation.

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.

    Raises
    ------

    TypeError
      Python made this QRangeModelImplBase itself, by
      'QRangeModelImplBase(...)': no implementation stands behind it.

    RuntimeError
      The implementation was written for a Qt older than 6.12.
    """
    #  QStringList QRangeModelImplBase::mimeTypes() const
    self._requireFilledIn('mimeTypes', 0x060C00)
    address = self.uglySide.call(
        'ritual_cute_range_model_impl_mime_types',
    )
    from . import QStringList
    return QStringList._cuteOwning(address)

  @overload(QModelIndex, int, int, QModelIndex, int)
  def moveColumns(
      self,
      sourceParent: QModelIndex,
      sourceColumn: int,
      count: int,
      destParent: QModelIndex,
      destColumn: int,
  ) -> bool:
    """
    Calls Qt's 'bool QRangeModelImplBase::moveColumns(const QModelIndex
    &sourceParent, int sourceColumn, int count, const QModelIndex
    &destParent, int destColumn)' through Qt's
    'call<QRangeModelImplBase::MoveColumns>', as Qt's QRangeModel calls it.
    Written by hand on 2026-12-12, on the ritual written by hand
    'ritual_cute_range_model_impl_move_columns'.

    Qt declares the function in QRangeModelImplBase and defines it nowhere:
    its class template QRangeModelImpl fills it in for the range of each
    QRangeModel, and Qt reaches it through the table of that implementation
    alone; see '_requireFilledIn'.

    Qt's own words: Qt keeps QRangeModelImplBase out of its documentation.

    Parameters
    ----------

    sourceParent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    sourceColumn : int
      Passed on as it is.

    count : int
      Passed on as it is.

    destParent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    destColumn : int
      Passed on as it is.

    Raises
    ------

    TypeError
      Python made this QRangeModelImplBase itself, by
      'QRangeModelImplBase(...)': no implementation stands behind it.
    """
    #  bool QRangeModelImplBase::moveColumns(const QModelIndex
    #      &sourceParent, int sourceColumn, int count, const QModelIndex
    #      &destParent, int destColumn)
    self._requireFilledIn('moveColumns')
    return self.uglySide.call(
        'ritual_cute_range_model_impl_move_columns',
        self._valueOf(sourceParent), sourceColumn, count,
        self._valueOf(destParent), destColumn,
    )

  @overload(QModelIndex, int, int, QModelIndex, int)
  def moveRows(
      self,
      sourceParent: QModelIndex,
      sourceRow: int,
      count: int,
      destParent: QModelIndex,
      destRow: int,
  ) -> bool:
    """
    Calls Qt's 'bool QRangeModelImplBase::moveRows(const QModelIndex
    &sourceParent, int sourceRow, int count, const QModelIndex &destParent,
    int destRow)' through Qt's 'call<QRangeModelImplBase::MoveRows>', as Qt's
    QRangeModel calls it. Written by hand on 2026-12-12, on the ritual
    written by hand 'ritual_cute_range_model_impl_move_rows'.

    Qt declares the function in QRangeModelImplBase and defines it nowhere:
    its class template QRangeModelImpl fills it in for the range of each
    QRangeModel, and Qt reaches it through the table of that implementation
    alone; see '_requireFilledIn'.

    Qt's own words: Qt keeps QRangeModelImplBase out of its documentation.

    Parameters
    ----------

    sourceParent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    sourceRow : int
      Passed on as it is.

    count : int
      Passed on as it is.

    destParent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    destRow : int
      Passed on as it is.

    Raises
    ------

    TypeError
      Python made this QRangeModelImplBase itself, by
      'QRangeModelImplBase(...)': no implementation stands behind it.
    """
    #  bool QRangeModelImplBase::moveRows(const QModelIndex &sourceParent,
    #      int sourceRow, int count, const QModelIndex &destParent, int
    #      destRow)
    self._requireFilledIn('moveRows')
    return self.uglySide.call(
        'ritual_cute_range_model_impl_move_rows',
        self._valueOf(sourceParent), sourceRow, count,
        self._valueOf(destParent), destRow,
    )

  @overload(QModelIndex, QModelRoleDataSpan)
  def multiData(
      self,
      index: QModelIndex,
      roleDataSpan: QModelRoleDataSpan,
  ) -> None:
    """
    Calls Qt's 'void QRangeModelImplBase::multiData(const QModelIndex &index,
    QModelRoleDataSpan roleDataSpan) const' through Qt's
    'call<QRangeModelImplBase::MultiData>', as Qt's QRangeModel calls it.
    Written by hand on 2026-12-12, on the ritual written by hand
    'ritual_cute_range_model_impl_multi_data'.

    Qt declares the function in QRangeModelImplBase and defines it nowhere:
    its class template QRangeModelImpl fills it in for the range of each
    QRangeModel, and Qt reaches it through the table of that implementation
    alone; see '_requireFilledIn'.

    Qt added it to the table in Qt 6.11: on an implementation written for an
    older Qt, as 'interfaceVersion' tells, it is refused, where Qt's
    QRangeModel does without it. Such a table has no such function, and C++'s
    call would do nothing.

    Qt's own words: Qt keeps QRangeModelImplBase out of its documentation.

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    roleDataSpan : QModelRoleDataSpan
      Passed on as a value: Qt reads the C++ QModelRoleDataSpan, which stays
      Python's own; the implementation writes the data of each role into the
      QModelRoleData it spans.

    Raises
    ------

    TypeError
      Python made this QRangeModelImplBase itself, by
      'QRangeModelImplBase(...)': no implementation stands behind it.

    RuntimeError
      The implementation was written for a Qt older than 6.11.
    """
    #  void QRangeModelImplBase::multiData(const QModelIndex &index,
    #      QModelRoleDataSpan roleDataSpan) const
    self._requireFilledIn('multiData', 0x060B00)
    self.uglySide.call(
        'ritual_cute_range_model_impl_multi_data',
        self._valueOf(index), self._valueOf(roleDataSpan),
    )

  @overload(QModelIndex)
  def parent(self, child: QModelIndex) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex QRangeModelImplBase::parent(const QModelIndex
    &child) const' through Qt's 'call<QRangeModelImplBase::Parent>', as Qt's
    QRangeModel calls it. Written by hand on 2026-12-12, on the ritual
    written by hand 'ritual_cute_range_model_impl_parent'.

    Qt declares the function in QRangeModelImplBase and defines it nowhere:
    its class template QRangeModelImpl fills it in for the range of each
    QRangeModel, and Qt reaches it through the table of that implementation
    alone; see '_requireFilledIn'.

    Qt's own words: Qt keeps QRangeModelImplBase out of its documentation.

    Parameters
    ----------

    child : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    QModelIndex
      A new cute QModelIndex around the copy Qt gave back. Python owns it.

    Raises
    ------

    TypeError
      Python made this QRangeModelImplBase itself, by
      'QRangeModelImplBase(...)': no implementation stands behind it.
    """
    #  QModelIndex QRangeModelImplBase::parent(const QModelIndex &child)
    #      const
    self._requireFilledIn('parent')
    address = self.uglySide.call(
        'ritual_cute_range_model_impl_parent',
        self._valueOf(child),
    )
    from . import QModelIndex
    return QModelIndex._cuteOwning(address)

  @overload(int, int, QModelIndex)
  def removeColumns(
      self,
      column: int,
      count: int,
      parent: QModelIndex,
  ) -> bool:
    """
    Calls Qt's 'bool QRangeModelImplBase::removeColumns(int column, int
    count, const QModelIndex &parent)' through Qt's
    'call<QRangeModelImplBase::RemoveColumns>', as Qt's QRangeModel calls it.
    Written by hand on 2026-12-12, on the ritual written by hand
    'ritual_cute_range_model_impl_remove_columns'.

    Qt declares the function in QRangeModelImplBase and defines it nowhere:
    its class template QRangeModelImpl fills it in for the range of each
    QRangeModel, and Qt reaches it through the table of that implementation
    alone; see '_requireFilledIn'.

    Qt's own words: Qt keeps QRangeModelImplBase out of its documentation.

    Parameters
    ----------

    column : int
      Passed on as it is.

    count : int
      Passed on as it is.

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Raises
    ------

    TypeError
      Python made this QRangeModelImplBase itself, by
      'QRangeModelImplBase(...)': no implementation stands behind it.
    """
    #  bool QRangeModelImplBase::removeColumns(int column, int count, const
    #      QModelIndex &parent)
    self._requireFilledIn('removeColumns')
    return self.uglySide.call(
        'ritual_cute_range_model_impl_remove_columns',
        column, count, self._valueOf(parent),
    )

  @overload(int, int, QModelIndex)
  def removeRows(self, row: int, count: int, parent: QModelIndex) -> bool:
    """
    Calls Qt's 'bool QRangeModelImplBase::removeRows(int row, int count,
    const QModelIndex &parent)' through Qt's
    'call<QRangeModelImplBase::RemoveRows>', as Qt's QRangeModel calls it.
    Written by hand on 2026-12-12, on the ritual written by hand
    'ritual_cute_range_model_impl_remove_rows'.

    Qt declares the function in QRangeModelImplBase and defines it nowhere:
    its class template QRangeModelImpl fills it in for the range of each
    QRangeModel, and Qt reaches it through the table of that implementation
    alone; see '_requireFilledIn'.

    Qt's own words: Qt keeps QRangeModelImplBase out of its documentation.

    Parameters
    ----------

    row : int
      Passed on as it is.

    count : int
      Passed on as it is.

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Raises
    ------

    TypeError
      Python made this QRangeModelImplBase itself, by
      'QRangeModelImplBase(...)': no implementation stands behind it.
    """
    #  bool QRangeModelImplBase::removeRows(int row, int count, const
    #      QModelIndex &parent)
    self._requireFilledIn('removeRows')
    return self.uglySide.call(
        'ritual_cute_range_model_impl_remove_rows',
        row, count, self._valueOf(parent),
    )

  @overload(QModelIndex)
  def rowCount(self, parent: QModelIndex) -> int:
    """
    Calls Qt's 'int QRangeModelImplBase::rowCount(const QModelIndex &parent)
    const' through Qt's 'call<QRangeModelImplBase::RowCount>', as Qt's
    QRangeModel calls it. Written by hand on 2026-12-12, on the ritual
    written by hand 'ritual_cute_range_model_impl_row_count'.

    Qt declares the function in QRangeModelImplBase and defines it nowhere:
    its class template QRangeModelImpl fills it in for the range of each
    QRangeModel, and Qt reaches it through the table of that implementation
    alone; see '_requireFilledIn'.

    Qt's own words: Qt keeps QRangeModelImplBase out of its documentation.

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Raises
    ------

    TypeError
      Python made this QRangeModelImplBase itself, by
      'QRangeModelImplBase(...)': no implementation stands behind it.
    """
    #  int QRangeModelImplBase::rowCount(const QModelIndex &parent) const
    self._requireFilledIn('rowCount')
    return self.uglySide.call(
        'ritual_cute_range_model_impl_row_count',
        self._valueOf(parent),
    )

  def setAutoConnectPolicy(self) -> None:
    """
    Calls Qt's 'void QRangeModelImplBase::setAutoConnectPolicy()' through
    Qt's 'call<QRangeModelImplBase::SetAutoConnectPolicy>', as Qt's
    QRangeModel calls it. Written by hand on 2026-12-12, on the ritual
    written by hand 'ritual_cute_range_model_impl_set_auto_connect_policy'.

    Qt declares the function in QRangeModelImplBase and defines it nowhere:
    its class template QRangeModelImpl fills it in for the range of each
    QRangeModel, and Qt reaches it through the table of that implementation
    alone; see '_requireFilledIn'.

    Qt's own words: Qt keeps QRangeModelImplBase out of its documentation.

    Raises
    ------

    TypeError
      Python made this QRangeModelImplBase itself, by
      'QRangeModelImplBase(...)': no implementation stands behind it.
    """
    #  void QRangeModelImplBase::setAutoConnectPolicy()
    self._requireFilledIn('setAutoConnectPolicy')
    self.uglySide.call(
        'ritual_cute_range_model_impl_set_auto_connect_policy',
    )

  @overload(QModelIndex, QVariant, int)
  def setData(self, index: QModelIndex, data: QVariant, role: int) -> bool:
    """
    Calls Qt's 'bool QRangeModelImplBase::setData(const QModelIndex &index,
    const QVariant &data, int role)' through Qt's
    'call<QRangeModelImplBase::SetData>', as Qt's QRangeModel calls it.
    Written by hand on 2026-12-12, on the ritual written by hand
    'ritual_cute_range_model_impl_set_data'.

    Qt declares the function in QRangeModelImplBase and defines it nowhere:
    its class template QRangeModelImpl fills it in for the range of each
    QRangeModel, and Qt reaches it through the table of that implementation
    alone; see '_requireFilledIn'.

    Qt's own words: Qt keeps QRangeModelImplBase out of its documentation.

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    data : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    role : int
      Passed on as it is.

    Raises
    ------

    TypeError
      Python made this QRangeModelImplBase itself, by
      'QRangeModelImplBase(...)': no implementation stands behind it.
    """
    #  bool QRangeModelImplBase::setData(const QModelIndex &index, const
    #      QVariant &data, int role)
    self._requireFilledIn('setData')
    return self.uglySide.call(
        'ritual_cute_range_model_impl_set_data',
        self._valueOf(index), self._valueOf(data), role,
    )

  @overload(int, Qt.Orientation, QVariant, int)
  def setHeaderData(
      self,
      section: int,
      orientation: Qt.Orientation,
      data: QVariant,
      role: int,
  ) -> bool:
    """
    Calls Qt's 'bool QRangeModelImplBase::setHeaderData(int section,
    Qt::Orientation orientation, const QVariant &data, int role)' through
    Qt's 'call<QRangeModelImplBase::SetHeaderData>', as Qt's QRangeModel
    calls it. Written by hand on 2026-12-12, on the ritual written by hand
    'ritual_cute_range_model_impl_set_header_data'.

    Qt declares the function in QRangeModelImplBase and defines it nowhere:
    its class template QRangeModelImpl fills it in for the range of each
    QRangeModel, and Qt reaches it through the table of that implementation
    alone; see '_requireFilledIn'.

    Qt's own words: Qt keeps QRangeModelImplBase out of its documentation.

    Parameters
    ----------

    section : int
      Passed on as it is.

    orientation : Qt.Orientation
      Passed on as its number.

    data : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    role : int
      Passed on as it is.

    Raises
    ------

    TypeError
      Python made this QRangeModelImplBase itself, by
      'QRangeModelImplBase(...)': no implementation stands behind it.
    """
    #  bool QRangeModelImplBase::setHeaderData(int section, Qt::Orientation
    #      orientation, const QVariant &data, int role)
    self._requireFilledIn('setHeaderData')
    return self.uglySide.call(
        'ritual_cute_range_model_impl_set_header_data',
        section, orientation.value, self._valueOf(data), role,
    )

  @overload(QModelIndex, QMap[int, QVariant])
  def setItemData(
      self,
      index: QModelIndex,
      data: QMap[int, QVariant],
  ) -> bool:
    """
    Calls Qt's 'bool QRangeModelImplBase::setItemData(const QModelIndex
    &index, const QMap<int, QVariant> &data)' through Qt's
    'call<QRangeModelImplBase::SetItemData>', as Qt's QRangeModel calls it.
    Written by hand on 2026-12-12, on the ritual written by hand
    'ritual_cute_range_model_impl_set_item_data'.

    Qt declares the function in QRangeModelImplBase and defines it nowhere:
    its class template QRangeModelImpl fills it in for the range of each
    QRangeModel, and Qt reaches it through the table of that implementation
    alone; see '_requireFilledIn'.

    Qt's own words: Qt keeps QRangeModelImplBase out of its documentation.

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    data : QMap[int, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.

    Raises
    ------

    TypeError
      Python made this QRangeModelImplBase itself, by
      'QRangeModelImplBase(...)': no implementation stands behind it.
    """
    #  bool QRangeModelImplBase::setItemData(const QModelIndex &index,
    #      const QMap<int, QVariant> &data)
    self._requireFilledIn('setItemData')
    return self.uglySide.call(
        'ritual_cute_range_model_impl_set_item_data',
        self._valueOf(index), self._valueOf(data),
    )

  @overload(int, int, QModelIndex)
  def sibling(
      self,
      row: int,
      column: int,
      index: QModelIndex,
  ) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex QRangeModelImplBase::sibling(int row, int column,
    const QModelIndex &index) const' through Qt's
    'call<QRangeModelImplBase::Sibling>', as Qt's QRangeModel calls it.
    Written by hand on 2026-12-12, on the ritual written by hand
    'ritual_cute_range_model_impl_sibling'.

    Qt declares the function in QRangeModelImplBase and defines it nowhere:
    its class template QRangeModelImpl fills it in for the range of each
    QRangeModel, and Qt reaches it through the table of that implementation
    alone; see '_requireFilledIn'.

    Qt's own words: Qt keeps QRangeModelImplBase out of its documentation.

    Parameters
    ----------

    row : int
      Passed on as it is.

    column : int
      Passed on as it is.

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    QModelIndex
      A new cute QModelIndex around the copy Qt gave back. Python owns it.

    Raises
    ------

    TypeError
      Python made this QRangeModelImplBase itself, by
      'QRangeModelImplBase(...)': no implementation stands behind it.
    """
    #  QModelIndex QRangeModelImplBase::sibling(int row, int column, const
    #      QModelIndex &index) const
    self._requireFilledIn('sibling')
    address = self.uglySide.call(
        'ritual_cute_range_model_impl_sibling',
        row, column, self._valueOf(index),
    )
    from . import QModelIndex
    return QModelIndex._cuteOwning(address)

  @overload(int, Qt.SortOrder)
  def sort(self, column: int, order: Qt.SortOrder) -> None:
    """
    Calls Qt's 'void QRangeModelImplBase::sort(int column, Qt::SortOrder
    order)' through Qt's 'call<QRangeModelImplBase::Sort>', as Qt's
    QRangeModel calls it. Written by hand on 2026-12-12, on the ritual
    written by hand 'ritual_cute_range_model_impl_sort'.

    Qt declares the function in QRangeModelImplBase and defines it nowhere:
    its class template QRangeModelImpl fills it in for the range of each
    QRangeModel, and Qt reaches it through the table of that implementation
    alone; see '_requireFilledIn'.

    Qt added it to the table in Qt 6.12: on an implementation written for an
    older Qt, as 'interfaceVersion' tells, it is refused, where Qt's
    QRangeModel does without it. Such a table has no such function, and C++'s
    call would do nothing.

    Qt's own words: Qt keeps QRangeModelImplBase out of its documentation.

    Parameters
    ----------

    column : int
      Passed on as it is.

    order : Qt.SortOrder
      Passed on as its number.

    Raises
    ------

    TypeError
      Python made this QRangeModelImplBase itself, by
      'QRangeModelImplBase(...)': no implementation stands behind it.

    RuntimeError
      The implementation was written for a Qt older than 6.12.
    """
    #  void QRangeModelImplBase::sort(int column, Qt::SortOrder order)
    self._requireFilledIn('sort', 0x060C00)
    self.uglySide.call(
        'ritual_cute_range_model_impl_sort',
        column, order.value,
    )
