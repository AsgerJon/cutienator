"""
QListWidgetItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/qlistwidget.h, Qt 6.12.0. Changes made here are lost, save
#  'data', 'setData', 'setTextAlignment', written by hand on 2026-12-07, and
#  '__init__', '__doc__', written by hand on 2026-12-12, and 'clone', written
#  by hand on 2026-12-14, and '_startStanding', written by hand on
#  2026-12-23, and '__lt__', written by hand on 2026-12-23, and
#  '__holder_ritual__', written by hand on 2026-12-23, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList, QHash

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QDataStream, QSize, QVariant
  from ..QtGui import QBrush, QFont, QIcon
  from . import QListWidget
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
  can call so far, 36 names in all: 'clone', 'listWidget', 'setSelected',
  'isSelected', 'setHidden', 'isHidden', 'flags', 'setFlags', 'text',
  'setText', 'icon', 'setIcon', 'statusTip', 'setStatusTip', 'toolTip',
  'setToolTip', 'whatsThis', 'setWhatsThis', 'font', 'setFont',
  'textAlignment', 'setTextAlignment', 'background', 'setBackground',
  'foreground', 'setForeground', 'checkState', 'setCheckState', 'sizeHint',
  'setSizeHint', 'data', 'setData', '__lt__', 'read', 'write', 'type'. It can
  be made from Python, in 4 ways; see '__init__'.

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

  - The C++ QListWidgetItem is created by 'QListWidgetItem(...)' at once, as
    C++ creates it: Qt reads what it is handed as it is then.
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
  - An item made with a list that is not None is held by Qt from then on,
    which removes it with the list or by 'clear': Python never removes it,
    and dropping the cute item after Qt removed it does nothing. Any other
    item is Python's until Qt takes it. Written by hand on 2026-12-12.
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
      '__lt__': (
          ('_ZNK15QListWidgetItemltERKS_',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtWidgets:QListWidgetItem'),
           )),
      ),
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

  #  Qt's 'QListWidgetItem::listWidget()', which gives the QObject one is in;
  #  see 'CuteMixin._findHolderAt'. By hand on 2026-12-23 (the ledger's
  #  P234).
  __holder_ritual__ = (
      'QtWidgets',
      'ritual_ZNK15QListWidgetItem10listWidgetEv',
  )

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def clone(self) -> Optional[QListWidgetItem]:
    """
    Calls Qt's 'QListWidgetItem *QListWidgetItem::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlistwidgetitem.html#clone

    Returns
    -------

    Optional[QListWidgetItem]
      The cute object standing for the copy Qt made, which is Python's
      own, as Qt leaves it to the caller: it is removed when the cute
      object goes, unless it was handed to Qt before, as to a widget or a
      model, which then holds it. None when Qt gave back no object.
    """
    #  QListWidgetItem *QListWidgetItem::clone() const
    ritual = 'ritual_ZNK15QListWidgetItem5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK15QListWidgetItem5cloneEv'
    address = self.uglySide.call(ritual)
    #  Written by hand on 2026-12-14: Qt hands the copy to the caller,
    #  so it is Python's own until it is handed to Qt; see
    #  'Ugly.takeBack'.
    return self._takenOut(address, QListWidgetItem)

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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    ritual = 'ritual_ZNK15QListWidgetItemltERKS_'
    if self.uglySide.isOurs():
      #  Qt's own, and not the one of the program again (2026-12-23, P225).
      ritual = 'ritual_own_ZNK15QListWidgetItemltERKS_'
    return self.uglySide.call(ritual, self._valueOf(other))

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
    Calls Qt's 'QListWidgetItem::QListWidgetItem(QListWidget *listview, int
    type)' at once, as C++ does: Qt reads what it is handed as it is now.

    Written by hand on 2026-12-12: where 'listview' is not None, Qt's list
    holds the item from now on and removes it, with itself or by 'clear', so
    Python leaves the C++ item to Qt ('Ugly.disown') and never removes it:
    dropping the cute item after Qt removed it crashed the program. Where it
    is None, the item is Python's, as before.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistwidgetitem.html#QListWidgetItem

    Parameters
    ----------

    listview : Optional[QListWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. Qt goes on reading it, so the object made holds it for as long
      as it lives itself; the program may let go of it. May be left out, as
      in Qt: it is then None.

    type : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  QListWidgetItem::QListWidgetItem(QListWidget *listview, int type)
    self._noteCreation(QListWidgetItem, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN15QListWidgetItemC1EP11QListWidgeti',
        self._madeOnAddress(listview), type,
    ))
    self._getUglySide()
    if listview is not None:
      self.uglySide.disown()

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
    Calls Qt's 'QListWidgetItem::QListWidgetItem(const QString &text,
    QListWidget *listview, int type)' at once, as C++ does: Qt reads what it
    is handed as it is now.

    Written by hand on 2026-12-12: where 'listview' is not None, Qt's list
    holds the item from now on and removes it, with itself or by 'clear', so
    Python leaves the C++ item to Qt ('Ugly.disown') and never removes it:
    dropping the cute item after Qt removed it crashed the program. Where it
    is None, the item is Python's, as before.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistwidgetitem.html#QListWidgetItem

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.

    listview : Optional[QListWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. Qt goes on reading it, so the object made holds it for as long
      as it lives itself; the program may let go of it. May be left out, as
      in Qt: it is then None.

    type : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  QListWidgetItem::QListWidgetItem(const QString &text, QListWidget
    #      *listview, int type)
    self._noteCreation(QListWidgetItem, lambda: Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN15QListWidgetItemC1ERK7QStringP11QListWidgeti',
        text, self._madeOnAddress(listview), type,
    ))
    self._getUglySide()
    if listview is not None:
      self.uglySide.disown()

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
    Calls Qt's 'QListWidgetItem::QListWidgetItem(const QIcon &icon, const
    QString &text, QListWidget *listview, int type)' at once, as C++ does: Qt
    reads what it is handed as it is now.

    Written by hand on 2026-12-12: where 'listview' is not None, Qt's list
    holds the item from now on and removes it, with itself or by 'clear', so
    Python leaves the C++ item to Qt ('Ugly.disown') and never removes it:
    dropping the cute item after Qt removed it crashed the program. Where it
    is None, the item is Python's, as before.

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
      object. Qt goes on reading it, so the object made holds it for as long
      as it lives itself; the program may let go of it. May be left out, as
      in Qt: it is then None.

    type : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  QListWidgetItem::QListWidgetItem(const QIcon &icon, const QString
    #      &text, QListWidget *listview, int type)
    self._noteCreation(QListWidgetItem, lambda: Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN15QListWidgetItemC1ERK5QIconRK7QStringP11QListWidgeti',
        self._valueOf(icon), text, self._madeOnAddress(listview), type,
    ))
    self._getUglySide()
    if listview is not None:
      self.uglySide.disown()

  @overload(THIS)
  def __init__(self, other: QListWidgetItem) -> None:
    """
    Calls Qt's 'QListWidgetItem::QListWidgetItem(const QListWidgetItem
    &other)' at once, as C++ does: Qt reads what it is handed as it is now.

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
    self._getUglySide()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _startStanding(self) -> None:
    """
    What is to be done as a new cute object stands in front of an item Python
    did not make: C++ tells of its end from here on; see 'Ugly.haveTell'.
    Written by hand on 2026-12-23 (the ledger's P223).
    """
    self.uglySide.haveTell('QListWidgetItem')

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
