"""
QPersistentModelIndex binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qabstractitemmodel.h, Qt 6.12.0. Changes made here are lost, save
#  'data', written by hand on 2026-12-07 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import Qt, QList, QSet

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QAbstractItemModel, QDebug, QModelIndex, QModelRoleDataSpan
  from . import QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDebug = WAIT['QDebug']
  QModelIndex = WAIT['QModelIndex']
  QModelRoleDataSpan = WAIT['QModelRoleDataSpan']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPersistentModelIndex(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPersistentModelIndex: a plain Python object standing
  in front of one C++ QPersistentModelIndex.

  C++ hands a QPersistentModelIndex around as a copy, so every C++
  QPersistentModelIndex behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QPersistentModelIndex that has a ritual and that
  Python can call so far, 20 names in all: 'swap', 'row', 'column',
  'internalPointer', 'constInternalPointer', 'internalId', 'parent',
  'sibling', 'data', 'multiData', 'flags', 'model', 'isValid', '__eq__',
  '__ne__', '__lt__', '__gt__', '__le__', '__ge__', '__rlshift__'. It can be
  made from Python, in 3 ways; see '__init__'. The data members of Qt's
  QPersistentModelIndex that Python can read are attributes, 1 in all: 'd';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPersistentModelIndex::~QPersistentModelIndex()': the destructor:
    Python removes its C++ QPersistentModelIndex by it, and has no other use
    for it.
  - Qt's 'QPersistentModelIndex &QPersistentModelIndex::operator=(const
    QPersistentModelIndex &other)': assignment: Python binds a name and has
    no operator for it.
  - Qt's 'QPersistentModelIndex::QPersistentModelIndex(QPersistentModelIndex
    &&other)': takes a type Python has no way to hand over yet.
  - Qt's 'QPersistentModelIndex
    &QPersistentModelIndex::operator=(QPersistentModelIndex &&other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QPersistentModelIndex &QPersistentModelIndex::operator=(const
    QModelIndex &other)': assignment: Python binds a name and has no operator
    for it.
  - Qt's 'bool operator==(const QModelIndex &lhs, const QPersistentModelIndex
    &rhs)': takes in Python what 'bool operator==(const QPersistentModelIndex
    &lhs, const QModelIndex &rhs)' takes.
  - Qt's 'bool operator!=(const QModelIndex &lhs, const QPersistentModelIndex
    &rhs)': takes in Python what 'bool operator!=(const QPersistentModelIndex
    &lhs, const QModelIndex &rhs)' takes.
  - Qt's 'bool operator<(const QModelIndex &lhs, const QPersistentModelIndex
    &rhs)': takes in Python what 'bool operator>(const QPersistentModelIndex
    &lhs, const QModelIndex &rhs)' takes.
  - Qt's 'bool operator>(const QModelIndex &lhs, const QPersistentModelIndex
    &rhs)': takes in Python what 'bool operator<(const QPersistentModelIndex
    &lhs, const QModelIndex &rhs)' takes.
  - Qt's 'bool operator<=(const QModelIndex &lhs, const QPersistentModelIndex
    &rhs)': takes in Python what 'bool operator>=(const QPersistentModelIndex
    &lhs, const QModelIndex &rhs)' takes.
  - Qt's 'bool operator>=(const QModelIndex &lhs, const QPersistentModelIndex
    &rhs)': takes in Python what 'bool operator<=(const QPersistentModelIndex
    &lhs, const QModelIndex &rhs)' takes.

  What to expect
  --------------

  - The C++ QPersistentModelIndex is created at the first use, not by
    'QPersistentModelIndex(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPersistentModelIndex back gives a copy the ritual
    made for Python, in a new cute QPersistentModelIndex.
  - Qt's 'QModelIndex QPersistentModelIndex::operator QModelIndex() const'
    is 'QModelIndex(persistent)', the index it stands for, made at once,
    and every function taking a QModelIndex takes a QPersistentModelIndex
    as well, as in C++; see 'QModelIndex.__init__'. Written by hand.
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
  __qt_class__ = 'QPersistentModelIndex'

  #  What C++ makes a QPersistentModelIndex of, unasked, where a
  #  QPersistentModelIndex is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QPersistentModelIndex is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QModelIndex',)

  #  Qt's '~QPersistentModelIndex()'. Naming it makes this a value class:
  #  Python owns every C++ QPersistentModelIndex behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QPersistentModelIndexD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPersistentModelIndex, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  d = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> Optional[QPersistentModelIndexData]:
    """
    Reads Qt's data member 'QPersistentModelIndexData *
    QPersistentModelIndex::d'.
    """
    #  reads the data member QPersistentModelIndexData *
    #      QPersistentModelIndex::d
    address = self.uglySide.call('ritual_get_21QPersistentModelIndex1d')
    from . import QPersistentModelIndexData
    return QPersistentModelIndexData._cuteAt(address)

  def row(self) -> int:
    """
    Calls Qt's 'int QPersistentModelIndex::row() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpersistentmodelindex.html#row
    """
    #  int QPersistentModelIndex::row() const
    return self.uglySide.call('ritual_ZNK21QPersistentModelIndex3rowEv')

  def column(self) -> int:
    """
    Calls Qt's 'int QPersistentModelIndex::column() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpersistentmodelindex.html#column
    """
    #  int QPersistentModelIndex::column() const
    return self.uglySide.call('ritual_ZNK21QPersistentModelIndex6columnEv')

  def internalPointer(self) -> Optional[int]:
    """
    Calls Qt's 'void *QPersistentModelIndex::internalPointer() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpersistentmodelindex.html#internalPointer

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.
    """
    #  void *QPersistentModelIndex::internalPointer() const
    return self.uglySide.call(
        'ritual_ZNK21QPersistentModelIndex15internalPointerEv',
    )

  def constInternalPointer(self) -> Optional[int]:
    """
    Calls Qt's 'const void *QPersistentModelIndex::constInternalPointer()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpersistentmodelindex.html#constInternalPointer

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'const void *', as a number; None when Qt
      gave back no address.
    """
    #  const void *QPersistentModelIndex::constInternalPointer() const
    return self.uglySide.call(
        'ritual_ZNK21QPersistentModelIndex20constInternalPointerEv',
    )

  def internalId(self) -> int:
    """
    Calls Qt's 'quintptr QPersistentModelIndex::internalId() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpersistentmodelindex.html#internalId
    """
    #  quintptr QPersistentModelIndex::internalId() const
    return self.uglySide.call(
        'ritual_ZNK21QPersistentModelIndex10internalIdEv',
    )

  def parent(self) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex QPersistentModelIndex::parent() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpersistentmodelindex.html#parent

    Returns
    -------

    QModelIndex
      A new cute QModelIndex around the copy Qt gave back. Python owns it.
    """
    #  QModelIndex QPersistentModelIndex::parent() const
    address = self.uglySide.call(
        'ritual_ZNK21QPersistentModelIndex6parentEv',
    )
    from . import QModelIndex
    return QModelIndex._cuteOwning(address)

  @overload(int, int)
  def sibling(self, row: int, column: int) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex QPersistentModelIndex::sibling(int row, int
    column) const'.

    Qt's own words: https://doc.qt.io/qt-6/qpersistentmodelindex.html#sibling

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
    #  QModelIndex QPersistentModelIndex::sibling(int row, int column) const
    address = self.uglySide.call(
        'ritual_ZNK21QPersistentModelIndex7siblingEii', row, column,
    )
    from . import QModelIndex
    return QModelIndex._cuteOwning(address)

  @overload()
  @overload(Qt.ItemDataRole)
  def data(
      self,
      role: Qt.ItemDataRole = Qt.ItemDataRole.DisplayRole,
  ) -> QVariant:
    """
    Calls Qt's 'QVariant QPersistentModelIndex::data(int role) const' with
    a role Qt names, as 'index.data(Qt.ToolTipRole)'. Written by hand on
    2026-12-07: Qt declares an 'int' where its callers pass a member of
    'Qt::ItemDataRole', and C++ makes the number of the member unasked.

    Qt's own words: https://doc.qt.io/qt-6/qpersistentmodelindex.html#data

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
    #  QVariant QPersistentModelIndex::data(int role) const
    address = self.uglySide.call(
        'ritual_ZNK21QPersistentModelIndex4dataEi', role.value,
    )
    from . import QVariant
    return QVariant._cuteOwning(address)

  @overload(int)
  def data(self, role: int) -> QVariant:
    """
    Calls Qt's 'QVariant QPersistentModelIndex::data(int role) const' with
    a role given by its number, as a role of a program's own,
    'Qt.UserRole + 1'.

    Qt's own words: https://doc.qt.io/qt-6/qpersistentmodelindex.html#data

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
      infoSpec = """Qt's 'QPersistentModelIndex::data' takes a role in an
      'int', from %d to %d, not %d."""
      info = infoSpec % (-2 ** 31, 2 ** 31 - 1, role)
      raise OverflowError(' '.join(info.split()))
    #  QVariant QPersistentModelIndex::data(int role) const
    address = self.uglySide.call(
        'ritual_ZNK21QPersistentModelIndex4dataEi', role,
    )
    from . import QVariant
    return QVariant._cuteOwning(address)

  def flags(self) -> Qt.ItemFlags:
    """
    Calls Qt's 'Qt::ItemFlags QPersistentModelIndex::flags() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpersistentmodelindex.html#flags

    Returns
    -------

    Qt.ItemFlags
      The value standing for the combination Qt gave back.
    """
    #  Qt::ItemFlags QPersistentModelIndex::flags() const
    return Qt.ItemFlags(self.uglySide.call(
        'ritual_ZNK21QPersistentModelIndex5flagsEv',
    ))

  def model(self) -> Optional[QAbstractItemModel]:
    """
    Calls Qt's 'const QAbstractItemModel *QPersistentModelIndex::model()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qpersistentmodelindex.html#model

    Returns
    -------

    Optional[QAbstractItemModel]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QAbstractItemModel *QPersistentModelIndex::model() const
    address = self.uglySide.call('ritual_ZNK21QPersistentModelIndex5modelEv')
    from . import QAbstractItemModel
    return QAbstractItemModel._cuteAt(address)

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QPersistentModelIndex::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpersistentmodelindex.html#isValid
    """
    #  bool QPersistentModelIndex::isValid() const
    return self.uglySide.call('ritual_ZNK21QPersistentModelIndex7isValidEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.SET
  def _setD(self, value: QPersistentModelIndexData) -> None:
    """
    Writes Qt's data member 'QPersistentModelIndexData *
    QPersistentModelIndex::d'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QPersistentModelIndexData
    if not isinstance(value, (QPersistentModelIndexData, NoneType)):
      raise TypeException('d', value, QPersistentModelIndexData, NoneType)
    #  writes the data member QPersistentModelIndexData *
    #      QPersistentModelIndex::d
    self.uglySide.call(
        'ritual_set_21QPersistentModelIndex1d', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPersistentModelIndex:
    """
    Gives a new QPersistentModelIndex made by Qt's copy constructor: a C++
    QPersistentModelIndex of its own, which Python owns, holding what this
    one holds.
    """
    return QPersistentModelIndex(self)

  def __deepcopy__(self, memo: dict) -> QPersistentModelIndex:
    """As '__copy__': C++ copies a QPersistentModelIndex whole."""
    return QPersistentModelIndex(self)

  @overload(THIS)
  def __eq__(self, rhs: QPersistentModelIndex) -> bool:
    """
    Calls Qt's 'bool operator==(const QPersistentModelIndex &lhs, const
    QPersistentModelIndex &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpersistentmodelindex.html#operator==

    Parameters
    ----------

    rhs : QPersistentModelIndex
      Passed on as a value: Qt reads the C++ QPersistentModelIndex, which
      stays Python's own.
    """
    #  bool operator==(const QPersistentModelIndex &lhs, const
    #      QPersistentModelIndex &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK21QPersistentModelIndexS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QModelIndex)
  def __eq__(self, rhs: QModelIndex) -> bool:
    """
    Calls Qt's 'bool operator==(const QPersistentModelIndex &lhs, const
    QModelIndex &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpersistentmodelindex.html#operator==

    Parameters
    ----------

    rhs : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool operator==(const QPersistentModelIndex &lhs, const QModelIndex
    #      &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK21QPersistentModelIndexRK11QModelIndex',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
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
  def __ne__(self, rhs: QPersistentModelIndex) -> bool:
    """
    Calls Qt's 'bool operator!=(const QPersistentModelIndex &lhs, const
    QPersistentModelIndex &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpersistentmodelindex.html#operator!=

    Parameters
    ----------

    rhs : QPersistentModelIndex
      Passed on as a value: Qt reads the C++ QPersistentModelIndex, which
      stays Python's own.
    """
    #  bool operator!=(const QPersistentModelIndex &lhs, const
    #      QPersistentModelIndex &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK21QPersistentModelIndexS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QModelIndex)
  def __ne__(self, rhs: QModelIndex) -> bool:
    """
    Calls Qt's 'bool operator!=(const QPersistentModelIndex &lhs, const
    QModelIndex &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpersistentmodelindex.html#operator!=

    Parameters
    ----------

    rhs : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool operator!=(const QPersistentModelIndex &lhs, const QModelIndex
    #      &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK21QPersistentModelIndexRK11QModelIndex',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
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
  def __lt__(self, rhs: QPersistentModelIndex) -> bool:
    """
    Calls Qt's 'bool operator<(const QPersistentModelIndex &lhs, const
    QPersistentModelIndex &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpersistentmodelindex.html#operator<

    Parameters
    ----------

    rhs : QPersistentModelIndex
      Passed on as a value: Qt reads the C++ QPersistentModelIndex, which
      stays Python's own.
    """
    #  bool operator<(const QPersistentModelIndex &lhs, const
    #      QPersistentModelIndex &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZltRK21QPersistentModelIndexS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QModelIndex)
  def __lt__(self, rhs: QModelIndex) -> bool:
    """
    Calls Qt's 'bool operator<(const QPersistentModelIndex &lhs, const
    QModelIndex &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpersistentmodelindex.html#operator<

    Parameters
    ----------

    rhs : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool operator<(const QPersistentModelIndex &lhs, const QModelIndex
    #      &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZltRK21QPersistentModelIndexRK11QModelIndex',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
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
  def __gt__(self, rhs: QPersistentModelIndex) -> bool:
    """
    Calls Qt's 'bool operator>(const QPersistentModelIndex &lhs, const
    QPersistentModelIndex &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpersistentmodelindex.html#operator>

    Parameters
    ----------

    rhs : QPersistentModelIndex
      Passed on as a value: Qt reads the C++ QPersistentModelIndex, which
      stays Python's own.
    """
    #  bool operator>(const QPersistentModelIndex &lhs, const
    #      QPersistentModelIndex &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgtRK21QPersistentModelIndexS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QModelIndex)
  def __gt__(self, rhs: QModelIndex) -> bool:
    """
    Calls Qt's 'bool operator>(const QPersistentModelIndex &lhs, const
    QModelIndex &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpersistentmodelindex.html#operator>

    Parameters
    ----------

    rhs : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool operator>(const QPersistentModelIndex &lhs, const QModelIndex
    #      &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgtRK21QPersistentModelIndexRK11QModelIndex',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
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
  def __le__(self, rhs: QPersistentModelIndex) -> bool:
    """
    Calls Qt's 'bool operator<=(const QPersistentModelIndex &lhs, const
    QPersistentModelIndex &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpersistentmodelindex.html#operator<=

    Parameters
    ----------

    rhs : QPersistentModelIndex
      Passed on as a value: Qt reads the C++ QPersistentModelIndex, which
      stays Python's own.
    """
    #  bool operator<=(const QPersistentModelIndex &lhs, const
    #      QPersistentModelIndex &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZleRK21QPersistentModelIndexS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QModelIndex)
  def __le__(self, rhs: QModelIndex) -> bool:
    """
    Calls Qt's 'bool operator<=(const QPersistentModelIndex &lhs, const
    QModelIndex &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpersistentmodelindex.html#operator<=

    Parameters
    ----------

    rhs : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool operator<=(const QPersistentModelIndex &lhs, const QModelIndex
    #      &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZleRK21QPersistentModelIndexRK11QModelIndex',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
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
  def __ge__(self, rhs: QPersistentModelIndex) -> bool:
    """
    Calls Qt's 'bool operator>=(const QPersistentModelIndex &lhs, const
    QPersistentModelIndex &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpersistentmodelindex.html#operator>=

    Parameters
    ----------

    rhs : QPersistentModelIndex
      Passed on as a value: Qt reads the C++ QPersistentModelIndex, which
      stays Python's own.
    """
    #  bool operator>=(const QPersistentModelIndex &lhs, const
    #      QPersistentModelIndex &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgeRK21QPersistentModelIndexS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QModelIndex)
  def __ge__(self, rhs: QModelIndex) -> bool:
    """
    Calls Qt's 'bool operator>=(const QPersistentModelIndex &lhs, const
    QModelIndex &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpersistentmodelindex.html#operator>=

    Parameters
    ----------

    rhs : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool operator>=(const QPersistentModelIndex &lhs, const QModelIndex
    #      &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgeRK21QPersistentModelIndexRK11QModelIndex',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ge__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(QDebug)
  def __rlshift__(self, a0: QDebug) -> QDebug:
    """
    Calls Qt's 'QDebug operator<<(QDebug a0, const QPersistentModelIndex
    &a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpersistentmodelindex.html#operator<<

    Parameters
    ----------

    a0 : QDebug
      Passed on as a value: Qt reads the C++ QDebug, which stays Python's
      own.

    Returns
    -------

    QDebug
      A new cute QDebug around the copy Qt gave back. Python owns it.
    """
    #  QDebug operator<<(QDebug a0, const QPersistentModelIndex &a1)
    address = Rituals.callFrom(
        'QtCore', 'ritual_Zls6QDebugRK21QPersistentModelIndex',
        CuteMixin._valueOf(a0), CuteMixin._valueOf(self),
    )
    from . import QDebug
    return QDebug._cuteOwning(address)

  @overload.fallback
  def __rlshift__(self, *args: object) -> object:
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
    Notes what was given, for Qt's
    'QPersistentModelIndex::QPersistentModelIndex()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpersistentmodelindex.html#QPersistentModelIndex
    """
    #  QPersistentModelIndex::QPersistentModelIndex()
    self._noteCreation(QPersistentModelIndex, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN21QPersistentModelIndexC1Ev',
    ))

  @overload(QModelIndex)
  def __init__(self, index: QModelIndex) -> None:
    """
    Notes what was given, for Qt's
    'QPersistentModelIndex::QPersistentModelIndex(const QModelIndex &index)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpersistentmodelindex.html#QPersistentModelIndex

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  QPersistentModelIndex::QPersistentModelIndex(const QModelIndex &index)
    self._noteCreation(QPersistentModelIndex, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN21QPersistentModelIndexC1ERK11QModelIndex',
        self._valueOf(index),
    ))

  @overload(THIS)
  def __init__(self, other: QPersistentModelIndex) -> None:
    """
    Notes what was given, for Qt's
    'QPersistentModelIndex::QPersistentModelIndex(const QPersistentModelIndex
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpersistentmodelindex.html#QPersistentModelIndex

    Parameters
    ----------

    other : QPersistentModelIndex
      Passed on as a value: Qt reads the C++ QPersistentModelIndex, which
      stays Python's own.
    """
    #  QPersistentModelIndex::QPersistentModelIndex(const
    #      QPersistentModelIndex &other)
    self._noteCreation(QPersistentModelIndex, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN21QPersistentModelIndexC1ERKS_',
        self._valueOf(other),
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

  @overload(THIS)
  def swap(self, other: QPersistentModelIndex) -> None:
    """
    Calls Qt's 'void QPersistentModelIndex::swap(QPersistentModelIndex
    &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qpersistentmodelindex.html#swap

    Parameters
    ----------

    other : QPersistentModelIndex
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QPersistentModelIndex::swap(QPersistentModelIndex &other)
    self.uglySide.call(
        'ritual_ZN21QPersistentModelIndex4swapERS_', self._addressOf(other),
    )

  @overload(QModelRoleDataSpan)
  def multiData(self, roleDataSpan: QModelRoleDataSpan) -> None:
    """
    Calls Qt's 'void QPersistentModelIndex::multiData(QModelRoleDataSpan
    roleDataSpan) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpersistentmodelindex.html#multiData

    Parameters
    ----------

    roleDataSpan : QModelRoleDataSpan
      Passed on as a value: Qt reads the C++ QModelRoleDataSpan, which stays
      Python's own.
    """
    #  void QPersistentModelIndex::multiData(QModelRoleDataSpan roleDataSpan)
    #      const
    self.uglySide.call(
        'ritual_ZNK21QPersistentModelIndex9multiDataE18QModelRoleDataSpan',
        self._valueOf(roleDataSpan),
    )


#  Qt's 'QList<QPersistentModelIndex>': the list of QPersistentModelIndex,
#  which 'QList[QPersistentModelIndex]' gives. It is made here, so that there
#  is one as soon as there can be a QPersistentModelIndex.
QList.createSpecialization(
    QPersistentModelIndex, 'value',
    make='ritual_list_make_QPersistentModelIndex',
    add='ritual_list_add_QPersistentModelIndex',
    size='ritual_list_size_QPersistentModelIndex',
    at='ritual_list_at_QPersistentModelIndex',
    drop='ritual_list_drop_QPersistentModelIndex',
)


#  Qt's 'QSet<QPersistentModelIndex>': the set of QPersistentModelIndex,
#  which 'QSet[QPersistentModelIndex]' gives. It is made here, so that there
#  is one as soon as there can be a QPersistentModelIndex.
QSet.createSpecialization(
    QPersistentModelIndex, 'value',
    make='ritual_qset_make_QPersistentModelIndex',
    add='ritual_qset_add_QPersistentModelIndex',
    size='ritual_qset_size_QPersistentModelIndex',
    at='ritual_qset_at_QPersistentModelIndex',
    drop='ritual_qset_drop_QPersistentModelIndex',
)
