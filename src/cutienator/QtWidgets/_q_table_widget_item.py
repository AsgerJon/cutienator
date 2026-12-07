"""
QTableWidgetItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/qtablewidget.h, Qt 6.12.0. Changes made here are lost, save
#  'data', 'setData', 'setTextAlignment', written by hand on 2026-12-07 and
#  kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QDataStream, QSize, QVariant
  from ..QtGui import QBrush, QFont, QIcon
  from . import QTableModel, QTableWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QBrush = WAIT['QBrush']
  QDataStream = WAIT['QDataStream']
  QFont = WAIT['QFont']
  QIcon = WAIT['QIcon']
  QSize = WAIT['QSize']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTableWidgetItem(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTableWidgetItem: a plain Python object standing in
  front of one C++ QTableWidgetItem.

  C++ hands a QTableWidgetItem around as a copy, so every C++
  QTableWidgetItem behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QTableWidgetItem that has a ritual and that Python
  can call so far, 37 names in all: 'clone', 'tableWidget', 'row', 'column',
  'setSelected', 'isSelected', 'flags', 'setFlags', 'text', 'setText',
  'icon', 'setIcon', 'statusTip', 'setStatusTip', 'toolTip', 'setToolTip',
  'whatsThis', 'setWhatsThis', 'font', 'setFont', 'textAlignment',
  'setTextAlignment', 'background', 'setBackground', 'foreground',
  'setForeground', 'checkState', 'setCheckState', 'sizeHint', 'setSizeHint',
  'data', 'setData', '__lt__', 'read', 'write', 'type', 'tableModel'. It can
  be made from Python, in 4 ways; see '__init__'. The data members of Qt's
  QTableWidgetItem that Python can read are attributes, 5 in all: 'rtti',
  'values', 'view', 'd', 'itemFlags'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTableWidgetItem::~QTableWidgetItem()': the destructor: Python
    removes its C++ QTableWidgetItem by it, and has no other use for it.
  - Qt's 'void QTableWidgetItem::setTextAlignment(Qt::Alignment alignment)':
    takes in Python what 'void
    QTableWidgetItem::setTextAlignment(Qt::AlignmentFlag alignment)' takes.
  - Qt's 'QTableWidgetItem &QTableWidgetItem::operator=(const
    QTableWidgetItem &other)': assignment: Python binds a name and has no
    operator for it.

  What to expect
  --------------

  - The C++ QTableWidgetItem is created at the first use, not by
    'QTableWidgetItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTableWidgetItem back gives a copy the ritual made
    for Python, in a new cute QTableWidgetItem.
  - Where Qt declares 'int role', 'data' and 'setData' take a member of
    'Qt.ItemDataRole', as 'item.data(Qt.ToolTipRole)', and a whole number,
    as a role of a program's own, 'Qt.UserRole + 1': written by hand on
    2026-12-07. 'setTextAlignment' takes a value of 'Qt.AlignmentFlag' by
    Qt's own 'setTextAlignment(Qt::AlignmentFlag)', and a join with members
    of other enums, 'CuteJoin', by 'setTextAlignment(int)', as C++ does.
    A number out of the range of Qt's 'int' raises 'OverflowError'.
  """

  #  The enums Qt writes inside QTableWidgetItem, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class ItemType(CuteNum):
    """
    The enum 'QTableWidgetItem::ItemType' of Qt, with the 2 names Qt gives in
    it.
    """

    Type = Kee[int](0)
    UserType = Kee[int](1000)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTableWidgetItem'

  #  A C++ QTableWidgetItem Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QTableWidgetItem'

  #  The functions Qt calls itself that QTableWidgetItem is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'clone': (
          ('_ZNK16QTableWidgetItem5cloneEv',
           ('address', 'address', 'QtWidgets:QTableWidgetItem'),
           ()),
      ),
      'data': (
          ('_ZNK16QTableWidgetItem4dataEi',
           ('address', 'value', 'QtCore:QVariant'),
           (
               ('int', 'number', ''),
           )),
      ),
      'setData': (
          ('_ZN16QTableWidgetItem7setDataEiRK8QVariant',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
               ('address', 'value', 'QtCore:QVariant'),
           )),
      ),
      'read': (
          ('_ZN16QTableWidgetItem4readER11QDataStream',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QDataStream'),
           )),
      ),
      'write': (
          ('_ZNK16QTableWidgetItem5writeER11QDataStream',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QDataStream'),
           )),
      ),
  }

  #  Qt's '~QTableWidgetItem()'. Naming it makes this a value class: Python
  #  owns every C++ QTableWidgetItem behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QTableWidgetItemD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTableWidgetItem, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  rtti = Field()
  values = Field()
  view = Field()
  d = Field()
  itemFlags = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rtti.GET
  def _getRtti(self) -> int:
    """
    Reads Qt's data member 'int QTableWidgetItem::rtti'.
    """
    #  reads the data member int QTableWidgetItem::rtti
    return self.uglySide.call('ritual_get_16QTableWidgetItem4rtti')

  @values.GET
  def _getValues(self) -> QList[QWidgetItemData]:
    """
    Reads Qt's data member 'QList<QWidgetItemData> QTableWidgetItem::values'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QTableWidgetItem. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<QWidgetItemData> QTableWidgetItem::values
    address = self.uglySide.call('ritual_get_16QTableWidgetItem6values')
    from . import QWidgetItemData
    return QList[QWidgetItemData]._cuteInside(address, self)

  @view.GET
  def _getView(self) -> Optional[QTableWidget]:
    """
    Reads Qt's data member 'QTableWidget * QTableWidgetItem::view'.
    """
    #  reads the data member QTableWidget * QTableWidgetItem::view
    address = self.uglySide.call('ritual_get_16QTableWidgetItem4view')
    from . import QTableWidget
    return QTableWidget._cuteAt(address)

  @d.GET
  def _getD(self) -> Optional[QTableWidgetItemPrivate]:
    """
    Reads Qt's data member 'QTableWidgetItemPrivate * QTableWidgetItem::d'.
    """
    #  reads the data member QTableWidgetItemPrivate * QTableWidgetItem::d
    address = self.uglySide.call('ritual_get_16QTableWidgetItem1d')
    from . import QTableWidgetItemPrivate
    return QTableWidgetItemPrivate._cuteAt(address)

  @itemFlags.GET
  def _getItemFlags(self) -> Qt.ItemFlags:
    """
    Reads Qt's data member 'Qt::ItemFlags QTableWidgetItem::itemFlags'.
    """
    #  reads the data member Qt::ItemFlags QTableWidgetItem::itemFlags
    return Qt.ItemFlags(self.uglySide.call(
        'ritual_get_16QTableWidgetItem9itemFlags',
    ))

  def clone(self) -> Optional[QTableWidgetItem]:
    """
    Calls Qt's 'QTableWidgetItem *QTableWidgetItem::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtablewidgetitem.html#clone

    Returns
    -------

    Optional[QTableWidgetItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTableWidgetItem *QTableWidgetItem::clone() const
    ritual = 'ritual_ZNK16QTableWidgetItem5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QTableWidgetItem5cloneEv'
    address = self.uglySide.call(ritual)
    return QTableWidgetItem._cuteAt(address)

  def tableWidget(self) -> Optional[QTableWidget]:
    """
    Calls Qt's 'QTableWidget *QTableWidgetItem::tableWidget() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtablewidgetitem.html#tableWidget

    Returns
    -------

    Optional[QTableWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTableWidget *QTableWidgetItem::tableWidget() const
    address = self.uglySide.call(
        'ritual_ZNK16QTableWidgetItem11tableWidgetEv',
    )
    from . import QTableWidget
    return QTableWidget._cuteAt(address)

  def row(self) -> int:
    """
    Calls Qt's 'int QTableWidgetItem::row() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtablewidgetitem.html#row
    """
    #  int QTableWidgetItem::row() const
    return self.uglySide.call('ritual_ZNK16QTableWidgetItem3rowEv')

  def column(self) -> int:
    """
    Calls Qt's 'int QTableWidgetItem::column() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtablewidgetitem.html#column
    """
    #  int QTableWidgetItem::column() const
    return self.uglySide.call('ritual_ZNK16QTableWidgetItem6columnEv')

  def isSelected(self) -> bool:
    """
    Calls Qt's 'bool QTableWidgetItem::isSelected() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtablewidgetitem.html#isSelected
    """
    #  bool QTableWidgetItem::isSelected() const
    return self.uglySide.call('ritual_ZNK16QTableWidgetItem10isSelectedEv')

  def flags(self) -> Qt.ItemFlags:
    """
    Calls Qt's 'Qt::ItemFlags QTableWidgetItem::flags() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtablewidgetitem.html#flags

    Returns
    -------

    Qt.ItemFlags
      The value standing for the combination Qt gave back.
    """
    #  Qt::ItemFlags QTableWidgetItem::flags() const
    return Qt.ItemFlags(self.uglySide.call(
        'ritual_ZNK16QTableWidgetItem5flagsEv',
    ))

  def text(self) -> str:
    """
    Calls Qt's 'QString QTableWidgetItem::text() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtablewidgetitem.html#text

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QTableWidgetItem::text() const
    return self.uglySide.call('ritual_ZNK16QTableWidgetItem4textEv')

  def icon(self) -> QIcon:
    """
    Calls Qt's 'QIcon QTableWidgetItem::icon() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtablewidgetitem.html#icon

    Returns
    -------

    QIcon
      A new cute QIcon around the copy Qt gave back. Python owns it.
    """
    #  QIcon QTableWidgetItem::icon() const
    address = self.uglySide.call('ritual_ZNK16QTableWidgetItem4iconEv')
    from ..QtGui import QIcon
    return QIcon._cuteOwning(address)

  def statusTip(self) -> str:
    """
    Calls Qt's 'QString QTableWidgetItem::statusTip() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtablewidgetitem.html#statusTip

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QTableWidgetItem::statusTip() const
    return self.uglySide.call('ritual_ZNK16QTableWidgetItem9statusTipEv')

  def toolTip(self) -> str:
    """
    Calls Qt's 'QString QTableWidgetItem::toolTip() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtablewidgetitem.html#toolTip

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QTableWidgetItem::toolTip() const
    return self.uglySide.call('ritual_ZNK16QTableWidgetItem7toolTipEv')

  def whatsThis(self) -> str:
    """
    Calls Qt's 'QString QTableWidgetItem::whatsThis() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtablewidgetitem.html#whatsThis

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QTableWidgetItem::whatsThis() const
    return self.uglySide.call('ritual_ZNK16QTableWidgetItem9whatsThisEv')

  def font(self) -> QFont:
    """
    Calls Qt's 'QFont QTableWidgetItem::font() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtablewidgetitem.html#font

    Returns
    -------

    QFont
      A new cute QFont around the copy Qt gave back. Python owns it.
    """
    #  QFont QTableWidgetItem::font() const
    address = self.uglySide.call('ritual_ZNK16QTableWidgetItem4fontEv')
    from ..QtGui import QFont
    return QFont._cuteOwning(address)

  def textAlignment(self) -> int:
    """
    Calls Qt's 'int QTableWidgetItem::textAlignment() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtablewidgetitem.html#textAlignment
    """
    #  int QTableWidgetItem::textAlignment() const
    return self.uglySide.call(
        'ritual_ZNK16QTableWidgetItem13textAlignmentEv',
    )

  def background(self) -> QBrush:
    """
    Calls Qt's 'QBrush QTableWidgetItem::background() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtablewidgetitem.html#background

    Returns
    -------

    QBrush
      A new cute QBrush around the copy Qt gave back. Python owns it.
    """
    #  QBrush QTableWidgetItem::background() const
    address = self.uglySide.call(
        'ritual_ZNK16QTableWidgetItem10backgroundEv',
    )
    from ..QtGui import QBrush
    return QBrush._cuteOwning(address)

  def foreground(self) -> QBrush:
    """
    Calls Qt's 'QBrush QTableWidgetItem::foreground() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtablewidgetitem.html#foreground

    Returns
    -------

    QBrush
      A new cute QBrush around the copy Qt gave back. Python owns it.
    """
    #  QBrush QTableWidgetItem::foreground() const
    address = self.uglySide.call(
        'ritual_ZNK16QTableWidgetItem10foregroundEv',
    )
    from ..QtGui import QBrush
    return QBrush._cuteOwning(address)

  def checkState(self) -> Qt.CheckState:
    """
    Calls Qt's 'Qt::CheckState QTableWidgetItem::checkState() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtablewidgetitem.html#checkState

    Returns
    -------

    Qt.CheckState
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.CheckState(number)'
      gives.
    """
    #  Qt::CheckState QTableWidgetItem::checkState() const
    return Qt.CheckState(self.uglySide.call(
        'ritual_ZNK16QTableWidgetItem10checkStateEv',
    ))

  def sizeHint(self) -> QSize:
    """
    Calls Qt's 'QSize QTableWidgetItem::sizeHint() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtablewidgetitem.html#sizeHint

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QTableWidgetItem::sizeHint() const
    address = self.uglySide.call('ritual_ZNK16QTableWidgetItem8sizeHintEv')
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  @overload(Qt.ItemDataRole)
  def data(self, role: Qt.ItemDataRole) -> QVariant:
    """
    Calls Qt's 'QVariant QTableWidgetItem::data(int role) const' with a
    role Qt names, as 'item.data(Qt.ToolTipRole)'. Written by hand on
    2026-12-07: Qt declares an 'int' where its callers pass a member of
    'Qt::ItemDataRole', and C++ makes the number of the member unasked.

    Qt's own words: https://doc.qt.io/qt-6/qtablewidgetitem.html#data

    Parameters
    ----------

    role : Qt.ItemDataRole
      Passed on as its number, through the form taking the number, which
      refuses a number out of the range of Qt's 'int'.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QTableWidgetItem::data(int role) const
    return QTableWidgetItem.data(self, role.value)

  @overload(int)
  def data(self, role: int) -> QVariant:
    """
    Calls Qt's 'QVariant QTableWidgetItem::data(int role) const' with a
    role given by its number, as a role of a program's own,
    'Qt.UserRole + 1'.

    Qt's own words: https://doc.qt.io/qt-6/qtablewidgetitem.html#data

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
      infoSpec = """Qt's 'QTableWidgetItem::data' takes a role in an 'int',
      from %d to %d, not %d."""
      info = infoSpec % (-2 ** 31, 2 ** 31 - 1, role)
      raise OverflowError(' '.join(info.split()))
    #  QVariant QTableWidgetItem::data(int role) const
    ritual = 'ritual_ZNK16QTableWidgetItem4dataEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QTableWidgetItem4dataEi'
    address = self.uglySide.call(ritual, role)
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  def type(self) -> int:
    """
    Calls Qt's 'int QTableWidgetItem::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtablewidgetitem.html#type
    """
    #  int QTableWidgetItem::type() const
    return self.uglySide.call('ritual_ZNK16QTableWidgetItem4typeEv')

  def tableModel(self) -> Optional[QTableModel]:
    """
    Calls Qt's 'QTableModel *QTableWidgetItem::tableModel() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtablewidgetitem.html#tableModel

    Returns
    -------

    Optional[QTableModel]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTableModel *QTableWidgetItem::tableModel() const
    address = self.uglySide.call(
        'ritual_ZNK16QTableWidgetItem10tableModelEv',
    )
    from . import QTableModel
    return QTableModel._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rtti.SET
  def _setRtti(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTableWidgetItem::rtti'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('rtti', value, int)
    #  writes the data member int QTableWidgetItem::rtti
    self.uglySide.call('ritual_set_16QTableWidgetItem4rtti', value)

  @values.SET
  def _setValues(self, value: QList[QWidgetItemData]) -> None:
    """
    Writes Qt's data member 'QList<QWidgetItemData>
    QTableWidgetItem::values'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QWidgetItemData
    if isinstance(value, (list, tuple)):
      value = QList[QWidgetItemData](value)
    if not isinstance(value, QList[QWidgetItemData]):
      raise TypeException('values', value, QList[QWidgetItemData])
    #  writes the data member QList<QWidgetItemData> QTableWidgetItem::values
    self.uglySide.call(
        'ritual_set_16QTableWidgetItem6values', self._valueOf(value),
    )

  @view.SET
  def _setView(self, value: QTableWidget) -> None:
    """
    Writes Qt's data member 'QTableWidget * QTableWidgetItem::view'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QTableWidget
    if not isinstance(value, (QTableWidget, NoneType)):
      raise TypeException('view', value, QTableWidget, NoneType)
    #  writes the data member QTableWidget * QTableWidgetItem::view
    self.uglySide.call(
        'ritual_set_16QTableWidgetItem4view', self._addressOf(value),
    )

  @d.SET
  def _setD(self, value: QTableWidgetItemPrivate) -> None:
    """
    Writes Qt's data member 'QTableWidgetItemPrivate * QTableWidgetItem::d'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QTableWidgetItemPrivate
    if not isinstance(value, (QTableWidgetItemPrivate, NoneType)):
      raise TypeException('d', value, QTableWidgetItemPrivate, NoneType)
    #  writes the data member QTableWidgetItemPrivate * QTableWidgetItem::d
    self.uglySide.call(
        'ritual_set_16QTableWidgetItem1d', self._addressOf(value),
    )

  @itemFlags.SET
  def _setItemFlags(self, value: Qt.ItemFlags) -> None:
    """
    Writes Qt's data member 'Qt::ItemFlags QTableWidgetItem::itemFlags'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.ItemFlags):
      raise TypeException('itemFlags', value, Qt.ItemFlags)
    #  writes the data member Qt::ItemFlags QTableWidgetItem::itemFlags
    self.uglySide.call(
        'ritual_set_16QTableWidgetItem9itemFlags', value.value,
    )

  @overload(bool)
  def setSelected(self, select: bool) -> None:
    """
    Calls Qt's 'void QTableWidgetItem::setSelected(bool select)'.

    Qt's own words: https://doc.qt.io/qt-6/qtablewidgetitem.html#setSelected

    Parameters
    ----------

    select : bool
      Passed on as it is.
    """
    #  void QTableWidgetItem::setSelected(bool select)
    self.uglySide.call('ritual_ZN16QTableWidgetItem11setSelectedEb', select)

  @overload(Qt.ItemFlags)
  def setFlags(self, flags: Qt.ItemFlags) -> None:
    """
    Calls Qt's 'void QTableWidgetItem::setFlags(Qt::ItemFlags flags)'.

    Qt's own words: https://doc.qt.io/qt-6/qtablewidgetitem.html#setFlags

    Parameters
    ----------

    flags : Qt.ItemFlags
      Passed on as its number.
    """
    #  void QTableWidgetItem::setFlags(Qt::ItemFlags flags)
    self.uglySide.call(
        'ritual_ZN16QTableWidgetItem8setFlagsE6QFlagsIN2Qt8ItemFlagEE',
        flags.value,
    )

  @overload(str)
  def setText(self, text: str) -> None:
    """
    Calls Qt's 'void QTableWidgetItem::setText(const QString &text)'.

    Qt's own words: https://doc.qt.io/qt-6/qtablewidgetitem.html#setText

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QTableWidgetItem::setText(const QString &text)
    self.uglySide.call(
        'ritual_ZN16QTableWidgetItem7setTextERK7QString', text,
    )

  @overload(QIcon)
  def setIcon(self, icon: QIcon) -> None:
    """
    Calls Qt's 'void QTableWidgetItem::setIcon(const QIcon &icon)'.

    Qt's own words: https://doc.qt.io/qt-6/qtablewidgetitem.html#setIcon

    Parameters
    ----------

    icon : QIcon
      Passed on as a value: Qt reads the C++ QIcon, which stays Python's own.
    """
    #  void QTableWidgetItem::setIcon(const QIcon &icon)
    self.uglySide.call(
        'ritual_ZN16QTableWidgetItem7setIconERK5QIcon', self._valueOf(icon),
    )

  @overload(str)
  def setStatusTip(self, statusTip: str) -> None:
    """
    Calls Qt's 'void QTableWidgetItem::setStatusTip(const QString
    &statusTip)'.

    Qt's own words: https://doc.qt.io/qt-6/qtablewidgetitem.html#setStatusTip

    Parameters
    ----------

    statusTip : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QTableWidgetItem::setStatusTip(const QString &statusTip)
    self.uglySide.call(
        'ritual_ZN16QTableWidgetItem12setStatusTipERK7QString', statusTip,
    )

  @overload(str)
  def setToolTip(self, toolTip: str) -> None:
    """
    Calls Qt's 'void QTableWidgetItem::setToolTip(const QString &toolTip)'.

    Qt's own words: https://doc.qt.io/qt-6/qtablewidgetitem.html#setToolTip

    Parameters
    ----------

    toolTip : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QTableWidgetItem::setToolTip(const QString &toolTip)
    self.uglySide.call(
        'ritual_ZN16QTableWidgetItem10setToolTipERK7QString', toolTip,
    )

  @overload(str)
  def setWhatsThis(self, whatsThis: str) -> None:
    """
    Calls Qt's 'void QTableWidgetItem::setWhatsThis(const QString
    &whatsThis)'.

    Qt's own words: https://doc.qt.io/qt-6/qtablewidgetitem.html#setWhatsThis

    Parameters
    ----------

    whatsThis : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QTableWidgetItem::setWhatsThis(const QString &whatsThis)
    self.uglySide.call(
        'ritual_ZN16QTableWidgetItem12setWhatsThisERK7QString', whatsThis,
    )

  @overload(QFont)
  def setFont(self, font: QFont) -> None:
    """
    Calls Qt's 'void QTableWidgetItem::setFont(const QFont &font)'.

    Qt's own words: https://doc.qt.io/qt-6/qtablewidgetitem.html#setFont

    Parameters
    ----------

    font : QFont
      Passed on as a value: Qt reads the C++ QFont, which stays Python's own.
    """
    #  void QTableWidgetItem::setFont(const QFont &font)
    self.uglySide.call(
        'ritual_ZN16QTableWidgetItem7setFontERK5QFont', self._valueOf(font),
    )

  @overload(int)
  def setTextAlignment(self, alignment: int) -> None:
    """
    Calls Qt's 'void QTableWidgetItem::setTextAlignment(int alignment)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtablewidgetitem.html#setTextAlignment

    Parameters
    ----------

    alignment : int
      Passed on as it is, a number of 32 bits with a sign.

    Raises
    ------

    OverflowError
      'alignment' is out of the range of Qt's 'int', -2 ** 31 to
      2 ** 31 - 1: it is refused, not cut to other flags.
    """
    if not -2 ** 31 <= alignment < 2 ** 31:
      infoSpec = """Qt's 'QTableWidgetItem::setTextAlignment' takes flags in
      an 'int', from %d to %d, not %d."""
      info = infoSpec % (-2 ** 31, 2 ** 31 - 1, alignment)
      raise OverflowError(' '.join(info.split()))
    #  void QTableWidgetItem::setTextAlignment(int alignment)
    self.uglySide.call(
        'ritual_ZN16QTableWidgetItem16setTextAlignmentEi', alignment,
    )

  @overload(Qt.AlignmentFlag)
  def setTextAlignment(self, alignment: Qt.AlignmentFlag) -> None:
    """
    Calls Qt's 'void QTableWidgetItem::setTextAlignment(Qt::AlignmentFlag
    alignment)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtablewidgetitem.html#setTextAlignment

    Parameters
    ----------

    alignment : Qt.AlignmentFlag
      Passed on as its number.
    """
    #  void QTableWidgetItem::setTextAlignment(Qt::AlignmentFlag alignment)
    self.uglySide.call(
        'ritual_ZN16QTableWidgetItem16setTextAlignmentEN2Qt13AlignmentFlagE',
        alignment.value,
    )

  @overload(QBrush)
  def setBackground(self, brush: QBrush) -> None:
    """
    Calls Qt's 'void QTableWidgetItem::setBackground(const QBrush &brush)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtablewidgetitem.html#setBackground

    Parameters
    ----------

    brush : QBrush
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own.
    """
    #  void QTableWidgetItem::setBackground(const QBrush &brush)
    self.uglySide.call(
        'ritual_ZN16QTableWidgetItem13setBackgroundERK6QBrush',
        self._valueOf(brush),
    )

  @overload(QBrush)
  def setForeground(self, brush: QBrush) -> None:
    """
    Calls Qt's 'void QTableWidgetItem::setForeground(const QBrush &brush)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtablewidgetitem.html#setForeground

    Parameters
    ----------

    brush : QBrush
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own.
    """
    #  void QTableWidgetItem::setForeground(const QBrush &brush)
    self.uglySide.call(
        'ritual_ZN16QTableWidgetItem13setForegroundERK6QBrush',
        self._valueOf(brush),
    )

  @overload(Qt.CheckState)
  def setCheckState(self, state: Qt.CheckState) -> None:
    """
    Calls Qt's 'void QTableWidgetItem::setCheckState(Qt::CheckState state)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtablewidgetitem.html#setCheckState

    Parameters
    ----------

    state : Qt.CheckState
      Passed on as its number.
    """
    #  void QTableWidgetItem::setCheckState(Qt::CheckState state)
    self.uglySide.call(
        'ritual_ZN16QTableWidgetItem13setCheckStateEN2Qt10CheckStateE',
        state.value,
    )

  @overload(QSize)
  def setSizeHint(self, size: QSize) -> None:
    """
    Calls Qt's 'void QTableWidgetItem::setSizeHint(const QSize &size)'.

    Qt's own words: https://doc.qt.io/qt-6/qtablewidgetitem.html#setSizeHint

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  void QTableWidgetItem::setSizeHint(const QSize &size)
    self.uglySide.call(
        'ritual_ZN16QTableWidgetItem11setSizeHintERK5QSize',
        self._valueOf(size),
    )

  @overload(Qt.ItemDataRole, QVariant)
  def setData(self, role: Qt.ItemDataRole, value: QVariant) -> None:
    """
    Calls Qt's 'void QTableWidgetItem::setData(int role, const QVariant
    &value)' with a role Qt names, as 'item.setData(Qt.ToolTipRole,
    value)'. Written by hand on 2026-12-07: Qt declares an 'int' where its
    callers pass a member of 'Qt::ItemDataRole', and C++ makes the number
    of the member unasked.

    Qt's own words: https://doc.qt.io/qt-6/qtablewidgetitem.html#setData

    Parameters
    ----------

    role : Qt.ItemDataRole
      Passed on as its number, through the form taking the number, which
      refuses a number out of the range of Qt's 'int'.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QTableWidgetItem::setData(int role, const QVariant &value)
    QTableWidgetItem.setData(self, role.value, value)

  @overload(int, QVariant)
  def setData(self, role: int, value: QVariant) -> None:
    """
    Calls Qt's 'void QTableWidgetItem::setData(int role, const QVariant
    &value)' with a role given by its number, as a role of a program's own,
    'Qt.UserRole + 1'.

    Qt's own words: https://doc.qt.io/qt-6/qtablewidgetitem.html#setData

    Parameters
    ----------

    role : int
      Passed on as it is, a number of 32 bits with a sign.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    Raises
    ------

    OverflowError
      'role' is out of the range of Qt's 'int', -2 ** 31 to 2 ** 31 - 1:
      it is refused, not cut to another role.
    """
    if not -2 ** 31 <= role < 2 ** 31:
      infoSpec = """Qt's 'QTableWidgetItem::setData' takes a role in an
      'int', from %d to %d, not %d."""
      info = infoSpec % (-2 ** 31, 2 ** 31 - 1, role)
      raise OverflowError(' '.join(info.split()))
    #  void QTableWidgetItem::setData(int role, const QVariant &value)
    ritual = 'ritual_ZN16QTableWidgetItem7setDataEiRK8QVariant'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QTableWidgetItem7setDataEiRK8QVariant'
    self.uglySide.call(ritual, role, self._valueOf(value))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTableWidgetItem:
    """
    Gives a new QTableWidgetItem made by Qt's copy constructor: a C++
    QTableWidgetItem of its own, which Python owns, holding what this one
    holds.
    """
    return QTableWidgetItem(self)

  def __deepcopy__(self, memo: dict) -> QTableWidgetItem:
    """As '__copy__': C++ copies a QTableWidgetItem whole."""
    return QTableWidgetItem(self)

  @overload(THIS)
  def __lt__(self, other: QTableWidgetItem) -> bool:
    """
    Calls Qt's 'bool QTableWidgetItem::operator<(const QTableWidgetItem
    &other) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtablewidgetitem.html#operator<

    Parameters
    ----------

    other : QTableWidgetItem
      Passed on as a value: Qt reads the C++ QTableWidgetItem, which stays
      Python's own.
    """
    #  bool QTableWidgetItem::operator<(const QTableWidgetItem &other) const
    return self.uglySide.call(
        'ritual_ZNK16QTableWidgetItemltERKS_', self._valueOf(other),
    )

  @overload.fallback
  def __lt__(self, *args: object) -> object:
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
  @overload(int)
  def __init__(self, type: int = 0) -> None:
    """
    Notes what was given, for Qt's 'QTableWidgetItem::QTableWidgetItem(int
    type)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtablewidgetitem.html#QTableWidgetItem

    Parameters
    ----------

    type : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  QTableWidgetItem::QTableWidgetItem(int type)
    self._noteCreation(QTableWidgetItem, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN16QTableWidgetItemC1Ei', type,
    ))

  @overload(str)
  @overload(str, int)
  def __init__(self, text: str, type: int = 0) -> None:
    """
    Notes what was given, for Qt's 'QTableWidgetItem::QTableWidgetItem(const
    QString &text, int type)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtablewidgetitem.html#QTableWidgetItem

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.

    type : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  QTableWidgetItem::QTableWidgetItem(const QString &text, int type)
    self._noteCreation(QTableWidgetItem, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN16QTableWidgetItemC1ERK7QStringi', text, type,
    ))

  @overload(QIcon, str)
  @overload(QIcon, str, int)
  def __init__(self, icon: QIcon, text: str, type: int = 0) -> None:
    """
    Notes what was given, for Qt's 'QTableWidgetItem::QTableWidgetItem(const
    QIcon &icon, const QString &text, int type)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtablewidgetitem.html#QTableWidgetItem

    Parameters
    ----------

    icon : QIcon
      Passed on as a value: Qt reads the C++ QIcon, which stays Python's own.

    text : str
      Passed on as it is: a QString is made of it for the call.

    type : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  QTableWidgetItem::QTableWidgetItem(const QIcon &icon, const QString
    #      &text, int type)
    self._noteCreation(QTableWidgetItem, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN16QTableWidgetItemC1ERK5QIconRK7QStringi',
        self._valueOf(icon), text, type,
    ))

  @overload(THIS)
  def __init__(self, other: QTableWidgetItem) -> None:
    """
    Notes what was given, for Qt's 'QTableWidgetItem::QTableWidgetItem(const
    QTableWidgetItem &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtablewidgetitem.html#QTableWidgetItem

    Parameters
    ----------

    other : QTableWidgetItem
      Passed on as a value: Qt reads the C++ QTableWidgetItem, which stays
      Python's own.
    """
    #  QTableWidgetItem::QTableWidgetItem(const QTableWidgetItem &other)
    self._noteCreation(QTableWidgetItem, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN16QTableWidgetItemC1ERKS_',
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

  @overload(QDataStream)
  def read(self, in_: QDataStream) -> None:
    """
    Calls Qt's 'void QTableWidgetItem::read(QDataStream &in)'.

    Qt's own words: https://doc.qt.io/qt-6/qtablewidgetitem.html#read

    Parameters
    ----------

    in_ : QDataStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QTableWidgetItem::read(QDataStream &in)
    ritual = 'ritual_ZN16QTableWidgetItem4readER11QDataStream'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QTableWidgetItem4readER11QDataStream'
    self.uglySide.call(ritual, self._addressOf(in_))

  @overload(QDataStream)
  def write(self, out: QDataStream) -> None:
    """
    Calls Qt's 'void QTableWidgetItem::write(QDataStream &out) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtablewidgetitem.html#write

    Parameters
    ----------

    out : QDataStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QTableWidgetItem::write(QDataStream &out) const
    ritual = 'ritual_ZNK16QTableWidgetItem5writeER11QDataStream'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QTableWidgetItem5writeER11QDataStream'
    self.uglySide.call(ritual, self._addressOf(out))


#  Qt's 'QList<QTableWidgetItem *>': the list of QTableWidgetItem, which
#  'QList[QTableWidgetItem]' gives. It is made here, so that there is one as
#  soon as there can be a QTableWidgetItem.
QList.createSpecialization(
    QTableWidgetItem, 'address',
    make='ritual_list_make_QTableWidgetItem_ptr',
    add='ritual_list_add_QTableWidgetItem_ptr',
    size='ritual_list_size_QTableWidgetItem_ptr',
    at='ritual_list_at_QTableWidgetItem_ptr',
    drop='ritual_list_drop_QTableWidgetItem_ptr',
)
