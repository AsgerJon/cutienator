"""
VDMAbstractItemModelDataType binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlModels/6.12.0/QtQmlModels/private/qqmldmabstractitemmodeldata_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means VDMAbstractItemModelDataType to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QAbstractDynamicMetaObject, QHash, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QObject, QVariant
  from . import QQmlAdaptorModel
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QObject = WAIT['QObject']
  QQmlAdaptorModel = WAIT['QQmlAdaptorModel']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class VDMAbstractItemModelDataType(QAbstractDynamicMetaObject):
  """
  The cute side of Qt's VDMAbstractItemModelDataType: a plain Python object
  standing in front of one C++ VDMAbstractItemModelDataType.

  What exists
  -----------

  Every function of Qt's VDMAbstractItemModelDataType that has a ritual and
  that Python can call so far, 9 names in all: 'replaceWatchedRoles',
  'objectDestroyed', 'rowCount', 'columnCount', 'cleanup',
  'parentModelIndex', 'modelIndex', 'canFetchMore', 'fetchMore'. None can be
  made from Python: one comes out of a function of another class that gives
  one back. The data members of Qt's VDMAbstractItemModelDataType that Python
  can read are attributes, 8 in all: 'prototype', 'propertyRoles',
  'watchedRoleIds', 'watchedRoles', 'roleNames', 'model', 'propertyOffset',
  'signalOffset'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void VDMAbstractItemModelDataType::notifyItems(const
    QVarLengthArray<QQmlGuard<QQmlDMAbstractItemModelData>> &guardedItems,
    int index, QQmlDelegateModel::DelegateModelAccess access) const': names
    'QVarLengthArray<QQmlGuard<QQmlDMAbstractItemModelData>>', which has no
    cute class yet.

  What has no ritual
  ------------------

  8 of the 18 functions Qt declares: 6 leans on 'QQmlDMAbstractItemModelData;
  2 leans on 'QQmlDelegateModelItemObject.

  What to expect
  --------------

  - The C++ VDMAbstractItemModelDataType is created at the first use, not by
    'VDMAbstractItemModelDataType(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ VDMAbstractItemModelDataType.
  - Each name of Qt's VDMAbstractItemModelDataType that has no cute function
    yet, '__init__', 'get_hasModelChildren', 'initializeConstructor',
    'initializeMetaObject', 'notifyItems', holds a function that raises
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
  __qt_class__ = 'VDMAbstractItemModelDataType'

  #  Qt's VDMAbstractItemModelDataType is built on more than one class. The
  #  part of a C++ VDMAbstractItemModelDataType that belongs to a class after
  #  the first begins somewhere inside the object, and the ritual named for
  #  that class gives where; see 'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QAbstractDynamicMetaObject':
          'ritual_cast_VDMAbstractItemModelDataType_QAbstractDynamicMetaObject',
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's VDMAbstractItemModelDataType, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  prototype = Field()
  propertyRoles = Field()
  watchedRoleIds = Field()
  watchedRoles = Field()
  roleNames = Field()
  model = Field()
  propertyOffset = Field()
  signalOffset = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @prototype.GET
  def _getPrototype(self) -> QV4.PersistentValue:
    """
    Reads Qt's data member 'QV4::PersistentValue
    VDMAbstractItemModelDataType::prototype' in place: what it gives stands
    for the member itself, and a change made through it changes this
    VDMAbstractItemModelDataType. It keeps this object alive while it is
    held.
    """
    #  reads the data member QV4::PersistentValue
    #      VDMAbstractItemModelDataType::prototype
    address = self.uglySide.call(
        'ritual_get_28VDMAbstractItemModelDataType9prototype',
    )
    return QV4.PersistentValue._cuteInside(address, self)

  @propertyRoles.GET
  def _getPropertyRoles(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int>
    VDMAbstractItemModelDataType::propertyRoles' in place: what it gives
    stands for the member itself, and a change made through it changes this
    VDMAbstractItemModelDataType. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<int>
    #      VDMAbstractItemModelDataType::propertyRoles
    address = self.uglySide.call(
        'ritual_get_28VDMAbstractItemModelDataType13propertyRoles',
    )
    return QList[int]._cuteInside(address, self)

  @watchedRoleIds.GET
  def _getWatchedRoleIds(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int>
    VDMAbstractItemModelDataType::watchedRoleIds' in place: what it gives
    stands for the member itself, and a change made through it changes this
    VDMAbstractItemModelDataType. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<int>
    #      VDMAbstractItemModelDataType::watchedRoleIds
    address = self.uglySide.call(
        'ritual_get_28VDMAbstractItemModelDataType14watchedRoleIds',
    )
    return QList[int]._cuteInside(address, self)

  @watchedRoles.GET
  def _getWatchedRoles(self) -> QList[QByteArray]:
    """
    Reads Qt's data member 'QList<QByteArray>
    VDMAbstractItemModelDataType::watchedRoles' in place: what it gives
    stands for the member itself, and a change made through it changes this
    VDMAbstractItemModelDataType. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QByteArray>
    #      VDMAbstractItemModelDataType::watchedRoles
    address = self.uglySide.call(
        'ritual_get_28VDMAbstractItemModelDataType12watchedRoles',
    )
    from ..QtCore import QByteArray
    return QList[QByteArray]._cuteInside(address, self)

  @roleNames.GET
  def _getRoleNames(self) -> QHash[QByteArray, int]:
    """
    Reads Qt's data member 'QHash<QByteArray, int>
    VDMAbstractItemModelDataType::roleNames' in place: what it gives stands
    for the member itself, and a change made through it changes this
    VDMAbstractItemModelDataType. It keeps this object alive while it is
    held.
    """
    #  reads the data member QHash<QByteArray, int>
    #      VDMAbstractItemModelDataType::roleNames
    address = self.uglySide.call(
        'ritual_get_28VDMAbstractItemModelDataType9roleNames',
    )
    from ..QtCore import QByteArray
    return QHash[QByteArray, int]._cuteInside(address, self)

  @model.GET
  def _getModel(self) -> Optional[QQmlAdaptorModel]:
    """
    Reads Qt's data member 'QQmlAdaptorModel *
    VDMAbstractItemModelDataType::model'.
    """
    #  reads the data member QQmlAdaptorModel *
    #      VDMAbstractItemModelDataType::model
    address = self.uglySide.call(
        'ritual_get_28VDMAbstractItemModelDataType5model',
    )
    from . import QQmlAdaptorModel
    return QQmlAdaptorModel._cuteAt(address)

  @propertyOffset.GET
  def _getPropertyOffset(self) -> int:
    """
    Reads Qt's data member 'int
    VDMAbstractItemModelDataType::propertyOffset'.
    """
    #  reads the data member int VDMAbstractItemModelDataType::propertyOffset
    return self.uglySide.call(
        'ritual_get_28VDMAbstractItemModelDataType14propertyOffset',
    )

  @signalOffset.GET
  def _getSignalOffset(self) -> int:
    """
    Reads Qt's data member 'int VDMAbstractItemModelDataType::signalOffset'.
    """
    #  reads the data member int VDMAbstractItemModelDataType::signalOffset
    return self.uglySide.call(
        'ritual_get_28VDMAbstractItemModelDataType12signalOffset',
    )

  @overload(QQmlAdaptorModel)
  def rowCount(self, model: QQmlAdaptorModel) -> int:
    """
    Calls Qt's 'int VDMAbstractItemModelDataType::rowCount(const
    QQmlAdaptorModel &model) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/vdmabstractitemmodeldatatype.html#rowCount

    Parameters
    ----------

    model : QQmlAdaptorModel
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  int VDMAbstractItemModelDataType::rowCount(const QQmlAdaptorModel
    #      &model) const
    return self.uglySide.call(
        'ritual_ZNK28VDMAbstractItemModelDataType8rowCountERK16QQmlAdaptorM'
        'odel',
        self._addressOf(model),
    )

  @overload(QQmlAdaptorModel)
  def columnCount(self, model: QQmlAdaptorModel) -> int:
    """
    Calls Qt's 'int VDMAbstractItemModelDataType::columnCount(const
    QQmlAdaptorModel &model) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/vdmabstractitemmodeldatatype.html#columnCount

    Parameters
    ----------

    model : QQmlAdaptorModel
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  int VDMAbstractItemModelDataType::columnCount(const QQmlAdaptorModel
    #      &model) const
    return self.uglySide.call(
        'ritual_ZNK28VDMAbstractItemModelDataType11columnCountERK16QQmlAdap'
        'torModel',
        self._addressOf(model),
    )

  @overload(QQmlAdaptorModel)
  def parentModelIndex(self, model: QQmlAdaptorModel) -> QVariant:
    """
    Calls Qt's 'QVariant VDMAbstractItemModelDataType::parentModelIndex(const
    QQmlAdaptorModel &model) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/vdmabstractitemmodeldatatype.html#parentModelIndex

    Parameters
    ----------

    model : QQmlAdaptorModel
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant VDMAbstractItemModelDataType::parentModelIndex(const
    #      QQmlAdaptorModel &model) const
    address = self.uglySide.call(
        'ritual_ZNK28VDMAbstractItemModelDataType16parentModelIndexERK16QQm'
        'lAdaptorModel',
        self._addressOf(model),
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(QQmlAdaptorModel, int)
  def modelIndex(self, model: QQmlAdaptorModel, index: int) -> QVariant:
    """
    Calls Qt's 'QVariant VDMAbstractItemModelDataType::modelIndex(const
    QQmlAdaptorModel &model, int index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/vdmabstractitemmodeldatatype.html#modelIndex

    Parameters
    ----------

    model : QQmlAdaptorModel
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    index : int
      Passed on as it is.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant VDMAbstractItemModelDataType::modelIndex(const
    #      QQmlAdaptorModel &model, int index) const
    address = self.uglySide.call(
        'ritual_ZNK28VDMAbstractItemModelDataType10modelIndexERK16QQmlAdapt'
        'orModeli',
        self._addressOf(model), index,
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(QQmlAdaptorModel)
  def canFetchMore(self, model: QQmlAdaptorModel) -> bool:
    """
    Calls Qt's 'bool VDMAbstractItemModelDataType::canFetchMore(const
    QQmlAdaptorModel &model) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/vdmabstractitemmodeldatatype.html#canFetchMore

    Parameters
    ----------

    model : QQmlAdaptorModel
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool VDMAbstractItemModelDataType::canFetchMore(const QQmlAdaptorModel
    #      &model) const
    return self.uglySide.call(
        'ritual_ZNK28VDMAbstractItemModelDataType12canFetchMoreERK16QQmlAda'
        'ptorModel',
        self._addressOf(model),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @prototype.SET
  def _setPrototype(self, value: QV4.PersistentValue) -> None:
    """
    Writes Qt's data member 'QV4::PersistentValue
    VDMAbstractItemModelDataType::prototype'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QV4.PersistentValue):
      raise TypeException('prototype', value, QV4.PersistentValue)
    #  writes the data member QV4::PersistentValue
    #      VDMAbstractItemModelDataType::prototype
    self.uglySide.call(
        'ritual_set_28VDMAbstractItemModelDataType9prototype',
        self._valueOf(value),
    )

  @propertyRoles.SET
  def _setPropertyRoles(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int>
    VDMAbstractItemModelDataType::propertyRoles'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('propertyRoles', value, QList[int])
    #  writes the data member QList<int>
    #      VDMAbstractItemModelDataType::propertyRoles
    self.uglySide.call(
        'ritual_set_28VDMAbstractItemModelDataType13propertyRoles',
        self._valueOf(value),
    )

  @watchedRoleIds.SET
  def _setWatchedRoleIds(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int>
    VDMAbstractItemModelDataType::watchedRoleIds'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('watchedRoleIds', value, QList[int])
    #  writes the data member QList<int>
    #      VDMAbstractItemModelDataType::watchedRoleIds
    self.uglySide.call(
        'ritual_set_28VDMAbstractItemModelDataType14watchedRoleIds',
        self._valueOf(value),
    )

  @watchedRoles.SET
  def _setWatchedRoles(self, value: QList[QByteArray]) -> None:
    """
    Writes Qt's data member 'QList<QByteArray>
    VDMAbstractItemModelDataType::watchedRoles'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if isinstance(value, (list, tuple)):
      value = QList[QByteArray](value)
    if not isinstance(value, QList[QByteArray]):
      raise TypeException('watchedRoles', value, QList[QByteArray])
    #  writes the data member QList<QByteArray>
    #      VDMAbstractItemModelDataType::watchedRoles
    self.uglySide.call(
        'ritual_set_28VDMAbstractItemModelDataType12watchedRoles',
        self._valueOf(value),
    )

  @roleNames.SET
  def _setRoleNames(self, value: QHash[QByteArray, int]) -> None:
    """
    Writes Qt's data member 'QHash<QByteArray, int>
    VDMAbstractItemModelDataType::roleNames'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if isinstance(value, (list, tuple)):
      value = QHash[QByteArray, int](value)
    if not isinstance(value, QHash[QByteArray, int]):
      raise TypeException('roleNames', value, QHash[QByteArray, int])
    #  writes the data member QHash<QByteArray, int>
    #      VDMAbstractItemModelDataType::roleNames
    self.uglySide.call(
        'ritual_set_28VDMAbstractItemModelDataType9roleNames',
        self._valueOf(value),
    )

  @model.SET
  def _setModel(self, value: QQmlAdaptorModel) -> None:
    """
    Writes Qt's data member 'QQmlAdaptorModel *
    VDMAbstractItemModelDataType::model'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQmlAdaptorModel
    if not isinstance(value, (QQmlAdaptorModel, NoneType)):
      raise TypeException('model', value, QQmlAdaptorModel, NoneType)
    #  writes the data member QQmlAdaptorModel *
    #      VDMAbstractItemModelDataType::model
    self.uglySide.call(
        'ritual_set_28VDMAbstractItemModelDataType5model',
        self._addressOf(value),
    )

  @propertyOffset.SET
  def _setPropertyOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    VDMAbstractItemModelDataType::propertyOffset'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('propertyOffset', value, int)
    #  writes the data member int
    #      VDMAbstractItemModelDataType::propertyOffset
    self.uglySide.call(
        'ritual_set_28VDMAbstractItemModelDataType14propertyOffset', value,
    )

  @signalOffset.SET
  def _setSignalOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'int VDMAbstractItemModelDataType::signalOffset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('signalOffset', value, int)
    #  writes the data member int VDMAbstractItemModelDataType::signalOffset
    self.uglySide.call(
        'ritual_set_28VDMAbstractItemModelDataType12signalOffset', value,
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
    Qt's 'VDMAbstractItemModelDataType::VDMAbstractItemModelDataType(
    QQmlAdaptorModel *model)': leans on
    'QQmlDMAbstractItemModelData::modelDataChanged()', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'VDMAbstractItemModelDataType.__init__' has no cute function yet. "
        "Qt's "
        "'VDMAbstractItemModelDataType::VDMAbstractItemModelDataType(QQmlAda"
        "ptorModel *model)': leans on "
        "'QQmlDMAbstractItemModelData::modelDataChanged()', which Qt's "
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

  @overload(QQmlAdaptorModel, QList[QByteArray], QList[QByteArray])
  def replaceWatchedRoles(
      self,
      a0: QQmlAdaptorModel,
      oldRoles: QList[QByteArray],
      newRoles: QList[QByteArray],
  ) -> None:
    """
    Calls Qt's 'void
    VDMAbstractItemModelDataType::replaceWatchedRoles(QQmlAdaptorModel &a0,
    const QList<QByteArray> &oldRoles, const QList<QByteArray> &newRoles)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/vdmabstractitemmodeldatatype.html

    Parameters
    ----------

    a0 : QQmlAdaptorModel
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    oldRoles : QList[QByteArray]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    newRoles : QList[QByteArray]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void
    #      VDMAbstractItemModelDataType::replaceWatchedRoles(QQmlAdaptorModel
    #      &a0, const QList<QByteArray> &oldRoles, const QList<QByteArray>
    #      &newRoles) const
    self.uglySide.call(
        'ritual_ZNK28VDMAbstractItemModelDataType19replaceWatchedRolesER16Q'
        'QmlAdaptorModelRK5QListI10QByteArrayES6_',
        self._addressOf(a0), self._valueOf(oldRoles),
        self._valueOf(newRoles),
    )

  @overload(QObject)
  @overload(NoneType)
  def objectDestroyed(self, a0: Optional[QObject]) -> None:
    """
    Calls Qt's 'void VDMAbstractItemModelDataType::objectDestroyed(QObject
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/vdmabstractitemmodeldatatype.html#objectDestroyed

    Parameters
    ----------

    a0 : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void VDMAbstractItemModelDataType::objectDestroyed(QObject *a0)
    self.uglySide.call(
        'ritual_ZN28VDMAbstractItemModelDataType15objectDestroyedEP7QObject',
        self._addressOf(a0, 'QObject'),
    )

  @overload(QQmlAdaptorModel)
  def cleanup(self, a0: QQmlAdaptorModel) -> None:
    """
    Calls Qt's 'void VDMAbstractItemModelDataType::cleanup(QQmlAdaptorModel
    &a0) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/vdmabstractitemmodeldatatype.html#cleanup

    Parameters
    ----------

    a0 : QQmlAdaptorModel
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void VDMAbstractItemModelDataType::cleanup(QQmlAdaptorModel &a0) const
    self.uglySide.call(
        'ritual_ZNK28VDMAbstractItemModelDataType7cleanupER16QQmlAdaptorMod'
        'el',
        self._addressOf(a0),
    )

  @overload(QQmlAdaptorModel)
  def fetchMore(self, model: QQmlAdaptorModel) -> None:
    """
    Calls Qt's 'void VDMAbstractItemModelDataType::fetchMore(QQmlAdaptorModel
    &model) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/vdmabstractitemmodeldatatype.html#fetchMore

    Parameters
    ----------

    model : QQmlAdaptorModel
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void VDMAbstractItemModelDataType::fetchMore(QQmlAdaptorModel &model)
    #      const
    self.uglySide.call(
        'ritual_ZNK28VDMAbstractItemModelDataType9fetchMoreER16QQmlAdaptorM'
        'odel',
        self._addressOf(model),
    )

  @staticmethod
  def get_hasModelChildren(*__, **_) -> Never:
    """
    Qt's 'QV4::ReturnedValue
    VDMAbstractItemModelDataType::get_hasModelChildren(const
    QV4::FunctionObject *b, const QV4::Value *thisObject, const QV4::Value
    *a2, int a3)': leans on 'QQmlDelegateModelItemObject::static_vtbl', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'VDMAbstractItemModelDataType.get_hasModelChildren' has no cute "
        "function yet. Qt's 'QV4::ReturnedValue "
        "VDMAbstractItemModelDataType::get_hasModelChildren(const "
        "QV4::FunctionObject *b, const QV4::Value *thisObject, const "
        "QV4::Value *a2, int a3)': leans on "
        "'QQmlDelegateModelItemObject::static_vtbl', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def initializeConstructor(*__, **_) -> Never:
    """
    Qt's 'void VDMAbstractItemModelDataType::initializeConstructor(
    QQmlAdaptorModelEngineData *const data)': leans on
    'QQmlDelegateModelItemObject::static_vtbl', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'VDMAbstractItemModelDataType.initializeConstructor' has no cute "
        "function yet. Qt's 'void "
        "VDMAbstractItemModelDataType::initializeConstructor(QQmlAdaptorMode"
        "lEngineData *const data)': leans on "
        "'QQmlDelegateModelItemObject::static_vtbl', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def initializeMetaObject(*__, **_) -> Never:
    """
    Qt's 'void VDMAbstractItemModelDataType::initializeMetaObject(const
    QQmlAdaptorModel &model)': leans on
    'QQmlDMAbstractItemModelData::staticMetaObject', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'VDMAbstractItemModelDataType.initializeMetaObject' has no cute "
        "function yet. Qt's 'void "
        "VDMAbstractItemModelDataType::initializeMetaObject(const "
        "QQmlAdaptorModel &model)': leans on "
        "'QQmlDMAbstractItemModelData::staticMetaObject', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def notifyItems(*__, **_) -> Never:
    """
    Qt's 'void VDMAbstractItemModelDataType::notifyItems(const
    QVarLengthArray<QQmlGuard<QQmlDMAbstractItemModelData>> &guardedItems,
    int index, QQmlDelegateModel::DelegateModelAccess access) const': names
    'QVarLengthArray<QQmlGuard<QQmlDMAbstractItemModelData>>', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'VDMAbstractItemModelDataType.notifyItems' has no cute function "
        "yet. Qt's 'void VDMAbstractItemModelDataType::notifyItems(const "
        "QVarLengthArray<QQmlGuard<QQmlDMAbstractItemModelData>> "
        "&guardedItems, int index, QQmlDelegateModel::DelegateModelAccess "
        "access) const': names "
        "'QVarLengthArray<QQmlGuard<QQmlDMAbstractItemModelData>>', which "
        "has no cute class yet.")
