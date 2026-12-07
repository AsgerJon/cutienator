"""
QListWidgetItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/qlistwidget.h, Qt 6.12.0. Changes made here are lost, save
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
from ..QtCore import Qt, QHash, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QDataStream, QSize, QVariant
  from ..QtGui import QBrush, QFont, QIcon
  from . import QListModel, QListWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QBrush = WAIT['QBrush']
  QDataStream = WAIT['QDataStream']
  QFont = WAIT['QFont']
  QIcon = WAIT['QIcon']
  QListWidget = WAIT['QListWidget']
  QSize = WAIT['QSize']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QListWidgetItem(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QListWidgetItem: a plain Python object standing in
  front of one C++ QListWidgetItem.

  C++ hands a QListWidgetItem around as a copy, so every C++ QListWidgetItem
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QListWidgetItem that has a ritual and that Python
  can call so far, 37 names in all: 'clone', 'listWidget', 'setSelected',
  'isSelected', 'setHidden', 'isHidden', 'flags', 'setFlags', 'text',
  'setText', 'icon', 'setIcon', 'statusTip', 'setStatusTip', 'toolTip',
  'setToolTip', 'whatsThis', 'setWhatsThis', 'font', 'setFont',
  'textAlignment', 'setTextAlignment', 'background', 'setBackground',
  'foreground', 'setForeground', 'checkState', 'setCheckState', 'sizeHint',
  'setSizeHint', 'data', 'setData', '__lt__', 'read', 'write', 'type',
  'listModel'. It can be made from Python, in 4 ways; see '__init__'. The
  data members of Qt's QListWidgetItem that Python can read are attributes, 4
  in all: 'rtti', 'view', 'd', 'itemFlags'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QListWidgetItem::~QListWidgetItem()': the destructor: Python
    removes its C++ QListWidgetItem by it, and has no other use for it.
  - Qt's 'void QListWidgetItem::setTextAlignment(Qt::Alignment alignment)':
    takes in Python what 'void
    QListWidgetItem::setTextAlignment(Qt::AlignmentFlag alignment)' takes.
  - Qt's 'QListWidgetItem &QListWidgetItem::operator=(const QListWidgetItem
    &other)': assignment: Python binds a name and has no operator for it.

  What to expect
  --------------

  - The C++ QListWidgetItem is created at the first use, not by
    'QListWidgetItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QListWidgetItem back gives a copy the ritual made for
    Python, in a new cute QListWidgetItem.
  - Where Qt declares 'int role', 'data' and 'setData' take a member of
    'Qt.ItemDataRole', as 'item.data(Qt.ToolTipRole)', and a whole number,
    as a role of a program's own, 'Qt.UserRole + 1': written by hand on
    2026-12-07. 'setTextAlignment' takes a value of 'Qt.AlignmentFlag' by
    Qt's own 'setTextAlignment(Qt::AlignmentFlag)', and a join with members
    of other enums, 'CuteJoin', by 'setTextAlignment(int)', as C++ does.
    A number out of the range of Qt's 'int' raises 'OverflowError'.
  """

  #  The enums Qt writes inside QListWidgetItem, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class ItemType(CuteNum):
    """
    The enum 'QListWidgetItem::ItemType' of Qt, with the 2 names Qt gives in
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
  __qt_class__ = 'QListWidgetItem'

  #  A C++ QListWidgetItem Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QListWidgetItem'

  #  The functions Qt calls itself that QListWidgetItem is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'clone': (
          ('_ZNK15QListWidgetItem5cloneEv',
           ('address', 'address', 'QtWidgets:QListWidgetItem'),
           ()),
      ),
      'data': (
          ('_ZNK15QListWidgetItem4dataEi',
           ('address', 'value', 'QtCore:QVariant'),
           (
               ('int', 'number', ''),
           )),
      ),
      'setData': (
          ('_ZN15QListWidgetItem7setDataEiRK8QVariant',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
               ('address', 'value', 'QtCore:QVariant'),
           )),
      ),
      'read': (
          ('_ZN15QListWidgetItem4readER11QDataStream',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QDataStream'),
           )),
      ),
      'write': (
          ('_ZNK15QListWidgetItem5writeER11QDataStream',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QDataStream'),
           )),
      ),
  }

  #  Qt's '~QListWidgetItem()'. Naming it makes this a value class: Python
  #  owns every C++ QListWidgetItem behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QListWidgetItemD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QListWidgetItem, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  rtti = Field()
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
    Reads Qt's data member 'int QListWidgetItem::rtti'.
    """
    #  reads the data member int QListWidgetItem::rtti
    return self.uglySide.call('ritual_get_15QListWidgetItem4rtti')

  @view.GET
  def _getView(self) -> Optional[QListWidget]:
    """
    Reads Qt's data member 'QListWidget * QListWidgetItem::view'.
    """
    #  reads the data member QListWidget * QListWidgetItem::view
    address = self.uglySide.call('ritual_get_15QListWidgetItem4view')
    from . import QListWidget
    return QListWidget._cuteAt(address)

  @d.GET
  def _getD(self) -> Optional[QListWidgetItemPrivate]:
    """
    Reads Qt's data member 'QListWidgetItemPrivate * QListWidgetItem::d'.
    """
    #  reads the data member QListWidgetItemPrivate * QListWidgetItem::d
    address = self.uglySide.call('ritual_get_15QListWidgetItem1d')
    from . import QListWidgetItemPrivate
    return QListWidgetItemPrivate._cuteAt(address)

  @itemFlags.GET
  def _getItemFlags(self) -> Qt.ItemFlags:
    """
    Reads Qt's data member 'Qt::ItemFlags QListWidgetItem::itemFlags'.
    """
    #  reads the data member Qt::ItemFlags QListWidgetItem::itemFlags
    return Qt.ItemFlags(self.uglySide.call(
        'ritual_get_15QListWidgetItem9itemFlags',
    ))

  def clone(self) -> Optional[QListWidgetItem]:
    """
    Calls Qt's 'QListWidgetItem *QListWidgetItem::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlistwidgetitem.html#clone

    Returns
    -------

    Optional[QListWidgetItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QListWidgetItem *QListWidgetItem::clone() const
    ritual = 'ritual_ZNK15QListWidgetItem5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK15QListWidgetItem5cloneEv'
    address = self.uglySide.call(ritual)
    return QListWidgetItem._cuteAt(address)

  def listWidget(self) -> Optional[QListWidget]:
    """
    Calls Qt's 'QListWidget *QListWidgetItem::listWidget() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlistwidgetitem.html#listWidget

    Returns
    -------

    Optional[QListWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QListWidget *QListWidgetItem::listWidget() const
    address = self.uglySide.call('ritual_ZNK15QListWidgetItem10listWidgetEv')
    from . import QListWidget
    return QListWidget._cuteAt(address)

  def isSelected(self) -> bool:
    """
    Calls Qt's 'bool QListWidgetItem::isSelected() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlistwidgetitem.html#isSelected
    """
    #  bool QListWidgetItem::isSelected() const
    return self.uglySide.call('ritual_ZNK15QListWidgetItem10isSelectedEv')

  def isHidden(self) -> bool:
    """
    Calls Qt's 'bool QListWidgetItem::isHidden() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlistwidgetitem.html#isHidden
    """
    #  bool QListWidgetItem::isHidden() const
    return self.uglySide.call('ritual_ZNK15QListWidgetItem8isHiddenEv')

  def flags(self) -> Qt.ItemFlags:
    """
    Calls Qt's 'Qt::ItemFlags QListWidgetItem::flags() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlistwidgetitem.html#flags

    Returns
    -------

    Qt.ItemFlags
      The value standing for the combination Qt gave back.
    """
    #  Qt::ItemFlags QListWidgetItem::flags() const
    return Qt.ItemFlags(self.uglySide.call(
        'ritual_ZNK15QListWidgetItem5flagsEv',
    ))

  def text(self) -> str:
    """
    Calls Qt's 'QString QListWidgetItem::text() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlistwidgetitem.html#text

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QListWidgetItem::text() const
    return self.uglySide.call('ritual_ZNK15QListWidgetItem4textEv')

  def icon(self) -> QIcon:
    """
    Calls Qt's 'QIcon QListWidgetItem::icon() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlistwidgetitem.html#icon

    Returns
    -------

    QIcon
      A new cute QIcon around the copy Qt gave back. Python owns it.
    """
    #  QIcon QListWidgetItem::icon() const
    address = self.uglySide.call('ritual_ZNK15QListWidgetItem4iconEv')
    from ..QtGui import QIcon
    return QIcon._cuteOwning(address)

  def statusTip(self) -> str:
    """
    Calls Qt's 'QString QListWidgetItem::statusTip() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlistwidgetitem.html#statusTip

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QListWidgetItem::statusTip() const
    return self.uglySide.call('ritual_ZNK15QListWidgetItem9statusTipEv')

  def toolTip(self) -> str:
    """
    Calls Qt's 'QString QListWidgetItem::toolTip() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlistwidgetitem.html#toolTip

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QListWidgetItem::toolTip() const
    return self.uglySide.call('ritual_ZNK15QListWidgetItem7toolTipEv')

  def whatsThis(self) -> str:
    """
    Calls Qt's 'QString QListWidgetItem::whatsThis() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlistwidgetitem.html#whatsThis

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QListWidgetItem::whatsThis() const
    return self.uglySide.call('ritual_ZNK15QListWidgetItem9whatsThisEv')

  def font(self) -> QFont:
    """
    Calls Qt's 'QFont QListWidgetItem::font() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlistwidgetitem.html#font

    Returns
    -------

    QFont
      A new cute QFont around the copy Qt gave back. Python owns it.
    """
    #  QFont QListWidgetItem::font() const
    address = self.uglySide.call('ritual_ZNK15QListWidgetItem4fontEv')
    from ..QtGui import QFont
    return QFont._cuteOwning(address)

  def textAlignment(self) -> int:
    """
    Calls Qt's 'int QListWidgetItem::textAlignment() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlistwidgetitem.html#textAlignment
    """
    #  int QListWidgetItem::textAlignment() const
    return self.uglySide.call('ritual_ZNK15QListWidgetItem13textAlignmentEv')

  def background(self) -> QBrush:
    """
    Calls Qt's 'QBrush QListWidgetItem::background() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlistwidgetitem.html#background

    Returns
    -------

    QBrush
      A new cute QBrush around the copy Qt gave back. Python owns it.
    """
    #  QBrush QListWidgetItem::background() const
    address = self.uglySide.call('ritual_ZNK15QListWidgetItem10backgroundEv')
    from ..QtGui import QBrush
    return QBrush._cuteOwning(address)

  def foreground(self) -> QBrush:
    """
    Calls Qt's 'QBrush QListWidgetItem::foreground() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlistwidgetitem.html#foreground

    Returns
    -------

    QBrush
      A new cute QBrush around the copy Qt gave back. Python owns it.
    """
    #  QBrush QListWidgetItem::foreground() const
    address = self.uglySide.call('ritual_ZNK15QListWidgetItem10foregroundEv')
    from ..QtGui import QBrush
    return QBrush._cuteOwning(address)

  def checkState(self) -> Qt.CheckState:
    """
    Calls Qt's 'Qt::CheckState QListWidgetItem::checkState() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlistwidgetitem.html#checkState

    Returns
    -------

    Qt.CheckState
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.CheckState(number)'
      gives.
    """
    #  Qt::CheckState QListWidgetItem::checkState() const
    return Qt.CheckState(self.uglySide.call(
        'ritual_ZNK15QListWidgetItem10checkStateEv',
    ))

  def sizeHint(self) -> QSize:
    """
    Calls Qt's 'QSize QListWidgetItem::sizeHint() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlistwidgetitem.html#sizeHint

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QListWidgetItem::sizeHint() const
    address = self.uglySide.call('ritual_ZNK15QListWidgetItem8sizeHintEv')
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  @overload(Qt.ItemDataRole)
  def data(self, role: Qt.ItemDataRole) -> QVariant:
    """
    Calls Qt's 'QVariant QListWidgetItem::data(int role) const' with a role
    Qt names, as 'item.data(Qt.ToolTipRole)'. Written by hand on
    2026-12-07: Qt declares an 'int' where its callers pass a member of
    'Qt::ItemDataRole', and C++ makes the number of the member unasked.

    Qt's own words: https://doc.qt.io/qt-6/qlistwidgetitem.html#data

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
    #  QVariant QListWidgetItem::data(int role) const
    return QListWidgetItem.data(self, role.value)

  @overload(int)
  def data(self, role: int) -> QVariant:
    """
    Calls Qt's 'QVariant QListWidgetItem::data(int role) const' with a role
    given by its number, as a role of a program's own, 'Qt.UserRole + 1'.

    Qt's own words: https://doc.qt.io/qt-6/qlistwidgetitem.html#data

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
      infoSpec = """Qt's 'QListWidgetItem::data' takes a role in an 'int',
      from %d to %d, not %d."""
      info = infoSpec % (-2 ** 31, 2 ** 31 - 1, role)
      raise OverflowError(' '.join(info.split()))
    #  QVariant QListWidgetItem::data(int role) const
    ritual = 'ritual_ZNK15QListWidgetItem4dataEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK15QListWidgetItem4dataEi'
    address = self.uglySide.call(ritual, role)
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  def type(self) -> int:
    """
    Calls Qt's 'int QListWidgetItem::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlistwidgetitem.html#type
    """
    #  int QListWidgetItem::type() const
    return self.uglySide.call('ritual_ZNK15QListWidgetItem4typeEv')

  def listModel(self) -> Optional[QListModel]:
    """
    Calls Qt's 'QListModel *QListWidgetItem::listModel() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlistwidgetitem.html#listModel

    Returns
    -------

    Optional[QListModel]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QListModel *QListWidgetItem::listModel() const
    address = self.uglySide.call('ritual_ZNK15QListWidgetItem9listModelEv')
    from . import QListModel
    return QListModel._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rtti.SET
  def _setRtti(self, value: int) -> None:
    """
    Writes Qt's data member 'int QListWidgetItem::rtti'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('rtti', value, int)
    #  writes the data member int QListWidgetItem::rtti
    self.uglySide.call('ritual_set_15QListWidgetItem4rtti', value)

  @view.SET
  def _setView(self, value: QListWidget) -> None:
    """
    Writes Qt's data member 'QListWidget * QListWidgetItem::view'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QListWidget
    if not isinstance(value, (QListWidget, NoneType)):
      raise TypeException('view', value, QListWidget, NoneType)
    #  writes the data member QListWidget * QListWidgetItem::view
    self.uglySide.call(
        'ritual_set_15QListWidgetItem4view', self._addressOf(value),
    )

  @d.SET
  def _setD(self, value: QListWidgetItemPrivate) -> None:
    """
    Writes Qt's data member 'QListWidgetItemPrivate * QListWidgetItem::d'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QListWidgetItemPrivate
    if not isinstance(value, (QListWidgetItemPrivate, NoneType)):
      raise TypeException('d', value, QListWidgetItemPrivate, NoneType)
    #  writes the data member QListWidgetItemPrivate * QListWidgetItem::d
    self.uglySide.call(
        'ritual_set_15QListWidgetItem1d', self._addressOf(value),
    )

  @itemFlags.SET
  def _setItemFlags(self, value: Qt.ItemFlags) -> None:
    """
    Writes Qt's data member 'Qt::ItemFlags QListWidgetItem::itemFlags'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.ItemFlags):
      raise TypeException('itemFlags', value, Qt.ItemFlags)
    #  writes the data member Qt::ItemFlags QListWidgetItem::itemFlags
    self.uglySide.call('ritual_set_15QListWidgetItem9itemFlags', value.value)

  @overload(bool)
  def setSelected(self, select: bool) -> None:
    """
    Calls Qt's 'void QListWidgetItem::setSelected(bool select)'.

    Qt's own words: https://doc.qt.io/qt-6/qlistwidgetitem.html#setSelected

    Parameters
    ----------

    select : bool
      Passed on as it is.
    """
    #  void QListWidgetItem::setSelected(bool select)
    self.uglySide.call('ritual_ZN15QListWidgetItem11setSelectedEb', select)

  @overload(bool)
  def setHidden(self, hide: bool) -> None:
    """
    Calls Qt's 'void QListWidgetItem::setHidden(bool hide)'.

    Qt's own words: https://doc.qt.io/qt-6/qlistwidgetitem.html#setHidden

    Parameters
    ----------

    hide : bool
      Passed on as it is.
    """
    #  void QListWidgetItem::setHidden(bool hide)
    self.uglySide.call('ritual_ZN15QListWidgetItem9setHiddenEb', hide)

  @overload(Qt.ItemFlags)
  def setFlags(self, flags: Qt.ItemFlags) -> None:
    """
    Calls Qt's 'void QListWidgetItem::setFlags(Qt::ItemFlags flags)'.

    Qt's own words: https://doc.qt.io/qt-6/qlistwidgetitem.html#setFlags

    Parameters
    ----------

    flags : Qt.ItemFlags
      Passed on as its number.
    """
    #  void QListWidgetItem::setFlags(Qt::ItemFlags flags)
    self.uglySide.call(
        'ritual_ZN15QListWidgetItem8setFlagsE6QFlagsIN2Qt8ItemFlagEE',
        flags.value,
    )

  @overload(str)
  def setText(self, text: str) -> None:
    """
    Calls Qt's 'void QListWidgetItem::setText(const QString &text)'.

    Qt's own words: https://doc.qt.io/qt-6/qlistwidgetitem.html#setText

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QListWidgetItem::setText(const QString &text)
    self.uglySide.call('ritual_ZN15QListWidgetItem7setTextERK7QString', text)

  @overload(QIcon)
  def setIcon(self, icon: QIcon) -> None:
    """
    Calls Qt's 'void QListWidgetItem::setIcon(const QIcon &icon)'.

    Qt's own words: https://doc.qt.io/qt-6/qlistwidgetitem.html#setIcon

    Parameters
    ----------

    icon : QIcon
      Passed on as a value: Qt reads the C++ QIcon, which stays Python's own.
    """
    #  void QListWidgetItem::setIcon(const QIcon &icon)
    self.uglySide.call(
        'ritual_ZN15QListWidgetItem7setIconERK5QIcon', self._valueOf(icon),
    )

  @overload(str)
  def setStatusTip(self, statusTip: str) -> None:
    """
    Calls Qt's 'void QListWidgetItem::setStatusTip(const QString
    &statusTip)'.

    Qt's own words: https://doc.qt.io/qt-6/qlistwidgetitem.html#setStatusTip

    Parameters
    ----------

    statusTip : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QListWidgetItem::setStatusTip(const QString &statusTip)
    self.uglySide.call(
        'ritual_ZN15QListWidgetItem12setStatusTipERK7QString', statusTip,
    )

  @overload(str)
  def setToolTip(self, toolTip: str) -> None:
    """
    Calls Qt's 'void QListWidgetItem::setToolTip(const QString &toolTip)'.

    Qt's own words: https://doc.qt.io/qt-6/qlistwidgetitem.html#setToolTip

    Parameters
    ----------

    toolTip : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QListWidgetItem::setToolTip(const QString &toolTip)
    self.uglySide.call(
        'ritual_ZN15QListWidgetItem10setToolTipERK7QString', toolTip,
    )

  @overload(str)
  def setWhatsThis(self, whatsThis: str) -> None:
    """
    Calls Qt's 'void QListWidgetItem::setWhatsThis(const QString
    &whatsThis)'.

    Qt's own words: https://doc.qt.io/qt-6/qlistwidgetitem.html#setWhatsThis

    Parameters
    ----------

    whatsThis : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QListWidgetItem::setWhatsThis(const QString &whatsThis)
    self.uglySide.call(
        'ritual_ZN15QListWidgetItem12setWhatsThisERK7QString', whatsThis,
    )

  @overload(QFont)
  def setFont(self, font: QFont) -> None:
    """
    Calls Qt's 'void QListWidgetItem::setFont(const QFont &font)'.

    Qt's own words: https://doc.qt.io/qt-6/qlistwidgetitem.html#setFont

    Parameters
    ----------

    font : QFont
      Passed on as a value: Qt reads the C++ QFont, which stays Python's own.
    """
    #  void QListWidgetItem::setFont(const QFont &font)
    self.uglySide.call(
        'ritual_ZN15QListWidgetItem7setFontERK5QFont', self._valueOf(font),
    )

  @overload(int)
  def setTextAlignment(self, alignment: int) -> None:
    """
    Calls Qt's 'void QListWidgetItem::setTextAlignment(int alignment)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistwidgetitem.html#setTextAlignment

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
      infoSpec = """Qt's 'QListWidgetItem::setTextAlignment' takes flags in
      an 'int', from %d to %d, not %d."""
      info = infoSpec % (-2 ** 31, 2 ** 31 - 1, alignment)
      raise OverflowError(' '.join(info.split()))
    #  void QListWidgetItem::setTextAlignment(int alignment)
    self.uglySide.call(
        'ritual_ZN15QListWidgetItem16setTextAlignmentEi', alignment,
    )

  @overload(Qt.AlignmentFlag)
  def setTextAlignment(self, alignment: Qt.AlignmentFlag) -> None:
    """
    Calls Qt's 'void QListWidgetItem::setTextAlignment(Qt::AlignmentFlag
    alignment)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistwidgetitem.html#setTextAlignment

    Parameters
    ----------

    alignment : Qt.AlignmentFlag
      Passed on as its number.
    """
    #  void QListWidgetItem::setTextAlignment(Qt::AlignmentFlag alignment)
    self.uglySide.call(
        'ritual_ZN15QListWidgetItem16setTextAlignmentEN2Qt13AlignmentFlagE',
        alignment.value,
    )

  @overload(QBrush)
  def setBackground(self, brush: QBrush) -> None:
    """
    Calls Qt's 'void QListWidgetItem::setBackground(const QBrush &brush)'.

    Qt's own words: https://doc.qt.io/qt-6/qlistwidgetitem.html#setBackground

    Parameters
    ----------

    brush : QBrush
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own.
    """
    #  void QListWidgetItem::setBackground(const QBrush &brush)
    self.uglySide.call(
        'ritual_ZN15QListWidgetItem13setBackgroundERK6QBrush',
        self._valueOf(brush),
    )

  @overload(QBrush)
  def setForeground(self, brush: QBrush) -> None:
    """
    Calls Qt's 'void QListWidgetItem::setForeground(const QBrush &brush)'.

    Qt's own words: https://doc.qt.io/qt-6/qlistwidgetitem.html#setForeground

    Parameters
    ----------

    brush : QBrush
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own.
    """
    #  void QListWidgetItem::setForeground(const QBrush &brush)
    self.uglySide.call(
        'ritual_ZN15QListWidgetItem13setForegroundERK6QBrush',
        self._valueOf(brush),
    )

  @overload(Qt.CheckState)
  def setCheckState(self, state: Qt.CheckState) -> None:
    """
    Calls Qt's 'void QListWidgetItem::setCheckState(Qt::CheckState state)'.

    Qt's own words: https://doc.qt.io/qt-6/qlistwidgetitem.html#setCheckState

    Parameters
    ----------

    state : Qt.CheckState
      Passed on as its number.
    """
    #  void QListWidgetItem::setCheckState(Qt::CheckState state)
    self.uglySide.call(
        'ritual_ZN15QListWidgetItem13setCheckStateEN2Qt10CheckStateE',
        state.value,
    )

  @overload(QSize)
  def setSizeHint(self, size: QSize) -> None:
    """
    Calls Qt's 'void QListWidgetItem::setSizeHint(const QSize &size)'.

    Qt's own words: https://doc.qt.io/qt-6/qlistwidgetitem.html#setSizeHint

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  void QListWidgetItem::setSizeHint(const QSize &size)
    self.uglySide.call(
        'ritual_ZN15QListWidgetItem11setSizeHintERK5QSize',
        self._valueOf(size),
    )

  @overload(Qt.ItemDataRole, QVariant)
  def setData(self, role: Qt.ItemDataRole, value: QVariant) -> None:
    """
    Calls Qt's 'void QListWidgetItem::setData(int role, const QVariant
    &value)' with a role Qt names, as 'item.setData(Qt.ToolTipRole,
    value)'. Written by hand on 2026-12-07: Qt declares an 'int' where its
    callers pass a member of 'Qt::ItemDataRole', and C++ makes the number
    of the member unasked.

    Qt's own words: https://doc.qt.io/qt-6/qlistwidgetitem.html#setData

    Parameters
    ----------

    role : Qt.ItemDataRole
      Passed on as its number, through the form taking the number, which
      refuses a number out of the range of Qt's 'int'.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QListWidgetItem::setData(int role, const QVariant &value)
    QListWidgetItem.setData(self, role.value, value)

  @overload(int, QVariant)
  def setData(self, role: int, value: QVariant) -> None:
    """
    Calls Qt's 'void QListWidgetItem::setData(int role, const QVariant
    &value)' with a role given by its number, as a role of a program's own,
    'Qt.UserRole + 1'.

    Qt's own words: https://doc.qt.io/qt-6/qlistwidgetitem.html#setData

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
      infoSpec = """Qt's 'QListWidgetItem::setData' takes a role in an
      'int', from %d to %d, not %d."""
      info = infoSpec % (-2 ** 31, 2 ** 31 - 1, role)
      raise OverflowError(' '.join(info.split()))
    #  void QListWidgetItem::setData(int role, const QVariant &value)
    ritual = 'ritual_ZN15QListWidgetItem7setDataEiRK8QVariant'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN15QListWidgetItem7setDataEiRK8QVariant'
    self.uglySide.call(ritual, role, self._valueOf(value))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QListWidgetItem:
    """
    Gives a new QListWidgetItem made by Qt's copy constructor: a C++
    QListWidgetItem of its own, which Python owns, holding what this one
    holds.
    """
    return QListWidgetItem(self)

  def __deepcopy__(self, memo: dict) -> QListWidgetItem:
    """As '__copy__': C++ copies a QListWidgetItem whole."""
    return QListWidgetItem(self)

  @overload(THIS)
  def __lt__(self, other: QListWidgetItem) -> bool:
    """
    Calls Qt's 'bool QListWidgetItem::operator<(const QListWidgetItem &other)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qlistwidgetitem.html#operator<

    Parameters
    ----------

    other : QListWidgetItem
      Passed on as a value: Qt reads the C++ QListWidgetItem, which stays
      Python's own.
    """
    #  bool QListWidgetItem::operator<(const QListWidgetItem &other) const
    return self.uglySide.call(
        'ritual_ZNK15QListWidgetItemltERKS_', self._valueOf(other),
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
  @overload(QListWidget)
  @overload(NoneType)
  @overload(QListWidget, int)
  @overload(NoneType, int)
  def __init__(
      self,
      listview: Optional[QListWidget] = None,
      type: int = 0,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QListWidgetItem::QListWidgetItem(QListWidget *listview, int type)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistwidgetitem.html#QListWidgetItem

    Parameters
    ----------

    listview : Optional[QListWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    type : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  QListWidgetItem::QListWidgetItem(QListWidget *listview, int type)
    self._noteCreation(QListWidgetItem, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN15QListWidgetItemC1EP11QListWidgeti',
        self._addressOf(listview), type,
    ))

  @overload(str)
  @overload(str, QListWidget)
  @overload(str, NoneType)
  @overload(str, QListWidget, int)
  @overload(str, NoneType, int)
  def __init__(
      self,
      text: str,
      listview: Optional[QListWidget] = None,
      type: int = 0,
  ) -> None:
    """
    Notes what was given, for Qt's 'QListWidgetItem::QListWidgetItem(const
    QString &text, QListWidget *listview, int type)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistwidgetitem.html#QListWidgetItem

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.

    listview : Optional[QListWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    type : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  QListWidgetItem::QListWidgetItem(const QString &text, QListWidget
    #      *listview, int type)
    self._noteCreation(QListWidgetItem, lambda: Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN15QListWidgetItemC1ERK7QStringP11QListWidgeti',
        text, self._addressOf(listview), type,
    ))

  @overload(QIcon, str)
  @overload(QIcon, str, QListWidget)
  @overload(QIcon, str, NoneType)
  @overload(QIcon, str, QListWidget, int)
  @overload(QIcon, str, NoneType, int)
  def __init__(
      self,
      icon: QIcon,
      text: str,
      listview: Optional[QListWidget] = None,
      type: int = 0,
  ) -> None:
    """
    Notes what was given, for Qt's 'QListWidgetItem::QListWidgetItem(const
    QIcon &icon, const QString &text, QListWidget *listview, int type)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistwidgetitem.html#QListWidgetItem

    Parameters
    ----------

    icon : QIcon
      Passed on as a value: Qt reads the C++ QIcon, which stays Python's own.

    text : str
      Passed on as it is: a QString is made of it for the call.

    listview : Optional[QListWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    type : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  QListWidgetItem::QListWidgetItem(const QIcon &icon, const QString
    #      &text, QListWidget *listview, int type)
    self._noteCreation(QListWidgetItem, lambda: Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN15QListWidgetItemC1ERK5QIconRK7QStringP11QListWidgeti',
        self._valueOf(icon), text, self._addressOf(listview), type,
    ))

  @overload(THIS)
  def __init__(self, other: QListWidgetItem) -> None:
    """
    Notes what was given, for Qt's 'QListWidgetItem::QListWidgetItem(const
    QListWidgetItem &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistwidgetitem.html#QListWidgetItem

    Parameters
    ----------

    other : QListWidgetItem
      Passed on as a value: Qt reads the C++ QListWidgetItem, which stays
      Python's own.
    """
    #  QListWidgetItem::QListWidgetItem(const QListWidgetItem &other)
    self._noteCreation(QListWidgetItem, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN15QListWidgetItemC1ERKS_',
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
    Calls Qt's 'void QListWidgetItem::read(QDataStream &in)'.

    Qt's own words: https://doc.qt.io/qt-6/qlistwidgetitem.html#read

    Parameters
    ----------

    in_ : QDataStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QListWidgetItem::read(QDataStream &in)
    ritual = 'ritual_ZN15QListWidgetItem4readER11QDataStream'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN15QListWidgetItem4readER11QDataStream'
    self.uglySide.call(ritual, self._addressOf(in_))

  @overload(QDataStream)
  def write(self, out: QDataStream) -> None:
    """
    Calls Qt's 'void QListWidgetItem::write(QDataStream &out) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlistwidgetitem.html#write

    Parameters
    ----------

    out : QDataStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QListWidgetItem::write(QDataStream &out) const
    ritual = 'ritual_ZNK15QListWidgetItem5writeER11QDataStream'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK15QListWidgetItem5writeER11QDataStream'
    self.uglySide.call(ritual, self._addressOf(out))


#  Qt's 'QList<QListWidgetItem *>': the list of QListWidgetItem, which
#  'QList[QListWidgetItem]' gives. It is made here, so that there is one as
#  soon as there can be a QListWidgetItem.
QList.createSpecialization(
    QListWidgetItem, 'address',
    make='ritual_list_make_QListWidgetItem_ptr',
    add='ritual_list_add_QListWidgetItem_ptr',
    size='ritual_list_size_QListWidgetItem_ptr',
    at='ritual_list_at_QListWidgetItem_ptr',
    drop='ritual_list_drop_QListWidgetItem_ptr',
)


#  Qt's 'QHash<QString, QListWidgetItem *>', which 'QHash[str,
#  QListWidgetItem]' gives. It is completed here, in the file of the class
#  whose rituals it has.
QHash.createSpecialization(
    str, QListWidgetItem, 'address',
    make='ritual_map_make_QHash_QString_QListWidgetItem_ptr',
    put='ritual_map_put_QHash_QString_QListWidgetItem_ptr',
    size='ritual_map_size_QHash_QString_QListWidgetItem_ptr',
    key='ritual_map_key_QHash_QString_QListWidgetItem_ptr',
    value='ritual_map_value_QHash_QString_QListWidgetItem_ptr',
    has='ritual_map_has_QHash_QString_QListWidgetItem_ptr',
    get='ritual_map_get_QHash_QString_QListWidgetItem_ptr',
    drop='ritual_map_drop_QHash_QString_QListWidgetItem_ptr',
)


#  Qt's 'QHash<QListWidgetItem *, QString>', which 'QHash[QListWidgetItem,
#  str]' gives. It is completed here, in the file of the class whose rituals
#  it has.
QHash.createSpecialization(
    QListWidgetItem, str, 'text',
    keyCrossing='address',
    make='ritual_map_make_QHash_QListWidgetItem_ptr_QString',
    put='ritual_map_put_QHash_QListWidgetItem_ptr_QString',
    size='ritual_map_size_QHash_QListWidgetItem_ptr_QString',
    key='ritual_map_key_QHash_QListWidgetItem_ptr_QString',
    value='ritual_map_value_QHash_QListWidgetItem_ptr_QString',
    has='ritual_map_has_QHash_QListWidgetItem_ptr_QString',
    get='ritual_map_get_QHash_QListWidgetItem_ptr_QString',
    drop='ritual_map_drop_QHash_QListWidgetItem_ptr_QString',
)
