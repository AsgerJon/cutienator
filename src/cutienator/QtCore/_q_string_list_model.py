"""
QStringListModel binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qstringlistmodel.h, Qt 6.12.0. Changes made here are lost, save
#  'data', written by hand on 2026-12-07 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import Qt, QAbstractListModel, QMap, QObject, QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QMetaObject, QModelIndex, QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QModelIndex = WAIT['QModelIndex']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QStringListModel(QAbstractListModel):
  """
  The cute side of Qt's QStringListModel: a plain Python object standing in
  front of one C++ QStringListModel.

  It is built on the cute 'QAbstractListModel', as Qt's QStringListModel is
  built on Qt's QAbstractListModel, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QStringListModel that has a ritual and that Python
  can call so far, 17 names in all: 'metaObject', 'tr', 'rowCount',
  'sibling', 'data', 'setData', 'clearItemData', 'flags', 'insertRows',
  'removeRows', 'moveRows', 'itemData', 'setItemData', 'sort', 'stringList',
  'setStringList', 'supportedDropActions'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QStringListModel that Python
  can read are attributes, 1 in all: 'lst'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QStringListModel::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QStringListModel::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  4 of the 25 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QStringListModel is created at the first use, not by
    'QStringListModel(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QStringListModel.
  - Qt tells when it has removed the C++ QStringListModel. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - 'data' takes a member of 'Qt.ItemDataRole', as 'Qt.ToolTipRole', where
    Qt declares an 'int', as C++ does, and a plain number for a role of a
    program's own, as 'Qt.UserRole + 1'. Written by hand.
  """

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
    Calls Qt's 'QString QStringListModel::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qstringlistmodel.html#tr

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
    #  QString QStringListModel::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN16QStringListModel2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QStringListModel'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QStringListModel, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  lst = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @lst.GET
  def _getLst(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QStringListModel::lst' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QStringListModel. It keeps this object alive while it is
    held.
    """
    #  reads the data member QStringList QStringListModel::lst
    address = self.uglySide.call('ritual_get_16QStringListModel3lst')
    return QStringList._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QStringListModel::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringlistmodel.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QStringListModel::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK16QStringListModel10metaObjectEv',
    )
    from . import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload()
  @overload(QModelIndex)
  def rowCount(self, parent: Optional[QModelIndex] = None) -> int:
    """
    Calls Qt's 'int QStringListModel::rowCount(const QModelIndex &parent)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringlistmodel.html#rowCount

    Parameters
    ----------

    parent : Optional[QModelIndex]
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own. May be left out, as in Qt: a new 'QModelIndex()' is then
      passed on.
    """
    #  int QStringListModel::rowCount(const QModelIndex &parent) const
    if parent is None:
      from . import QModelIndex
      parent = QModelIndex()
    ritual = 'ritual_ZNK16QStringListModel8rowCountERK11QModelIndex'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QStringListModel8rowCountERK11QModelIndex'
    return self.uglySide.call(ritual, self._valueOf(parent))

  @overload(int, int, QModelIndex)
  def sibling(self, row: int, column: int, idx: QModelIndex) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex QStringListModel::sibling(int row, int column,
    const QModelIndex &idx) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringlistmodel.html#sibling

    Parameters
    ----------

    row : int
      Passed on as it is.

    column : int
      Passed on as it is.

    idx : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    QModelIndex
      A new cute QModelIndex around the copy Qt gave back. Python owns it.
    """
    #  QModelIndex QStringListModel::sibling(int row, int column, const
    #      QModelIndex &idx) const
    ritual = 'ritual_ZNK16QStringListModel7siblingEiiRK11QModelIndex'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QStringListModel7siblingEiiRK11QModelIndex'
    address = self.uglySide.call(ritual, row, column, self._valueOf(idx))
    from . import QModelIndex
    return QModelIndex._cuteOwning(address)

  @overload(QModelIndex)
  @overload(QModelIndex, Qt.ItemDataRole)
  def data(
      self,
      index: QModelIndex,
      role: Qt.ItemDataRole = Qt.ItemDataRole.DisplayRole,
  ) -> QVariant:
    """
    Calls Qt's 'QVariant QStringListModel::data(const QModelIndex &index, int
    role) const' with a role Qt names, as 'model.data(index,
    Qt.EditRole)'. Written by hand on 2026-12-07: Qt declares an 'int'
    where its callers pass a member of 'Qt::ItemDataRole', and C++ makes
    the number of the member unasked.

    Qt's own words: https://doc.qt.io/qt-6/qstringlistmodel.html#data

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
    #  QVariant QStringListModel::data(const QModelIndex &index, int role)
    #      const
    ritual = 'ritual_ZNK16QStringListModel4dataERK11QModelIndexi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QStringListModel4dataERK11QModelIndexi'
    address = self.uglySide.call(ritual, self._valueOf(index), role.value)
    from . import QVariant
    return QVariant._cuteOwning(address)

  @overload(QModelIndex, int)
  def data(self, index: QModelIndex, role: int) -> QVariant:
    """
    Calls Qt's 'QVariant QStringListModel::data(const QModelIndex &index, int
    role) const' with a role given by its number, as a role of a
    program's own, 'Qt.UserRole + 1'.

    Qt's own words: https://doc.qt.io/qt-6/qstringlistmodel.html#data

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
    #  QVariant QStringListModel::data(const QModelIndex &index, int role)
    #      const
    ritual = 'ritual_ZNK16QStringListModel4dataERK11QModelIndexi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QStringListModel4dataERK11QModelIndexi'
    address = self.uglySide.call(ritual, self._valueOf(index), role)
    from . import QVariant
    return QVariant._cuteOwning(address)

  @overload(QModelIndex)
  def flags(self, index: QModelIndex) -> Qt.ItemFlags:
    """
    Calls Qt's 'Qt::ItemFlags QStringListModel::flags(const QModelIndex
    &index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringlistmodel.html#flags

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
    #  Qt::ItemFlags QStringListModel::flags(const QModelIndex &index) const
    ritual = 'ritual_ZNK16QStringListModel5flagsERK11QModelIndex'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QStringListModel5flagsERK11QModelIndex'
    return Qt.ItemFlags(self.uglySide.call(ritual, self._valueOf(index)))

  @overload(QModelIndex)
  def itemData(self, index: QModelIndex) -> QMap[int, QVariant]:
    """
    Calls Qt's 'QMap<int, QVariant> QStringListModel::itemData(const
    QModelIndex &index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringlistmodel.html#itemData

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
    #  QMap<int, QVariant> QStringListModel::itemData(const QModelIndex
    #      &index) const
    ritual = 'ritual_ZNK16QStringListModel8itemDataERK11QModelIndex'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QStringListModel8itemDataERK11QModelIndex'
    address = self.uglySide.call(ritual, self._valueOf(index))
    from . import QVariant
    return QMap[int, QVariant]._cuteOwning(address)

  def stringList(self) -> QStringList:
    """
    Calls Qt's 'QStringList QStringListModel::stringList() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstringlistmodel.html#stringList

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QStringListModel::stringList() const
    address = self.uglySide.call(
        'ritual_ZNK16QStringListModel10stringListEv',
    )
    return QStringList._cuteOwning(address)

  def supportedDropActions(self) -> Qt.DropActions:
    """
    Calls Qt's 'Qt::DropActions QStringListModel::supportedDropActions()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qstringlistmodel.html#supportedDropActions

    Returns
    -------

    Qt.DropActions
      The value standing for the combination Qt gave back.
    """
    #  Qt::DropActions QStringListModel::supportedDropActions() const
    ritual = 'ritual_ZNK16QStringListModel20supportedDropActionsEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QStringListModel20supportedDropActionsEv'
    return Qt.DropActions(self.uglySide.call(ritual))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @lst.SET
  def _setLst(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QStringListModel::lst'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('lst', value, QStringList)
    #  writes the data member QStringList QStringListModel::lst
    self.uglySide.call(
        'ritual_set_16QStringListModel3lst', self._valueOf(value),
    )

  @overload(QModelIndex, QVariant)
  @overload(QModelIndex, QVariant, int)
  def setData(
      self,
      index: QModelIndex,
      value: QVariant,
      role: int = 2,
  ) -> bool:
    """
    Calls Qt's 'bool QStringListModel::setData(const QModelIndex &index,
    const QVariant &value, int role)'.

    Qt's own words: https://doc.qt.io/qt-6/qstringlistmodel.html#setData

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    role : int
      Passed on as it is. May be left out, as in Qt: it is then 2.
    """
    #  bool QStringListModel::setData(const QModelIndex &index, const
    #      QVariant &value, int role)
    ritual = (
        'ritual_ZN16QStringListModel7setDataERK11QModelIndexRK8QVarianti')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QStringListModel7setDataERK11QModelIndexRK8QVaria'
          'nti')
    return self.uglySide.call(
        ritual, self._valueOf(index), self._valueOf(value), role,
    )

  @overload(QModelIndex, QMap[int, QVariant])
  def setItemData(
      self,
      index: QModelIndex,
      roles: QMap[int, QVariant],
  ) -> bool:
    """
    Calls Qt's 'bool QStringListModel::setItemData(const QModelIndex &index,
    const QMap<int, QVariant> &roles)'.

    Qt's own words: https://doc.qt.io/qt-6/qstringlistmodel.html#setItemData

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    roles : QMap[int, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.
    """
    #  bool QStringListModel::setItemData(const QModelIndex &index, const
    #      QMap<int, QVariant> &roles)
    ritual = (
        'ritual_ZN16QStringListModel11setItemDataERK11QModelIndexRK4QMapIi8'
        'QVariantE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QStringListModel11setItemDataERK11QModelIndexRK4Q'
          'MapIi8QVariantE')
    return self.uglySide.call(
        ritual, self._valueOf(index), self._valueOf(roles),
    )

  @overload(QStringList)
  def setStringList(self, strings: QStringList) -> None:
    """
    Calls Qt's 'void QStringListModel::setStringList(const QStringList
    &strings)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qstringlistmodel.html#setStringList

    Parameters
    ----------

    strings : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QStringListModel::setStringList(const QStringList &strings)
    self.uglySide.call(
        'ritual_ZN16QStringListModel13setStringListERK5QListI7QStringE',
        self._valueOf(strings),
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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's
    'QStringListModel::QStringListModel(QObject *parent)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstringlistmodel.html#QStringListModel

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QStringListModel::QStringListModel(QObject *parent)
    self._noteCreation(QStringListModel, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN16QStringListModelC1EP7QObject',
        self._addressOf(parent, 'QObject'),
    ))

  @overload(QStringList)
  @overload(QStringList, QObject)
  @overload(QStringList, NoneType)
  def __init__(
      self,
      strings: QStringList,
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's 'QStringListModel::QStringListModel(const
    QStringList &strings, QObject *parent)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstringlistmodel.html#QStringListModel

    Parameters
    ----------

    strings : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QStringListModel::QStringListModel(const QStringList &strings, QObject
    #      *parent)
    self._noteCreation(QStringListModel, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN16QStringListModelC1ERK5QListI7QStringEP7QObject',
        self._valueOf(strings), self._addressOf(parent, 'QObject'),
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

  @overload(QModelIndex)
  def clearItemData(self, index: QModelIndex) -> bool:
    """
    Calls Qt's 'bool QStringListModel::clearItemData(const QModelIndex
    &index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qstringlistmodel.html#clearItemData

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  bool QStringListModel::clearItemData(const QModelIndex &index)
    ritual = 'ritual_ZN16QStringListModel13clearItemDataERK11QModelIndex'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QStringListModel13clearItemDataERK11QModelIndex')
    return self.uglySide.call(ritual, self._valueOf(index))

  @overload(int, int)
  @overload(int, int, QModelIndex)
  def insertRows(
      self,
      row: int,
      count: int,
      parent: Optional[QModelIndex] = None,
  ) -> bool:
    """
    Calls Qt's 'bool QStringListModel::insertRows(int row, int count, const
    QModelIndex &parent)'.

    Qt's own words: https://doc.qt.io/qt-6/qstringlistmodel.html#insertRows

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
    #  bool QStringListModel::insertRows(int row, int count, const
    #      QModelIndex &parent)
    if parent is None:
      from . import QModelIndex
      parent = QModelIndex()
    ritual = 'ritual_ZN16QStringListModel10insertRowsEiiRK11QModelIndex'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QStringListModel10insertRowsEiiRK11QModelIndex')
    return self.uglySide.call(ritual, row, count, self._valueOf(parent))

  @overload(int, int)
  @overload(int, int, QModelIndex)
  def removeRows(
      self,
      row: int,
      count: int,
      parent: Optional[QModelIndex] = None,
  ) -> bool:
    """
    Calls Qt's 'bool QStringListModel::removeRows(int row, int count, const
    QModelIndex &parent)'.

    Qt's own words: https://doc.qt.io/qt-6/qstringlistmodel.html#removeRows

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
    #  bool QStringListModel::removeRows(int row, int count, const
    #      QModelIndex &parent)
    if parent is None:
      from . import QModelIndex
      parent = QModelIndex()
    ritual = 'ritual_ZN16QStringListModel10removeRowsEiiRK11QModelIndex'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QStringListModel10removeRowsEiiRK11QModelIndex')
    return self.uglySide.call(ritual, row, count, self._valueOf(parent))

  @overload(QModelIndex, int, int, QModelIndex, int)
  def moveRows(
      self,
      sourceParent: QModelIndex,
      sourceRow: int,
      count: int,
      destinationParent: QModelIndex,
      destinationChild: int,
  ) -> bool:
    """
    Calls Qt's 'bool QStringListModel::moveRows(const QModelIndex
    &sourceParent, int sourceRow, int count, const QModelIndex
    &destinationParent, int destinationChild)'.

    Qt's own words: https://doc.qt.io/qt-6/qstringlistmodel.html#moveRows

    Parameters
    ----------

    sourceParent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    sourceRow : int
      Passed on as it is.

    count : int
      Passed on as it is.

    destinationParent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    destinationChild : int
      Passed on as it is.
    """
    #  bool QStringListModel::moveRows(const QModelIndex &sourceParent, int
    #      sourceRow, int count, const QModelIndex &destinationParent, int
    #      destinationChild)
    ritual = 'ritual_ZN16QStringListModel8moveRowsERK11QModelIndexiiS2_i'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QStringListModel8moveRowsERK11QModelIndexiiS2_i')
    return self.uglySide.call(
        ritual,
        self._valueOf(sourceParent), sourceRow, count,
        self._valueOf(destinationParent), destinationChild,
    )

  @overload(int)
  @overload(int, Qt.SortOrder)
  def sort(
      self,
      column: int,
      order: Qt.SortOrder = Qt.SortOrder.AscendingOrder,
  ) -> None:
    """
    Calls Qt's 'void QStringListModel::sort(int column, Qt::SortOrder
    order)'.

    Qt's own words: https://doc.qt.io/qt-6/qstringlistmodel.html#sort

    Parameters
    ----------

    column : int
      Passed on as it is.

    order : Qt.SortOrder
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.SortOrder.AscendingOrder.
    """
    #  void QStringListModel::sort(int column, Qt::SortOrder order)
    ritual = 'ritual_ZN16QStringListModel4sortEiN2Qt9SortOrderE'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QStringListModel4sortEiN2Qt9SortOrderE'
    self.uglySide.call(ritual, column, order.value)
