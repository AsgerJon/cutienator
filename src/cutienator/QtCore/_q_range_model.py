"""
QRangeModel binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qrangemodel.h, Qt 6.12.0. Changes made here are lost, save 'data',
#  'match', 'setSortRole', 'sortRoleChanged', written by hand on 2026-12-07,
#  and '__init__', '_getRangeRituals', '_rangeRitual' and '_variantRange',
#  written by hand on 2026-12-14, and 'insertRow', 'insertColumn', written by
#  hand on 2026-12-23, and '_ownIndex', 'data', 'itemData', 'setData',
#  'setItemData', 'clearItemData', 'multiData', 'match', 'flags', 'mimeData',
#  written by hand on 2026-12-23, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from . import Qt, QAbstractItemModel, QHash, QList, QMap, QObject
from . import QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional

  from . import QByteArray, QCollator, QEvent, QMetaObject, QMimeData
  from . import QModelIndex, QModelRoleDataSpan, QSize, QVariant
  from . import QRangeModelImplBase
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QCollator = WAIT['QCollator']
  QEvent = WAIT['QEvent']
  QMimeData = WAIT['QMimeData']
  QModelIndex = WAIT['QModelIndex']
  QModelRoleDataSpan = WAIT['QModelRoleDataSpan']
  QRangeModelImplBase = WAIT['QRangeModelImplBase']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRangeModel(QAbstractItemModel):
  """
  The cute side of Qt's QRangeModel: a plain Python object standing in front
  of one C++ QRangeModel.

  It is built on the cute 'QAbstractItemModel', as Qt's QRangeModel is built
  on Qt's QAbstractItemModel, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QRangeModel that has a ritual and that Python can
  call so far, 59 names in all: 'metaObject', 'tr', 'index', 'parent',
  'sibling', 'rowCount', 'columnCount', 'flags', 'headerData',
  'setHeaderData', 'data', 'setData', 'itemData', 'setItemData',
  'clearItemData', 'insertColumns', 'removeColumns', 'moveColumns',
  'insertRows', 'removeRows', 'moveRows', 'roleNames', 'setRoleNames',
  'resetRoleNames', 'canFetchMore', 'fetchMore', 'hasChildren', 'buddy',
  'canDropMimeData', 'dropMimeData', 'mimeData', 'mimeTypes', 'match',
  'multiData', 'sort', 'sortCollator', 'setSortCollator',
  'resetSortCollator', 'sortRole', 'setSortRole', 'resetSortRole', 'span',
  'supportedDragActions', 'setSupportedDragActions',
  'resetSupportedDragActions', 'supportedDropActions',
  'setSupportedDropActions', 'resetSupportedDropActions',
  'autoConnectPolicy', 'setAutoConnectPolicy', 'roleNamesChanged',
  'autoConnectPolicyChanged', 'sortRoleChanged', 'sortCollatorChanged',
  'supportedDragActionsChanged', 'supportedDropActionsChanged',
  'resetInternalData', 'event', 'eventFilter'. It can be made from Python,
  of a list of Qt or of a list of Python; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QRangeModel::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QRangeModel::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QRangeModel::~QRangeModel()': the destructor: Python never removes
    a C++ QRangeModel.

  What has no ritual
  ------------------

  9 of the 74 functions Qt declares: 4 forbidden; 3 a template; 2 not a gap.
  Of the 3 templates, Qt's constructors, the one for a list or a table is
  written by hand, on a ritual for each specialization of QList it takes;
  the two for a tree, which take a protocol of C++, are not.

  What to expect
  --------------

  - The C++ QRangeModel is created at the first use, not by
    'QRangeModel(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - Python never removes the C++ QRangeModel.
  - Qt tells when it has removed the C++ QRangeModel. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  - 'data', 'match', 'setSortRole' and 'sortRoleChanged' take a member of
    'Qt.ItemDataRole', as 'Qt.ToolTipRole', where Qt declares an 'int', as
    C++ does, and a plain number for a role of a program's own, as
    'Qt.UserRole + 1'. A function connected to 'sortRoleChanged' is given
    the number, as Qt hands it over. Written by hand.
  """

  #  The enums Qt writes inside QRangeModel, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class AutoConnectPolicy(CuteNum, scoped=True):
    """
    The enum 'QRangeModel::AutoConnectPolicy' of Qt, with the 3 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    NULL = Kee[int](0)
    Full = Kee[int](1)
    OnRead = Kee[int](2)

  class DropOperation(CuteNum, scoped=True):
    """
    The enum 'QRangeModel::DropOperation' of Qt, with the 6 names Qt gives in
    it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    DontDrop = Kee[int](0)
    Automatic = Kee[int](1)
    OverwriteAndIgnore = Kee[int](2)
    OverwriteAndExtend = Kee[int](3)
    InsertAsSiblings = Kee[int](4)
    InsertAsChildren = Kee[int](5)

  class RowCategory(CuteNum, scoped=True):
    """
    The enum 'QRangeModel::RowCategory' of Qt, with the 2 names Qt gives in
    it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    Default = Kee[int](0)
    MultiRoleItem = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QRangeModel::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QRangeModel::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN11QRangeModel2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRangeModel'
  #  The signals Qt declares in QRangeModel, by name; 'MetaCute' makes each a
  #  'Signal'.
  __qt_signals__ = (
      'roleNamesChanged', 'autoConnectPolicyChanged', 'sortRoleChanged',
      'sortCollatorChanged', 'supportedDragActionsChanged',
      'supportedDropActionsChanged',
  )

  #  A C++ QRangeModel Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QRangeModel'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QRangeModel::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QRangeModel::metaObject() const
    address = self.uglySide.call('ritual_ZNK11QRangeModel10metaObjectEv')
    from . import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload(int, int)
  @overload(int, int, QModelIndex)
  def index(
      self,
      row: int,
      column: int,
      parent: Optional[QModelIndex] = None,
  ) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex QRangeModel::index(int row, int column, const
    QModelIndex &parent) const'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#index

    Parameters
    ----------

    row : int
      Passed on as it is.

    column : int
      Passed on as it is.

    parent : Optional[QModelIndex]
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own. May be left out, as in Qt: a new 'QModelIndex()' is then
      passed on.

    Returns
    -------

    QModelIndex
      A new cute QModelIndex around the copy Qt gave back. Python owns it.
    """
    #  QModelIndex QRangeModel::index(int row, int column, const QModelIndex
    #      &parent) const
    if parent is None:
      from . import QModelIndex
      parent = QModelIndex()
    address = self.uglySide.call(
        'ritual_ZNK11QRangeModel5indexEiiRK11QModelIndex',
        row, column, self._valueOf(parent),
    )
    from . import QModelIndex
    return QModelIndex._cuteOwning(address)

  @overload(QModelIndex)
  def parent(self, child: QModelIndex) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex QRangeModel::parent(const QModelIndex &child)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#parent

    Parameters
    ----------

    child : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    QModelIndex
      A new cute QModelIndex around the copy Qt gave back. Python owns it.
    """
    #  QModelIndex QRangeModel::parent(const QModelIndex &child) const
    address = self.uglySide.call(
        'ritual_ZNK11QRangeModel6parentERK11QModelIndex',
        self._valueOf(child),
    )
    from . import QModelIndex
    return QModelIndex._cuteOwning(address)

  @overload(int, int, QModelIndex)
  def sibling(
      self,
      row: int,
      column: int,
      index: QModelIndex,
  ) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex QRangeModel::sibling(int row, int column, const
    QModelIndex &index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#sibling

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
    """
    #  QModelIndex QRangeModel::sibling(int row, int column, const
    #      QModelIndex &index) const
    address = self.uglySide.call(
        'ritual_ZNK11QRangeModel7siblingEiiRK11QModelIndex',
        row, column, self._valueOf(index),
    )
    from . import QModelIndex
    return QModelIndex._cuteOwning(address)

  @overload()
  @overload(QModelIndex)
  def rowCount(self, parent: Optional[QModelIndex] = None) -> int:
    """
    Calls Qt's 'int QRangeModel::rowCount(const QModelIndex &parent) const'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#rowCount

    Parameters
    ----------

    parent : Optional[QModelIndex]
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own. May be left out, as in Qt: a new 'QModelIndex()' is then
      passed on.
    """
    #  int QRangeModel::rowCount(const QModelIndex &parent) const
    if parent is None:
      from . import QModelIndex
      parent = QModelIndex()
    return self.uglySide.call(
        'ritual_ZNK11QRangeModel8rowCountERK11QModelIndex',
        self._valueOf(parent),
    )

  @overload()
  @overload(QModelIndex)
  def columnCount(self, parent: Optional[QModelIndex] = None) -> int:
    """
    Calls Qt's 'int QRangeModel::columnCount(const QModelIndex &parent)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#columnCount

    Parameters
    ----------

    parent : Optional[QModelIndex]
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own. May be left out, as in Qt: a new 'QModelIndex()' is then
      passed on.
    """
    #  int QRangeModel::columnCount(const QModelIndex &parent) const
    if parent is None:
      from . import QModelIndex
      parent = QModelIndex()
    return self.uglySide.call(
        'ritual_ZNK11QRangeModel11columnCountERK11QModelIndex',
        self._valueOf(parent),
    )

  @overload(QModelIndex)
  def flags(self, index: QModelIndex) -> Qt.ItemFlags:
    """
    Calls Qt's 'Qt::ItemFlags QRangeModel::flags(const QModelIndex &index)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#flags

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    Qt.ItemFlags
      The value standing for the combination Qt gave back.
    """
    #  Qt::ItemFlags QRangeModel::flags(const QModelIndex &index) const
    ritual = 'ritual_ZNK11QRangeModel5flagsERK11QModelIndex'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QRangeModel5flagsERK11QModelIndex'
    return Qt.ItemFlags(self.uglySide.call(ritual, self._ownIndex(index)))

  @overload(int, Qt.Orientation)
  @overload(int, Qt.Orientation, int)
  def headerData(
      self,
      section: int,
      orientation: Qt.Orientation,
      role: int = 0,
  ) -> QVariant:
    """
    Calls Qt's 'QVariant QRangeModel::headerData(int section, Qt::Orientation
    orientation, int role) const'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#headerData

    Parameters
    ----------

    section : int
      Passed on as it is.

    orientation : Qt.Orientation
      Passed on as its number.

    role : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QRangeModel::headerData(int section, Qt::Orientation
    #      orientation, int role) const
    ritual = 'ritual_ZNK11QRangeModel10headerDataEiN2Qt11OrientationEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QRangeModel10headerDataEiN2Qt11OrientationEi'
    address = self.uglySide.call(ritual, section, orientation.value, role)
    from . import QVariant
    return QVariant._cuteOwning(address)

  @overload(QModelIndex)
  @overload(QModelIndex, Qt.ItemDataRole)
  def data(
      self,
      index: QModelIndex,
      role: Qt.ItemDataRole = Qt.ItemDataRole.DisplayRole,
  ) -> QVariant:
    """
    Calls Qt's 'QVariant QRangeModel::data(const QModelIndex &index, int
    role) const' with a role Qt names, as 'model.data(index,
    Qt.ToolTipRole)'. Written by hand on 2026-12-07: Qt declares an 'int'
    where its callers pass a member of 'Qt::ItemDataRole', and C++ makes
    the number of the member unasked.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#data

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    role : Qt.ItemDataRole
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.DisplayRole.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QRangeModel::data(const QModelIndex &index, int role) const
    ritual = 'ritual_ZNK11QRangeModel4dataERK11QModelIndexi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QRangeModel4dataERK11QModelIndexi'
    address = self.uglySide.call(ritual, self._ownIndex(index), role.value)
    from . import QVariant
    return QVariant._cuteOwning(address)

  @overload(QModelIndex, int)
  def data(self, index: QModelIndex, role: int) -> QVariant:
    """
    Calls Qt's 'QVariant QRangeModel::data(const QModelIndex &index, int
    role) const' with a role given by its number, as a role of a
    program's own, 'Qt.UserRole + 1'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#data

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
    """
    #  QVariant QRangeModel::data(const QModelIndex &index, int role) const
    ritual = 'ritual_ZNK11QRangeModel4dataERK11QModelIndexi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QRangeModel4dataERK11QModelIndexi'
    address = self.uglySide.call(ritual, self._ownIndex(index), role)
    from . import QVariant
    return QVariant._cuteOwning(address)

  @overload(QModelIndex)
  def itemData(self, index: QModelIndex) -> QMap[int, QVariant]:
    """
    Calls Qt's 'QMap<int, QVariant> QRangeModel::itemData(const QModelIndex
    &index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#itemData

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    QMap[int, QVariant]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  QMap<int, QVariant> QRangeModel::itemData(const QModelIndex &index)
    #      const
    ritual = 'ritual_ZNK11QRangeModel8itemDataERK11QModelIndex'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QRangeModel8itemDataERK11QModelIndex'
    address = self.uglySide.call(ritual, self._ownIndex(index))
    from . import QVariant
    return QMap[int, QVariant]._cuteOwning(address)

  def roleNames(self) -> QHash[int, QByteArray]:
    """
    Calls Qt's 'QHash<int, QByteArray> QRangeModel::roleNames() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#roleNames

    Returns
    -------

    QHash[int, QByteArray]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  QHash<int, QByteArray> QRangeModel::roleNames() const
    ritual = 'ritual_ZNK11QRangeModel9roleNamesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QRangeModel9roleNamesEv'
    address = self.uglySide.call(ritual)
    from . import QByteArray
    return QHash[int, QByteArray]._cuteOwning(address)

  @overload(QModelIndex)
  def canFetchMore(self, parent: QModelIndex) -> bool:
    """
    Calls Qt's 'bool QRangeModel::canFetchMore(const QModelIndex &parent)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#canFetchMore

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool QRangeModel::canFetchMore(const QModelIndex &parent) const
    ritual = 'ritual_ZNK11QRangeModel12canFetchMoreERK11QModelIndex'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QRangeModel12canFetchMoreERK11QModelIndex'
    return self.uglySide.call(ritual, self._valueOf(parent))

  @overload()
  @overload(QModelIndex)
  def hasChildren(self, parent: Optional[QModelIndex] = None) -> bool:
    """
    Calls Qt's 'bool QRangeModel::hasChildren(const QModelIndex &parent)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#hasChildren

    Parameters
    ----------

    parent : Optional[QModelIndex]
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own. May be left out, as in Qt: a new 'QModelIndex()' is then
      passed on.
    """
    #  bool QRangeModel::hasChildren(const QModelIndex &parent) const
    if parent is None:
      from . import QModelIndex
      parent = QModelIndex()
    return self.uglySide.call(
        'ritual_ZNK11QRangeModel11hasChildrenERK11QModelIndex',
        self._valueOf(parent),
    )

  @overload(QModelIndex)
  def buddy(self, index: QModelIndex) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex QRangeModel::buddy(const QModelIndex &index)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#buddy

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    QModelIndex
      A new cute QModelIndex around the copy Qt gave back. Python owns it.
    """
    #  QModelIndex QRangeModel::buddy(const QModelIndex &index) const
    ritual = 'ritual_ZNK11QRangeModel5buddyERK11QModelIndex'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QRangeModel5buddyERK11QModelIndex'
    address = self.uglySide.call(ritual, self._valueOf(index))
    from . import QModelIndex
    return QModelIndex._cuteOwning(address)

  @overload(QMimeData, Qt.DropAction, int, int, QModelIndex)
  def canDropMimeData(
      self,
      data: QMimeData,
      action: Qt.DropAction,
      row: int,
      column: int,
      parent: QModelIndex,
  ) -> bool:
    """
    Calls Qt's 'bool QRangeModel::canDropMimeData(const QMimeData *data,
    Qt::DropAction action, int row, int column, const QModelIndex &parent)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#canDropMimeData

    Parameters
    ----------

    data : QMimeData
      Passed on as the address of its C++ object.

    action : Qt.DropAction
      Passed on as its number.

    row : int
      Passed on as it is.

    column : int
      Passed on as it is.

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool QRangeModel::canDropMimeData(const QMimeData *data,
    #      Qt::DropAction action, int row, int column, const QModelIndex
    #      &parent) const
    ritual = (
        'ritual_ZNK11QRangeModel15canDropMimeDataEPK9QMimeDataN2Qt10DropAct'
        'ionEiiRK11QModelIndex')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK11QRangeModel15canDropMimeDataEPK9QMimeDataN2Qt10D'
          'ropActionEiiRK11QModelIndex')
    return self.uglySide.call(
        ritual,
        self._addressOf(data), action.value, row, column,
        self._valueOf(parent),
    )

  @overload(QList[QModelIndex])
  def mimeData(self, indexes: QList[QModelIndex]) -> Optional[QMimeData]:
    """
    Calls Qt's 'QMimeData *QRangeModel::mimeData(const QModelIndexList
    &indexes) const'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#mimeData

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
      no object.
    """
    #  QMimeData *QRangeModel::mimeData(const QModelIndexList &indexes) const
    ritual = 'ritual_ZNK11QRangeModel8mimeDataERK5QListI11QModelIndexE'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QRangeModel8mimeDataERK5QListI11QModelIndexE'
    for index in indexes:
      self._ownIndex(index)
    address = self.uglySide.call(ritual, self._valueOf(indexes))
    from . import QMimeData
    return QMimeData._cuteAt(address)

  def mimeTypes(self) -> QStringList:
    """
    Calls Qt's 'QStringList QRangeModel::mimeTypes() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#mimeTypes

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QRangeModel::mimeTypes() const
    ritual = 'ritual_ZNK11QRangeModel9mimeTypesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QRangeModel9mimeTypesEv'
    address = self.uglySide.call(ritual)
    return QStringList._cuteOwning(address)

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
    Calls Qt's 'QModelIndexList QRangeModel::match(const QModelIndex &start,
    int role, const QVariant &value, int hits, Qt::MatchFlags flags) const'
    with a role Qt names, as 'Qt.DisplayRole'. Written by hand on
    2026-12-07: Qt declares an 'int' where its callers pass a member of
    'Qt::ItemDataRole', and C++ makes the number of the member unasked.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#match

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
    """
    #  QModelIndexList QRangeModel::match(const QModelIndex &start, int role,
    #      const QVariant &value, int hits, Qt::MatchFlags flags) const
    ritual = (
        'ritual_ZNK11QRangeModel5matchERK11QModelIndexiRK8QVarianti6QFlagsI'
        'N2Qt9MatchFlagEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK11QRangeModel5matchERK11QModelIndexiRK8QVarianti6Q'
          'FlagsIN2Qt9MatchFlagEE')
    address = self.uglySide.call(
        ritual,
        self._ownIndex(start), role.value, self._valueOf(value), hits,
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
    Calls Qt's 'QModelIndexList QRangeModel::match(const QModelIndex &start,
    int role, const QVariant &value, int hits, Qt::MatchFlags flags) const'
    with a role given by its number, as a role of a program's own,
    'Qt.UserRole + 1'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#match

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
    """
    #  QModelIndexList QRangeModel::match(const QModelIndex &start, int role,
    #      const QVariant &value, int hits, Qt::MatchFlags flags) const
    ritual = (
        'ritual_ZNK11QRangeModel5matchERK11QModelIndexiRK8QVarianti6QFlagsI'
        'N2Qt9MatchFlagEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK11QRangeModel5matchERK11QModelIndexiRK8QVarianti6Q'
          'FlagsIN2Qt9MatchFlagEE')
    address = self.uglySide.call(
        ritual,
        self._ownIndex(start), role, self._valueOf(value), hits, flags.value,
    )
    from . import QModelIndex
    return QList[QModelIndex]._cuteOwning(address)

  def sortCollator(self) -> QCollator:
    """
    Calls Qt's 'QCollator QRangeModel::sortCollator() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#sortCollator

    Returns
    -------

    QCollator
      A new cute QCollator around the copy Qt gave back. Python owns it.
    """
    #  QCollator QRangeModel::sortCollator() const
    address = self.uglySide.call('ritual_ZNK11QRangeModel12sortCollatorEv')
    from . import QCollator
    return QCollator._cuteOwning(address)

  def sortRole(self) -> int:
    """
    Calls Qt's 'int QRangeModel::sortRole() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#sortRole
    """
    #  int QRangeModel::sortRole() const
    return self.uglySide.call('ritual_ZNK11QRangeModel8sortRoleEv')

  @overload(QModelIndex)
  def span(self, index: QModelIndex) -> QSize:
    """
    Calls Qt's 'QSize QRangeModel::span(const QModelIndex &index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#span

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QRangeModel::span(const QModelIndex &index) const
    ritual = 'ritual_ZNK11QRangeModel4spanERK11QModelIndex'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QRangeModel4spanERK11QModelIndex'
    address = self.uglySide.call(ritual, self._valueOf(index))
    from . import QSize
    return QSize._cuteOwning(address)

  def supportedDragActions(self) -> Qt.DropActions:
    """
    Calls Qt's 'Qt::DropActions QRangeModel::supportedDragActions() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodel.html#supportedDragActions

    Returns
    -------

    Qt.DropActions
      The value standing for the combination Qt gave back.
    """
    #  Qt::DropActions QRangeModel::supportedDragActions() const
    ritual = 'ritual_ZNK11QRangeModel20supportedDragActionsEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QRangeModel20supportedDragActionsEv'
    return Qt.DropActions(self.uglySide.call(ritual))

  def supportedDropActions(self) -> Qt.DropActions:
    """
    Calls Qt's 'Qt::DropActions QRangeModel::supportedDropActions() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodel.html#supportedDropActions

    Returns
    -------

    Qt.DropActions
      The value standing for the combination Qt gave back.
    """
    #  Qt::DropActions QRangeModel::supportedDropActions() const
    ritual = 'ritual_ZNK11QRangeModel20supportedDropActionsEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QRangeModel20supportedDropActionsEv'
    return Qt.DropActions(self.uglySide.call(ritual))

  def autoConnectPolicy(self) -> AutoConnectPolicy:
    """
    Calls Qt's 'AutoConnectPolicy QRangeModel::autoConnectPolicy() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#autoConnectPolicy

    Returns
    -------

    AutoConnectPolicy
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'AutoConnectPolicy(number)' gives.
    """
    #  AutoConnectPolicy QRangeModel::autoConnectPolicy() const
    return QRangeModel.AutoConnectPolicy(self.uglySide.call(
        'ritual_ZNK11QRangeModel17autoConnectPolicyEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int, Qt.Orientation, QVariant)
  @overload(int, Qt.Orientation, QVariant, int)
  def setHeaderData(
      self,
      section: int,
      orientation: Qt.Orientation,
      data: QVariant,
      role: int = 2,
  ) -> bool:
    """
    Calls Qt's 'bool QRangeModel::setHeaderData(int section, Qt::Orientation
    orientation, const QVariant &data, int role)'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#setHeaderData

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
      Passed on as it is. May be left out, as in Qt: it is then 2.
    """
    #  bool QRangeModel::setHeaderData(int section, Qt::Orientation
    #      orientation, const QVariant &data, int role)
    ritual = (
        'ritual_ZN11QRangeModel13setHeaderDataEiN2Qt11OrientationERK8QVaria'
        'nti')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN11QRangeModel13setHeaderDataEiN2Qt11OrientationERK8'
          'QVarianti')
    return self.uglySide.call(
        ritual, section, orientation.value, self._valueOf(data), role,
    )

  @overload(QModelIndex, QVariant)
  @overload(QModelIndex, QVariant, int)
  def setData(
      self,
      index: QModelIndex,
      data: QVariant,
      role: int = 2,
  ) -> bool:
    """
    Calls Qt's 'bool QRangeModel::setData(const QModelIndex &index, const
    QVariant &data, int role)'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#setData

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    data : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    role : int
      Passed on as it is. May be left out, as in Qt: it is then 2.
    """
    #  bool QRangeModel::setData(const QModelIndex &index, const QVariant
    #      &data, int role)
    ritual = 'ritual_ZN11QRangeModel7setDataERK11QModelIndexRK8QVarianti'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN11QRangeModel7setDataERK11QModelIndexRK8QVarianti')
    return self.uglySide.call(
        ritual, self._ownIndex(index), self._valueOf(data), role,
    )

  @overload(QModelIndex, QMap[int, QVariant])
  def setItemData(
      self,
      index: QModelIndex,
      data: QMap[int, QVariant],
  ) -> bool:
    """
    Calls Qt's 'bool QRangeModel::setItemData(const QModelIndex &index, const
    QMap<int, QVariant> &data)'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#setItemData

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    data : QMap[int, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.
    """
    #  bool QRangeModel::setItemData(const QModelIndex &index, const
    #      QMap<int, QVariant> &data)
    ritual = (
        'ritual_ZN11QRangeModel11setItemDataERK11QModelIndexRK4QMapIi8QVari'
        'antE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN11QRangeModel11setItemDataERK11QModelIndexRK4QMapIi'
          '8QVariantE')
    return self.uglySide.call(
        ritual, self._ownIndex(index), self._valueOf(data),
    )

  @overload(QHash[int, QByteArray])
  def setRoleNames(self, names: QHash[int, QByteArray]) -> None:
    """
    Calls Qt's 'void QRangeModel::setRoleNames(const QHash<int, QByteArray>
    &names)'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#setRoleNames

    Parameters
    ----------

    names : QHash[int, QByteArray]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.
    """
    #  void QRangeModel::setRoleNames(const QHash<int, QByteArray> &names)
    self.uglySide.call(
        'ritual_ZN11QRangeModel12setRoleNamesERK5QHashIi10QByteArrayE',
        self._valueOf(names),
    )

  @overload(QCollator)
  def setSortCollator(self, collator: QCollator) -> None:
    """
    Calls Qt's 'void QRangeModel::setSortCollator(const QCollator
    &collator)'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#setSortCollator

    Parameters
    ----------

    collator : QCollator
      Passed on as a value: Qt reads the C++ QCollator, which stays Python's
      own.
    """
    #  void QRangeModel::setSortCollator(const QCollator &collator)
    self.uglySide.call(
        'ritual_ZN11QRangeModel15setSortCollatorERK9QCollator',
        self._valueOf(collator),
    )

  @overload(Qt.ItemDataRole)
  def setSortRole(self, role: Qt.ItemDataRole) -> None:
    """
    Calls Qt's 'void QRangeModel::setSortRole(int role)' with a role Qt
    names, as 'model.setSortRole(Qt.EditRole)'. Written by hand on
    2026-12-07: Qt declares an 'int' where its callers pass a member of
    'Qt::ItemDataRole', and C++ makes the number of the member unasked.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#setSortRole

    Parameters
    ----------

    role : Qt.ItemDataRole
      Passed on as its number.
    """
    #  void QRangeModel::setSortRole(int role)
    self.uglySide.call('ritual_ZN11QRangeModel11setSortRoleEi', role.value)

  @overload(int)
  def setSortRole(self, role: int) -> None:
    """
    Calls Qt's 'void QRangeModel::setSortRole(int role)' with a role given
    by its number, as a role of a program's own, 'Qt.UserRole + 1'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#setSortRole

    Parameters
    ----------

    role : int
      Passed on as it is.
    """
    #  void QRangeModel::setSortRole(int role)
    self.uglySide.call('ritual_ZN11QRangeModel11setSortRoleEi', role)

  @overload(Qt.DropActions)
  def setSupportedDragActions(self, actions: Qt.DropActions) -> None:
    """
    Calls Qt's 'void QRangeModel::setSupportedDragActions(Qt::DropActions
    actions)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodel.html#setSupportedDragActions

    Parameters
    ----------

    actions : Qt.DropActions
      Passed on as its number.
    """
    #  void QRangeModel::setSupportedDragActions(Qt::DropActions actions)
    self.uglySide.call(
        'ritual_ZN11QRangeModel23setSupportedDragActionsE6QFlagsIN2Qt10Drop'
        'ActionEE',
        actions.value,
    )

  @overload(Qt.DropActions)
  def setSupportedDropActions(self, actions: Qt.DropActions) -> None:
    """
    Calls Qt's 'void QRangeModel::setSupportedDropActions(Qt::DropActions
    actions)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodel.html#setSupportedDropActions

    Parameters
    ----------

    actions : Qt.DropActions
      Passed on as its number.
    """
    #  void QRangeModel::setSupportedDropActions(Qt::DropActions actions)
    self.uglySide.call(
        'ritual_ZN11QRangeModel23setSupportedDropActionsE6QFlagsIN2Qt10Drop'
        'ActionEE',
        actions.value,
    )

  @overload(AutoConnectPolicy)
  def setAutoConnectPolicy(self, policy: AutoConnectPolicy) -> None:
    """
    Calls Qt's 'void QRangeModel::setAutoConnectPolicy(AutoConnectPolicy
    policy)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodel.html#setAutoConnectPolicy

    Parameters
    ----------

    policy : AutoConnectPolicy
      Passed on as its number.
    """
    #  void QRangeModel::setAutoConnectPolicy(AutoConnectPolicy policy)
    self.uglySide.call(
        'ritual_ZN11QRangeModel20setAutoConnectPolicyENS_17AutoConnectPolic'
        'yE',
        policy.value,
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

  @classmethod
  def _getRangeRituals(cls) -> dict:
    """
    Gives the specializations of QList a QRangeModel is made of, each
    with its ritual. Written by hand on 2026-12-14: Qt's constructor is a
    function template over the type of the range, so each specialization
    has a ritual of its own, 'ritual_cute_range_model_of_<name>', named as
    the rituals of its list are.
    """
    from . import QVariant
    names = {
        QStringList: 'QString',
        QList[int]: 'int',
        QList[float]: 'qreal',
        QList[QVariant]: 'QVariant',
        QList[QStringList]: 'QList_QString',
        QList[QList[QVariant]]: 'QList_QVariant',
    }
    numbers = ('float', 'quint32', 'qint64', 'quint64', 'qsizetype',
               'qint16', 'quint16', 'quint8', 'qint8', 'bool')
    for number in numbers:
      names[QList[number]] = number
    return {specialization: 'ritual_cute_range_model_of_%s' % name
            for specialization, name in names.items()}

  @classmethod
  def _rangeRitual(cls, range: QList) -> str:
    """
    Gives the ritual that makes a QRangeModel of a list of Qt. Written by
    hand on 2026-12-14.

    Raises
    ------

    TypeException
      The list is of a specialization QRangeModel has no ritual for.
    """
    rituals = cls._getRangeRituals()
    for specialization, ritual in rituals.items():
      if isinstance(range, specialization):
        return ritual
    raise TypeException('range', range, *rituals)

  @staticmethod
  def _variantRange(range: Any) -> QList:
    """
    Gives the list of Qt a list or tuple of Python is made into for a
    QRangeModel: a list of QVariant, or, of rows, each a list or tuple, a
    table of QVariant. An element that is no QVariant is made into one,
    as 'QVariant(element)' makes it. Written by hand on 2026-12-14.

    Raises
    ------

    TypeError
      Rows and other elements are mixed, or the rows are not all as long
      as the first, which gives the table its columns.
    """
    from . import QVariant

    def variantOf(element: Any) -> QVariant:
      """Gives an element as a QVariant."""
      if isinstance(element, QVariant):
        return element
      return QVariant(element)

    elements = [*range]
    rows = [isinstance(element, (list, tuple)) for element in elements]
    if not any(rows):
      return QList[QVariant]([variantOf(element) for element in elements])
    if not all(rows):
      infoSpec = """A QRangeModel is made of a list of values or of a list
      of rows, each a list or tuple, and this list holds both."""
      raise TypeError(' '.join(infoSpec.split()))
    for row in elements:
      if len(row) != len(elements[0]):
        infoSpec = """The rows of a table are all as long as the first,
        which has %d elements, and one has %d."""
        info = infoSpec % (len(elements[0]), len(row))
        raise TypeError(' '.join(info.split()))
    return QList[QList[QVariant]](
        [[variantOf(cell) for cell in row] for row in elements])

  @overload(QList)
  @overload(QList, QObject)
  @overload(QList, NoneType)
  def __init__(
      self,
      range: QList,
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Calls Qt's 'template <typename Range> explicit
    QRangeModel::QRangeModel(Range &&range, QObject *parent)' at once: Qt
    watches the object from then on. Written by hand on 2026-12-14: Qt's
    constructor is a function template over the type of the range, and
    Python takes that type from the list it is handed, as
    'QRangeModel(QList[str]([...]))' is C++'s
    'QRangeModel(QList<QString>{...})'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#QRangeModel

    A list of values is a model of one column: 'QList[str]',
    'QList[int]', 'QList[float]', a list of any other number, as
    "QList['quint8']", and 'QList[QVariant]'. A list of lists is a table,
    each inner list a row: 'QList[QStringList]' and
    'QList[QList[QVariant]]'. The model can be changed through its own
    functions, as 'setData', 'insertRows' and 'removeRows'.

    Not taken, as no ritual is written for them: a list of any other
    class of Qt, for which a 'QList[QVariant]' holding the values stands
    in; and Qt's forms for a tree, which take a protocol of C++, functions
    on the rows.

    Parameters
    ----------

    range : QList
      Passed on as a list of Qt, of which Qt makes a copy of its own, as
      C++ handed a value does: the list stays Python's own, and changing
      it afterwards changes nothing in the model. What the model holds is
      read through the model, as 'model.data(model.index(row, column))'.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Raises
    ------

    TypeException
      The list is of a specialization QRangeModel has no ritual for.
    """
    #  QRangeModel::QRangeModel<QList<T>>(QList<T> &&range, QObject *parent)
    ritual = self._rangeRitual(range)
    self._noteCreation(QRangeModel, lambda: Rituals.callFrom(
        'QtCore', ritual, self._valueOf(range), self._addressOf(parent),
    ))

  @overload(list)
  @overload(list, QObject)
  @overload(list, NoneType)
  @overload(tuple)
  @overload(tuple, QObject)
  @overload(tuple, NoneType)
  def __init__(
      self,
      range: Any,
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Makes a QRangeModel of a list or tuple of Python, as
    'QRangeModel(['a', 'b'])' and 'QRangeModel([('Ada', 36), ('Bo',
    41)])'. Written by hand on 2026-12-14.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#QRangeModel

    The type C++ takes from the range is, for a list of Python, always a
    list of QVariant, as Python's lists hold anything: a list of values
    is made into a 'QList[QVariant]', a model of one column, and a list of
    rows, each a list or tuple, into a 'QList[QList[QVariant]]', a table.
    For a model of one type, hand the list of Qt:
    'QRangeModel(QList[int]([1, 2]))'.

    Parameters
    ----------

    range : Union[list, tuple]
      Made into a list of Qt first, each element as 'QVariant(element)'
      makes it, of which Qt makes a copy of its own.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Raises
    ------

    TypeError
      Rows and other elements are mixed, the rows are not all as long as
      the first, or an element is nothing a QVariant is made of.
    """
    #  QRangeModel::QRangeModel<QList<T>>(QList<T> &&range, QObject *parent)
    made = self._variantRange(range)
    ritual = self._rangeRitual(made)
    self._noteCreation(QRangeModel, lambda: Rituals.callFrom(
        'QtCore', ritual, self._valueOf(made), self._addressOf(parent),
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _ownIndex(self, index: QModelIndex) -> int:
    """
    Gives what a ritual takes in the place of an index Qt reads the range
    by. Written by hand on 2026-12-23 (the ledger's P247).

    Raises
    ------

    ValueError
      It is one of another model, whose rows say nothing of this range.
    """
    address = self._valueOf(index)
    if not self.uglySide.call('ritual_cute_range_has_index', address):
      info = """This index is one of another model: ask the QRangeModel for
      one, by 'index'."""
      raise ValueError(' '.join(info.split()))
    return address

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

  @overload(QModelIndex)
  def clearItemData(self, index: QModelIndex) -> bool:
    """
    Calls Qt's 'bool QRangeModel::clearItemData(const QModelIndex &index)'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#clearItemData

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool QRangeModel::clearItemData(const QModelIndex &index)
    ritual = 'ritual_ZN11QRangeModel13clearItemDataERK11QModelIndex'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QRangeModel13clearItemDataERK11QModelIndex'
    return self.uglySide.call(ritual, self._ownIndex(index))

  @overload(int, int)
  @overload(int, int, QModelIndex)
  def insertColumns(
      self,
      column: int,
      count: int,
      parent: Optional[QModelIndex] = None,
  ) -> bool:
    """
    Calls Qt's 'bool QRangeModel::insertColumns(int column, int count, const
    QModelIndex &parent)'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#insertColumns

    Parameters
    ----------

    column : int
      Passed on as it is.

    count : int
      Passed on as it is.

    parent : Optional[QModelIndex]
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own. May be left out, as in Qt: a new 'QModelIndex()' is then
      passed on.
    """
    #  bool QRangeModel::insertColumns(int column, int count, const
    #      QModelIndex &parent)
    if parent is None:
      from . import QModelIndex
      parent = QModelIndex()
    return self.uglySide.call(
        'ritual_ZN11QRangeModel13insertColumnsEiiRK11QModelIndex',
        column, count, self._valueOf(parent),
    )

  @overload(int, int)
  @overload(int, int, QModelIndex)
  def removeColumns(
      self,
      column: int,
      count: int,
      parent: Optional[QModelIndex] = None,
  ) -> bool:
    """
    Calls Qt's 'bool QRangeModel::removeColumns(int column, int count, const
    QModelIndex &parent)'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#removeColumns

    Parameters
    ----------

    column : int
      Passed on as it is.

    count : int
      Passed on as it is.

    parent : Optional[QModelIndex]
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own. May be left out, as in Qt: a new 'QModelIndex()' is then
      passed on.
    """
    #  bool QRangeModel::removeColumns(int column, int count, const
    #      QModelIndex &parent)
    if parent is None:
      from . import QModelIndex
      parent = QModelIndex()
    return self.uglySide.call(
        'ritual_ZN11QRangeModel13removeColumnsEiiRK11QModelIndex',
        column, count, self._valueOf(parent),
    )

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
    Calls Qt's 'bool QRangeModel::moveColumns(const QModelIndex
    &sourceParent, int sourceColumn, int count, const QModelIndex
    &destParent, int destColumn)'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#moveColumns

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
    """
    #  bool QRangeModel::moveColumns(const QModelIndex &sourceParent, int
    #      sourceColumn, int count, const QModelIndex &destParent, int
    #      destColumn)
    return self.uglySide.call(
        'ritual_ZN11QRangeModel11moveColumnsERK11QModelIndexiiS2_i',
        self._valueOf(sourceParent), sourceColumn, count,
        self._valueOf(destParent), destColumn,
    )

  @overload(int)
  @overload(int, QModelIndex)
  def insertRow(
      self,
      row: int,
      parent: Optional[QModelIndex] = None,
  ) -> bool:
    """
    As Qt's 'bool QAbstractItemModel::insertRow(int row, const QModelIndex
    &parent)', by 'insertRows', which looks at the place first. Written by
    hand on 2026-12-23 (the ledger's P247).

    Qt's own words: https://doc.qt.io/qt-6/qabstractitemmodel.html#insertRow

    Parameters
    ----------

    row : int
      Where the new one is put.

    parent : Optional[QModelIndex]
      Where it is put in. May be left out, as in Qt: it is then the top.
    """
    if parent is None:
      return self.insertRows(row, 1)
    return self.insertRows(row, 1, parent)

  @overload(int)
  @overload(int, QModelIndex)
  def insertColumn(
      self,
      column: int,
      parent: Optional[QModelIndex] = None,
  ) -> bool:
    """
    As Qt's 'bool QAbstractItemModel::insertColumn(int column, const
    QModelIndex &parent)', by 'insertColumns', which looks at the place
    first. Written by hand on 2026-12-23 (the ledger's P247).

    Qt's own words: https://doc.qt.io/qt-6/qabstractitemmodel.html#insertColumn

    Parameters
    ----------

    column : int
      Where the new one is put.

    parent : Optional[QModelIndex]
      Where it is put in. May be left out, as in Qt: it is then the top.
    """
    if parent is None:
      return self.insertColumns(column, 1)
    return self.insertColumns(column, 1, parent)

  @overload(int, int)
  @overload(int, int, QModelIndex)
  def insertRows(
      self,
      row: int,
      count: int,
      parent: Optional[QModelIndex] = None,
  ) -> bool:
    """
    Calls Qt's 'bool QRangeModel::insertRows(int row, int count, const
    QModelIndex &parent)'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#insertRows

    Parameters
    ----------

    row : int
      Passed on as it is.

    count : int
      Passed on as it is.

    parent : Optional[QModelIndex]
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own. May be left out, as in Qt: a new 'QModelIndex()' is then
      passed on.
    """
    #  bool QRangeModel::insertRows(int row, int count, const QModelIndex
    #      &parent)
    if parent is None:
      from . import QModelIndex
      parent = QModelIndex()
    return self.uglySide.call(
        'ritual_ZN11QRangeModel10insertRowsEiiRK11QModelIndex',
        row, count, self._valueOf(parent),
    )

  @overload(int, int)
  @overload(int, int, QModelIndex)
  def removeRows(
      self,
      row: int,
      count: int,
      parent: Optional[QModelIndex] = None,
  ) -> bool:
    """
    Calls Qt's 'bool QRangeModel::removeRows(int row, int count, const
    QModelIndex &parent)'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#removeRows

    Parameters
    ----------

    row : int
      Passed on as it is.

    count : int
      Passed on as it is.

    parent : Optional[QModelIndex]
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own. May be left out, as in Qt: a new 'QModelIndex()' is then
      passed on.
    """
    #  bool QRangeModel::removeRows(int row, int count, const QModelIndex
    #      &parent)
    if parent is None:
      from . import QModelIndex
      parent = QModelIndex()
    return self.uglySide.call(
        'ritual_ZN11QRangeModel10removeRowsEiiRK11QModelIndex',
        row, count, self._valueOf(parent),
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
    Calls Qt's 'bool QRangeModel::moveRows(const QModelIndex &sourceParent,
    int sourceRow, int count, const QModelIndex &destParent, int destRow)'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#moveRows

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
    """
    #  bool QRangeModel::moveRows(const QModelIndex &sourceParent, int
    #      sourceRow, int count, const QModelIndex &destParent, int destRow)
    return self.uglySide.call(
        'ritual_ZN11QRangeModel8moveRowsERK11QModelIndexiiS2_i',
        self._valueOf(sourceParent), sourceRow, count,
        self._valueOf(destParent), destRow,
    )

  def resetRoleNames(self) -> None:
    """
    Calls Qt's 'void QRangeModel::resetRoleNames()'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#resetRoleNames
    """
    #  void QRangeModel::resetRoleNames()
    self.uglySide.call('ritual_ZN11QRangeModel14resetRoleNamesEv')

  @overload(QModelIndex)
  def fetchMore(self, parent: QModelIndex) -> None:
    """
    Calls Qt's 'void QRangeModel::fetchMore(const QModelIndex &parent)'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#fetchMore

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  void QRangeModel::fetchMore(const QModelIndex &parent)
    ritual = 'ritual_ZN11QRangeModel9fetchMoreERK11QModelIndex'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QRangeModel9fetchMoreERK11QModelIndex'
    self.uglySide.call(ritual, self._valueOf(parent))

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
    Calls Qt's 'bool QRangeModel::dropMimeData(const QMimeData *data,
    Qt::DropAction action, int row, int column, const QModelIndex &parent)'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#dropMimeData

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
    """
    #  bool QRangeModel::dropMimeData(const QMimeData *data, Qt::DropAction
    #      action, int row, int column, const QModelIndex &parent)
    ritual = (
        'ritual_ZN11QRangeModel12dropMimeDataEPK9QMimeDataN2Qt10DropActionE'
        'iiRK11QModelIndex')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN11QRangeModel12dropMimeDataEPK9QMimeDataN2Qt10DropA'
          'ctionEiiRK11QModelIndex')
    return self.uglySide.call(
        ritual,
        self._addressOf(data), action.value, row, column,
        self._valueOf(parent),
    )

  @overload(QModelIndex, QModelRoleDataSpan)
  def multiData(
      self,
      index: QModelIndex,
      roleDataSpan: QModelRoleDataSpan,
  ) -> None:
    """
    Calls Qt's 'void QRangeModel::multiData(const QModelIndex &index,
    QModelRoleDataSpan roleDataSpan) const'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#multiData

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    roleDataSpan : QModelRoleDataSpan
      Passed on as a value: Qt reads the C++ QModelRoleDataSpan, which stays
      Python's own.
    """
    #  void QRangeModel::multiData(const QModelIndex &index,
    #      QModelRoleDataSpan roleDataSpan) const
    ritual = (
        'ritual_ZNK11QRangeModel9multiDataERK11QModelIndex18QModelRoleDataS'
        'pan')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK11QRangeModel9multiDataERK11QModelIndex18QModelRol'
          'eDataSpan')
    self.uglySide.call(
        ritual, self._ownIndex(index), self._valueOf(roleDataSpan),
    )

  @overload(int)
  @overload(int, Qt.SortOrder)
  def sort(
      self,
      column: int,
      order: Qt.SortOrder = Qt.SortOrder.AscendingOrder,
  ) -> None:
    """
    Calls Qt's 'void QRangeModel::sort(int column, Qt::SortOrder order)'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#sort

    Parameters
    ----------

    column : int
      Passed on as it is.

    order : Qt.SortOrder
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.SortOrder.AscendingOrder.
    """
    #  void QRangeModel::sort(int column, Qt::SortOrder order)
    ritual = 'ritual_ZN11QRangeModel4sortEiN2Qt9SortOrderE'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QRangeModel4sortEiN2Qt9SortOrderE'
    self.uglySide.call(ritual, column, order.value)

  def resetSortCollator(self) -> None:
    """
    Calls Qt's 'void QRangeModel::resetSortCollator()'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#resetSortCollator
    """
    #  void QRangeModel::resetSortCollator()
    self.uglySide.call('ritual_ZN11QRangeModel17resetSortCollatorEv')

  def resetSortRole(self) -> None:
    """
    Calls Qt's 'void QRangeModel::resetSortRole()'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#resetSortRole
    """
    #  void QRangeModel::resetSortRole()
    self.uglySide.call('ritual_ZN11QRangeModel13resetSortRoleEv')

  def resetSupportedDragActions(self) -> None:
    """
    Calls Qt's 'void QRangeModel::resetSupportedDragActions()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodel.html#resetSupportedDragActions
    """
    #  void QRangeModel::resetSupportedDragActions()
    self.uglySide.call('ritual_ZN11QRangeModel25resetSupportedDragActionsEv')

  def resetSupportedDropActions(self) -> None:
    """
    Calls Qt's 'void QRangeModel::resetSupportedDropActions()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodel.html#resetSupportedDropActions
    """
    #  void QRangeModel::resetSupportedDropActions()
    self.uglySide.call('ritual_ZN11QRangeModel25resetSupportedDropActionsEv')

  def roleNamesChanged(self) -> None:
    """
    Calls Qt's 'void QRangeModel::roleNamesChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#roleNamesChanged
    """
    #  void QRangeModel::roleNamesChanged()
    self.uglySide.call('ritual_ZN11QRangeModel16roleNamesChangedEv')

  @overload(AutoConnectPolicy)
  def autoConnectPolicyChanged(self, policy: AutoConnectPolicy) -> None:
    """
    Calls Qt's 'void QRangeModel::autoConnectPolicyChanged(AutoConnectPolicy
    policy)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodel.html#autoConnectPolicyChanged

    Parameters
    ----------

    policy : AutoConnectPolicy
      Passed on as its number.
    """
    #  void QRangeModel::autoConnectPolicyChanged(AutoConnectPolicy policy)
    self.uglySide.call(
        'ritual_ZN11QRangeModel24autoConnectPolicyChangedENS_17AutoConnectP'
        'olicyE',
        policy.value,
    )

  @overload(int)
  def sortRoleChanged(self, role: int) -> None:
    """
    Calls Qt's 'void QRangeModel::sortRoleChanged(int role)' with a role
    given by its number, as a role of a program's own, 'Qt.UserRole + 1'.
    This form stands first: a function connected to the signal is given
    the role as the number Qt hands over, as a role of a program's own
    has no member of 'Qt.ItemDataRole'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#sortRoleChanged

    Parameters
    ----------

    role : int
      Passed on as it is.
    """
    #  void QRangeModel::sortRoleChanged(int role)
    self.uglySide.call('ritual_ZN11QRangeModel15sortRoleChangedEi', role)

  @overload(Qt.ItemDataRole)
  def sortRoleChanged(self, role: Qt.ItemDataRole) -> None:
    """
    Calls Qt's 'void QRangeModel::sortRoleChanged(int role)' with a role Qt
    names, as 'model.sortRoleChanged.emit(Qt.EditRole)'. Written by hand
    on 2026-12-07: Qt declares an 'int' where its callers pass a member
    of 'Qt::ItemDataRole', and C++ makes the number of the member unasked.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#sortRoleChanged

    Parameters
    ----------

    role : Qt.ItemDataRole
      Passed on as its number.
    """
    #  void QRangeModel::sortRoleChanged(int role)
    self.uglySide.call(
        'ritual_ZN11QRangeModel15sortRoleChangedEi', role.value,
    )

  @overload(QCollator)
  def sortCollatorChanged(self, collator: QCollator) -> None:
    """
    Calls Qt's 'void QRangeModel::sortCollatorChanged(const QCollator
    &collator)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodel.html#sortCollatorChanged

    Parameters
    ----------

    collator : QCollator
      Passed on as a value: Qt reads the C++ QCollator, which stays Python's
      own.
    """
    #  void QRangeModel::sortCollatorChanged(const QCollator &collator)
    self.uglySide.call(
        'ritual_ZN11QRangeModel19sortCollatorChangedERK9QCollator',
        self._valueOf(collator),
    )

  @overload(Qt.DropActions)
  def supportedDragActionsChanged(self, actions: Qt.DropActions) -> None:
    """
    Calls Qt's 'void QRangeModel::supportedDragActionsChanged(Qt::DropActions
    actions)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodel.html#supportedDragActionsChanged

    Parameters
    ----------

    actions : Qt.DropActions
      Passed on as its number.
    """
    #  void QRangeModel::supportedDragActionsChanged(Qt::DropActions actions)
    self.uglySide.call(
        'ritual_ZN11QRangeModel27supportedDragActionsChangedE6QFlagsIN2Qt10'
        'DropActionEE',
        actions.value,
    )

  @overload(Qt.DropActions)
  def supportedDropActionsChanged(self, actions: Qt.DropActions) -> None:
    """
    Calls Qt's 'void QRangeModel::supportedDropActionsChanged(Qt::DropActions
    actions)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodel.html#supportedDropActionsChanged

    Parameters
    ----------

    actions : Qt.DropActions
      Passed on as its number.
    """
    #  void QRangeModel::supportedDropActionsChanged(Qt::DropActions actions)
    self.uglySide.call(
        'ritual_ZN11QRangeModel27supportedDropActionsChangedE6QFlagsIN2Qt10'
        'DropActionEE',
        actions.value,
    )

  def resetInternalData(self) -> None:
    """
    Calls Qt's 'void QRangeModel::resetInternalData()'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#resetInternalData
    """
    #  void QRangeModel::resetInternalData()
    ritual = 'ritual_ZN11QRangeModel17resetInternalDataEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QRangeModel17resetInternalDataEv'
    self.uglySide.call(ritual)

  @overload(QEvent)
  def event(self, event: QEvent) -> bool:
    """
    Calls Qt's 'bool QRangeModel::event(QEvent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#event

    Parameters
    ----------

    event : QEvent
      Passed on as the address of its C++ object.
    """
    #  bool QRangeModel::event(QEvent *a0)
    ritual = 'ritual_ZN11QRangeModel5eventEP6QEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QRangeModel5eventEP6QEvent'
    return self.uglySide.call(ritual, self._addressOf(event))

  @overload(QObject, QEvent)
  @overload(NoneType, QEvent)
  def eventFilter(
      self,
      object: Optional[QObject],
      event: QEvent,
  ) -> bool:
    """
    Calls Qt's 'bool QRangeModel::eventFilter(QObject *a0, QEvent *a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qrangemodel.html#eventFilter

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    event : QEvent
      Passed on as the address of its C++ object.
    """
    #  bool QRangeModel::eventFilter(QObject *a0, QEvent *a1)
    ritual = 'ritual_ZN11QRangeModel11eventFilterEP7QObjectP6QEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QRangeModel11eventFilterEP7QObjectP6QEvent'
    return self.uglySide.call(
        ritual, self._addressOf(object), self._addressOf(event),
    )
