"""
QModelIndex binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qabstractitemmodel.h, Qt 6.12.0. Changes made here are lost, save
#  '__init__', 'data', written by hand on 2026-12-07, and 'internalPointer',
#  'constInternalPointer', written by hand on 2026-12-22, and
#  '__ugly_class__', '__repr__', written by hand on 2026-12-23, and
#  '_lookBeforeHanding', '__looks_at_value__', written by hand on 2026-12-23,
#  and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, IndexObjects, MetaCute, WAIT
from ..occult import IndexUgly, Rituals
from . import Qt, QList
#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional

  from . import QAbstractItemModel, QModelRoleDataSpan, QVariant
else:
  QAbstractItemModel = WAIT['QAbstractItemModel']
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QModelRoleDataSpan = WAIT['QModelRoleDataSpan']


class QModelIndex(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QModelIndex: a plain Python object standing in front
  of one C++ QModelIndex.

  C++ hands a QModelIndex around as a copy, so every C++ QModelIndex behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QModelIndex that has a ritual and that Python can
  call so far, 20 names in all: 'row', 'column', 'internalId',
  'internalPointer', 'constInternalPointer', 'parent', 'sibling',
  'siblingAtColumn', 'siblingAtRow', 'data', 'multiData', 'flags', 'model',
  'isValid', '__eq__', '__ne__', '__lt__', '__gt__', '__le__', '__ge__'. It
  can be made from Python, in 3 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QModelIndex::~QModelIndex()': the destructor: Python removes its
    C++ QModelIndex by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QModelIndex is created at the first use, not by
    'QModelIndex(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QModelIndex back gives a copy the ritual made for
    Python, in a new cute QModelIndex.
  - A QPersistentModelIndex makes a QModelIndex, as its 'operator
    QModelIndex()' does in C++: 'QModelIndex(persistent)' gives the index
    it stands for, made at once, and every function taking a QModelIndex
    takes a QPersistentModelIndex as well. Written by hand.
  - 'data' takes a member of 'Qt.ItemDataRole', as 'Qt.ToolTipRole', where
    Qt declares an 'int', as C++ does, and a plain number for a role of a
    program's own, as 'Qt.UserRole + 1'. Written by hand.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QModelIndex'

  #  What C++ makes a QModelIndex of, unasked, where a QModelIndex is
  #  taken: written by hand on 2026-12-07, a QPersistentModelIndex, whose
  #  'operator QModelIndex()' C++ calls unasked. A call given one where a
  #  QModelIndex is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QPersistentModelIndex',)

  #  Qt's '~QModelIndex()'. Naming it makes this a value class: Python owns
  #  every C++ QModelIndex behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QModelIndexD1Ev'

  #  What stands for its C++ object knows when its model is gone, or its
  #  row. By hand on 2026-12-23 (the ledger's P223 and P237).
  __ugly_class__ = IndexUgly
  #  And is asked before Qt is handed the index; see '_lookBeforeHanding'.
  __looks_at_value__ = True

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def row(self) -> int:
    """
    Calls Qt's 'int QModelIndex::row() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmodelindex.html#row
    """
    #  int QModelIndex::row() const
    return self.uglySide.call('ritual_ZNK11QModelIndex3rowEv')

  def column(self) -> int:
    """
    Calls Qt's 'int QModelIndex::column() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmodelindex.html#column
    """
    #  int QModelIndex::column() const
    return self.uglySide.call('ritual_ZNK11QModelIndex6columnEv')

  def internalId(self) -> int:
    """
    Calls Qt's 'quintptr QModelIndex::internalId() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmodelindex.html#internalId
    """
    #  quintptr QModelIndex::internalId() const
    return self.uglySide.call('ritual_ZNK11QModelIndex10internalIdEv')

  def internalPointer(self) -> Any:
    """
    Calls Qt's 'void *QModelIndex::internalPointer() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmodelindex.html#internalPointer

    Returns
    -------

    Any
      The object the model made the index with; see 'createIndex' of
      QAbstractItemModel. The address, a number, for what is no object of
      Python, or is gone; None where there is none.
    """
    #  void *QModelIndex::internalPointer() const
    return IndexObjects.find(
        self.uglySide.call('ritual_ZNK11QModelIndex15internalPointerEv'))

  def constInternalPointer(self) -> Any:
    """
    Calls Qt's 'const void *QModelIndex::constInternalPointer() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodelindex.html#constInternalPointer

    Returns
    -------

    Any
      The object the model made the index with; see 'createIndex' of
      QAbstractItemModel. The address, a number, for what is no object of
      Python, or is gone; None where there is none.
    """
    #  const void *QModelIndex::constInternalPointer() const
    return IndexObjects.find(self.uglySide.call(
        'ritual_ZNK11QModelIndex20constInternalPointerEv',
    ))

  def parent(self) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex QModelIndex::parent() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmodelindex.html#parent

    Returns
    -------

    QModelIndex
      A new cute QModelIndex around the copy Qt gave back. Python owns it.
    """
    #  QModelIndex QModelIndex::parent() const
    address = self.uglySide.call('ritual_ZNK11QModelIndex6parentEv')
    return QModelIndex._cuteOwning(address)

  @overload(int, int)
  def sibling(self, row: int, column: int) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex QModelIndex::sibling(int row, int column) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmodelindex.html#sibling

    Parameters
    ----------

    row : int
      Passed on as it is.

    column : int
      Passed on as it is.

    Returns
    -------

    QModelIndex
      A new cute QModelIndex around the copy Qt gave back. Python owns it.
    """
    #  QModelIndex QModelIndex::sibling(int row, int column) const
    address = self.uglySide.call(
        'ritual_ZNK11QModelIndex7siblingEii', row, column,
    )
    return QModelIndex._cuteOwning(address)

  @overload(int)
  def siblingAtColumn(self, column: int) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex QModelIndex::siblingAtColumn(int column) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmodelindex.html#siblingAtColumn

    Parameters
    ----------

    column : int
      Passed on as it is.

    Returns
    -------

    QModelIndex
      A new cute QModelIndex around the copy Qt gave back. Python owns it.
    """
    #  QModelIndex QModelIndex::siblingAtColumn(int column) const
    address = self.uglySide.call(
        'ritual_ZNK11QModelIndex15siblingAtColumnEi', column,
    )
    return QModelIndex._cuteOwning(address)

  @overload(int)
  def siblingAtRow(self, row: int) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex QModelIndex::siblingAtRow(int row) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmodelindex.html#siblingAtRow

    Parameters
    ----------

    row : int
      Passed on as it is.

    Returns
    -------

    QModelIndex
      A new cute QModelIndex around the copy Qt gave back. Python owns it.
    """
    #  QModelIndex QModelIndex::siblingAtRow(int row) const
    address = self.uglySide.call(
        'ritual_ZNK11QModelIndex12siblingAtRowEi', row,
    )
    return QModelIndex._cuteOwning(address)

  @overload()
  @overload(Qt.ItemDataRole)
  def data(
      self,
      role: Qt.ItemDataRole = Qt.ItemDataRole.DisplayRole,
  ) -> QVariant:
    """
    Calls Qt's 'QVariant QModelIndex::data(int role) const' with a role
    Qt names, as 'index.data(Qt.ToolTipRole)'. Written by hand on
    2026-12-07: Qt declares an 'int' where its callers pass a member of
    'Qt::ItemDataRole', and C++ makes the number of the member unasked.

    Qt's own words: https://doc.qt.io/qt-6/qmodelindex.html#data

    Parameters
    ----------

    role : Qt.ItemDataRole
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.DisplayRole.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QModelIndex::data(int role) const
    address = self.uglySide.call(
        'ritual_ZNK11QModelIndex4dataEi', role.value,
    )
    from . import QVariant
    return QVariant._cuteOwning(address)

  @overload(int)
  def data(self, role: int) -> QVariant:
    """
    Calls Qt's 'QVariant QModelIndex::data(int role) const' with a role
    given by its number, as a role of a program's own,
    'Qt.UserRole + 1'.

    Qt's own words: https://doc.qt.io/qt-6/qmodelindex.html#data

    Parameters
    ----------

    role : int
      Passed on as it is, a number of 32 bits with a sign.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.

    Raises
    ------

    OverflowError
      'role' is out of the range of Qt's 'int', -2 ** 31 to 2 ** 31 - 1:
      it is refused, not cut to another role.
    """
    if not -2 ** 31 <= role < 2 ** 31:
      infoSpec = """Qt's 'QModelIndex::data' takes a role in an 'int',
      from %d to %d, not %d."""
      info = infoSpec % (-2 ** 31, 2 ** 31 - 1, role)
      raise OverflowError(' '.join(info.split()))
    #  QVariant QModelIndex::data(int role) const
    address = self.uglySide.call('ritual_ZNK11QModelIndex4dataEi', role)
    from . import QVariant
    return QVariant._cuteOwning(address)

  def flags(self) -> Qt.ItemFlags:
    """
    Calls Qt's 'Qt::ItemFlags QModelIndex::flags() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmodelindex.html#flags

    Returns
    -------

    Qt.ItemFlags
      The value standing for the combination Qt gave back.
    """
    #  Qt::ItemFlags QModelIndex::flags() const
    return Qt.ItemFlags(self.uglySide.call(
        'ritual_ZNK11QModelIndex5flagsEv',
    ))

  def model(self) -> Optional[QAbstractItemModel]:
    """
    Calls Qt's 'const QAbstractItemModel *QModelIndex::model() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmodelindex.html#model

    Returns
    -------

    Optional[QAbstractItemModel]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QAbstractItemModel *QModelIndex::model() const
    address = self.uglySide.call('ritual_ZNK11QModelIndex5modelEv')
    from . import QAbstractItemModel
    return QAbstractItemModel._cuteAt(address)

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QModelIndex::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmodelindex.html#isValid
    """
    #  bool QModelIndex::isValid() const
    return self.uglySide.call('ritual_ZNK11QModelIndex7isValidEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __repr__(self) -> str:
    """Shows the index as Qt's debug output writes it, which reads its model;
    one whose model is gone by its row and column alone. Written by hand on
    2026-12-23 (the ledger's P225)."""
    if self._halfOn(QModelIndex).uglySide.isModelGone():
      infoSpec = '<%s(%d,%d) whose model is gone>'
      return infoSpec % (type(self).__name__, self.row(), self.column())
    return CuteMixin.__repr__(self)

  def _lookBeforeHanding(self) -> None:
    """
    Looks at what the index stands for, as Qt is handed it and may read
    through it. What reads the index alone, as '==' and a copy, does not ask
    this. Written by hand on 2026-12-23 (the ledger's P227 and P237).

    Raises
    ------

    RuntimeError
      The model is gone, or the row.
    """
    self._halfOn(QModelIndex).uglySide.needRow()

  def __copy__(self) -> QModelIndex:
    """
    Gives a new QModelIndex made by Qt's copy constructor: a C++ QModelIndex
    of its own, which Python owns, holding what this one holds.
    """
    return QModelIndex(self)

  def __deepcopy__(self, memo: dict) -> QModelIndex:
    """As '__copy__': C++ copies a QModelIndex whole."""
    return QModelIndex(self)

  @overload(THIS)
  def __eq__(self, rhs: QModelIndex) -> bool:
    """
    Calls Qt's 'bool operator==(const QModelIndex &lhs, const QModelIndex
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qmodelindex.html#operator==

    Parameters
    ----------

    rhs : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool operator==(const QModelIndex &lhs, const QModelIndex &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK11QModelIndexS1_',
        self._bareValueOf(self), self._bareValueOf(rhs),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, rhs: QModelIndex) -> bool:
    """
    Calls Qt's 'bool operator!=(const QModelIndex &lhs, const QModelIndex
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qmodelindex.html#operator!=

    Parameters
    ----------

    rhs : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool operator!=(const QModelIndex &lhs, const QModelIndex &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK11QModelIndexS1_',
        self._bareValueOf(self), self._bareValueOf(rhs),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __lt__(self, rhs: QModelIndex) -> bool:
    """
    Calls Qt's 'bool operator<(const QModelIndex &lhs, const QModelIndex
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qmodelindex.html#operator<

    Parameters
    ----------

    rhs : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool operator<(const QModelIndex &lhs, const QModelIndex &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZltRK11QModelIndexS1_',
        self._bareValueOf(self), self._bareValueOf(rhs),
    )

  @overload.fallback
  def __lt__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __gt__(self, rhs: QModelIndex) -> bool:
    """
    Calls Qt's 'bool operator>(const QModelIndex &lhs, const QModelIndex
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qmodelindex.html#operator>

    Parameters
    ----------

    rhs : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool operator>(const QModelIndex &lhs, const QModelIndex &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgtRK11QModelIndexS1_',
        self._bareValueOf(self), self._bareValueOf(rhs),
    )

  @overload.fallback
  def __gt__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __le__(self, rhs: QModelIndex) -> bool:
    """
    Calls Qt's 'bool operator<=(const QModelIndex &lhs, const QModelIndex
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qmodelindex.html#operator<=

    Parameters
    ----------

    rhs : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool operator<=(const QModelIndex &lhs, const QModelIndex &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZleRK11QModelIndexS1_',
        self._bareValueOf(self), self._bareValueOf(rhs),
    )

  @overload.fallback
  def __le__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ge__(self, rhs: QModelIndex) -> bool:
    """
    Calls Qt's 'bool operator>=(const QModelIndex &lhs, const QModelIndex
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qmodelindex.html#operator>=

    Parameters
    ----------

    rhs : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool operator>=(const QModelIndex &lhs, const QModelIndex &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgeRK11QModelIndexS1_',
        self._bareValueOf(self), self._bareValueOf(rhs),
    )

  @overload.fallback
  def __ge__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QModelIndex::QModelIndex()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmodelindex.html#QModelIndex
    """
    #  QModelIndex::QModelIndex()
    self._noteCreation(QModelIndex, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN11QModelIndexC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QModelIndex) -> None:
    """
    Notes what was given, for Qt's 'QModelIndex::QModelIndex(const
    QModelIndex &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmodelindex.html#QModelIndex

    Parameters
    ----------

    other : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  QModelIndex::QModelIndex(const QModelIndex &other)
    self._noteCreation(QModelIndex, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN11QModelIndexC1ERKS_', self._bareValueOf(other),
    ))

  @overload(WAIT['QPersistentModelIndex'])
  def __init__(self, index: QPersistentModelIndex) -> None:
    """
    Makes the index a persistent index stands for now, as C++ makes it
    with Qt's 'QPersistentModelIndex::operator QModelIndex() const':
    'QModelIndex(index)'. Written by hand on 2026-12-07, on the ritual of
    the operator in the ritual file of QPersistentModelIndex.

    The index is made at once, not at the first use, as in C++: a
    persistent index follows its model, which may change before then.

    Qt's own words:
    https://doc.qt.io/qt-6/qpersistentmodelindex.html#operator-QModelIndex

    Parameters
    ----------

    index : QPersistentModelIndex
      Qt reads the C++ QPersistentModelIndex, which stays Python's own.
    """
    #  QModelIndex QPersistentModelIndex::operator QModelIndex() const
    self._noteCreation(QModelIndex, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZNK21QPersistentModelIndexcv11QModelIndexEv',
        self._valueOf(index),
    ))
    self._getUglySide()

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

  @overload(QModelRoleDataSpan)
  def multiData(self, roleDataSpan: QModelRoleDataSpan) -> None:
    """
    Calls Qt's 'void QModelIndex::multiData(QModelRoleDataSpan roleDataSpan)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qmodelindex.html#multiData

    Parameters
    ----------

    roleDataSpan : QModelRoleDataSpan
      Passed on as a value: Qt reads the C++ QModelRoleDataSpan, which stays
      Python's own.
    """
    #  void QModelIndex::multiData(QModelRoleDataSpan roleDataSpan) const
    self.uglySide.call(
        'ritual_ZNK11QModelIndex9multiDataE18QModelRoleDataSpan',
        self._valueOf(roleDataSpan),
    )


#  Qt's 'QList<QModelIndex>': the list of QModelIndex, which
#  'QList[QModelIndex]' gives. It is made here, so that there is one as soon
#  as there can be a QModelIndex. Qt has a name of its own for it.
QModelIndexList = QList.createSpecialization(
    QModelIndex, 'value',
    name='QModelIndexList',
    make='ritual_list_make_QModelIndex',
    add='ritual_list_add_QModelIndex',
    size='ritual_list_size_QModelIndex',
    at='ritual_list_at_QModelIndex',
    drop='ritual_list_drop_QModelIndex',
)
