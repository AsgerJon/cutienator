"""
TestQStandardItem asks each function of QStandardItem what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, QModelIndex, QModelRoleDataSpan, QSize
from cutienator.QtCore import QVariant, Qt
from cutienator.QtGui import QBrush, QColor, QFont, QGuiApplication, QIcon
from cutienator.QtGui import QStandardItem

from tests.charon_test import CharonTest


class TestQStandardItem(CharonTest):
  """The functions of QStandardItem."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStandardItem(QIcon(), 'Hello World')
    self.other = QStandardItem()

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other = self.one, self.other
    #  QVariant QStandardItem::data(int role) const
    self.assertAnswer(
        other.data(Qt.ItemDataRole.RemoteObjectsCacheRole), QVariant())
    self.assertAnswer(one.data(2), QVariant('Hello World'))
    self.assertAnswer(other.data(3), QVariant())
    self.assertAnswer(one.data(), QVariant())

  def test_text(self) -> None:
    """What 'text' answers."""
    one, other = self.one, self.other
    #  QString QStandardItem::text() const
    self.assertAnswer(one.text(), 'Hello World')
    self.assertAnswer(other.text(), '')

  def test_icon(self) -> None:
    """What 'icon' answers."""
    one, other = self.one, self.other
    #  QIcon QStandardItem::icon() const
    given = one.icon()
    self.assertIs(type(given), QIcon)
    given = other.icon()
    self.assertIs(type(given), QIcon)

  def test_tool_tip(self) -> None:
    """What 'toolTip' answers."""
    one, other = self.one, self.other
    #  QString QStandardItem::toolTip() const
    self.assertAnswer(one.toolTip(), '')
    self.assertAnswer(other.toolTip(), '')

  def test_status_tip(self) -> None:
    """What 'statusTip' answers."""
    one, other = self.one, self.other
    #  QString QStandardItem::statusTip() const
    self.assertAnswer(one.statusTip(), '')
    self.assertAnswer(other.statusTip(), '')

  def test_whats_this(self) -> None:
    """What 'whatsThis' answers."""
    one, other = self.one, self.other
    #  QString QStandardItem::whatsThis() const
    self.assertAnswer(one.whatsThis(), '')
    self.assertAnswer(other.whatsThis(), '')

  def test_size_hint(self) -> None:
    """What 'sizeHint' answers."""
    one, other = self.one, self.other
    #  QSize QStandardItem::sizeHint() const
    self.assertAnswer(one.sizeHint(), QSize(-1, -1))
    self.assertAnswer(other.sizeHint(), QSize(-1, -1))

  def test_text_alignment(self) -> None:
    """What 'textAlignment' answers."""
    one, other = self.one, self.other
    #  Qt::Alignment QStandardItem::textAlignment() const
    self.assertAnswer(one.textAlignment(), Qt.Alignment(0))
    self.assertAnswer(other.textAlignment(), Qt.Alignment(0))

  def test_background(self) -> None:
    """What 'background' answers."""
    one, other = self.one, self.other
    #  QBrush QStandardItem::background() const
    self.assertAnswer(
        one.background(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(
        other.background(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))

  def test_foreground(self) -> None:
    """What 'foreground' answers."""
    one, other = self.one, self.other
    #  QBrush QStandardItem::foreground() const
    self.assertAnswer(
        one.foreground(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(
        other.foreground(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))

  def test_check_state(self) -> None:
    """What 'checkState' answers."""
    one, other = self.one, self.other
    #  Qt::CheckState QStandardItem::checkState() const
    self.assertAnswer(one.checkState(), Qt.CheckState.Unchecked)
    self.assertAnswer(other.checkState(), Qt.CheckState.Unchecked)

  def test_accessible_text(self) -> None:
    """What 'accessibleText' answers."""
    one, other = self.one, self.other
    #  QString QStandardItem::accessibleText() const
    self.assertAnswer(one.accessibleText(), '')
    self.assertAnswer(other.accessibleText(), '')

  def test_accessible_description(self) -> None:
    """What 'accessibleDescription' answers."""
    one, other = self.one, self.other
    #  QString QStandardItem::accessibleDescription() const
    self.assertAnswer(one.accessibleDescription(), '')
    self.assertAnswer(other.accessibleDescription(), '')

  def test_flags(self) -> None:
    """What 'flags' answers."""
    one, other = self.one, self.other
    #  Qt::ItemFlags QStandardItem::flags() const
    self.assertAnswer(
        one.flags(),
        Qt.ItemFlags.ItemIsSelectable |
        Qt.ItemFlags.ItemIsEditable |
        Qt.ItemFlags.ItemIsDragEnabled |
        Qt.ItemFlags.ItemIsDropEnabled |
        Qt.ItemFlags.ItemIsEnabled)
    self.assertAnswer(
        other.flags(),
        Qt.ItemFlags.ItemIsSelectable |
        Qt.ItemFlags.ItemIsEditable |
        Qt.ItemFlags.ItemIsDragEnabled |
        Qt.ItemFlags.ItemIsDropEnabled |
        Qt.ItemFlags.ItemIsEnabled)

  def test_is_enabled(self) -> None:
    """What 'isEnabled' answers."""
    one, other = self.one, self.other
    #  bool QStandardItem::isEnabled() const
    self.assertAnswer(one.isEnabled(), True)
    self.assertAnswer(other.isEnabled(), True)

  def test_is_editable(self) -> None:
    """What 'isEditable' answers."""
    one, other = self.one, self.other
    #  bool QStandardItem::isEditable() const
    self.assertAnswer(one.isEditable(), True)
    self.assertAnswer(other.isEditable(), True)

  def test_is_selectable(self) -> None:
    """What 'isSelectable' answers."""
    one, other = self.one, self.other
    #  bool QStandardItem::isSelectable() const
    self.assertAnswer(one.isSelectable(), True)
    self.assertAnswer(other.isSelectable(), True)

  def test_is_checkable(self) -> None:
    """What 'isCheckable' answers."""
    one, other = self.one, self.other
    #  bool QStandardItem::isCheckable() const
    self.assertAnswer(one.isCheckable(), False)
    self.assertAnswer(other.isCheckable(), False)

  def test_is_auto_tristate(self) -> None:
    """What 'isAutoTristate' answers."""
    one, other = self.one, self.other
    #  bool QStandardItem::isAutoTristate() const
    self.assertAnswer(one.isAutoTristate(), False)
    self.assertAnswer(other.isAutoTristate(), False)

  def test_is_user_tristate(self) -> None:
    """What 'isUserTristate' answers."""
    one, other = self.one, self.other
    #  bool QStandardItem::isUserTristate() const
    self.assertAnswer(one.isUserTristate(), False)
    self.assertAnswer(other.isUserTristate(), False)

  def test_is_drag_enabled(self) -> None:
    """What 'isDragEnabled' answers."""
    one, other = self.one, self.other
    #  bool QStandardItem::isDragEnabled() const
    self.assertAnswer(one.isDragEnabled(), True)
    self.assertAnswer(other.isDragEnabled(), True)

  def test_is_drop_enabled(self) -> None:
    """What 'isDropEnabled' answers."""
    one, other = self.one, self.other
    #  bool QStandardItem::isDropEnabled() const
    self.assertAnswer(one.isDropEnabled(), True)
    self.assertAnswer(other.isDropEnabled(), True)

  def test_parent(self) -> None:
    """What 'parent' answers."""
    one, other = self.one, self.other
    #  QStandardItem *QStandardItem::parent() const
    self.assertIsNone(one.parent())
    self.assertIsNone(other.parent())

  def test_row(self) -> None:
    """What 'row' answers."""
    one, other = self.one, self.other
    #  int QStandardItem::row() const
    self.assertAnswer(one.row(), -1)
    self.assertAnswer(other.row(), -1)

  def test_column(self) -> None:
    """What 'column' answers."""
    one, other = self.one, self.other
    #  int QStandardItem::column() const
    self.assertAnswer(one.column(), -1)
    self.assertAnswer(other.column(), -1)

  def test_index(self) -> None:
    """What 'index' answers."""
    one, other = self.one, self.other
    #  QModelIndex QStandardItem::index() const
    self.assertAnswer(one.index(), QModelIndex())
    self.assertAnswer(other.index(), QModelIndex())

  def test_model(self) -> None:
    """What 'model' answers."""
    one, other = self.one, self.other
    #  QStandardItemModel *QStandardItem::model() const
    self.assertIsNone(one.model())
    self.assertIsNone(other.model())

  def test_row_count(self) -> None:
    """What 'rowCount' answers."""
    one, other = self.one, self.other
    #  int QStandardItem::rowCount() const
    self.assertAnswer(one.rowCount(), 0)
    self.assertAnswer(other.rowCount(), 0)

  def test_column_count(self) -> None:
    """What 'columnCount' answers."""
    one, other = self.one, self.other
    #  int QStandardItem::columnCount() const
    self.assertAnswer(one.columnCount(), 0)
    self.assertAnswer(other.columnCount(), 0)

  def test_has_children(self) -> None:
    """What 'hasChildren' answers."""
    one, other = self.one, self.other
    #  bool QStandardItem::hasChildren() const
    self.assertAnswer(one.hasChildren(), False)
    self.assertAnswer(other.hasChildren(), False)

  def test_child(self) -> None:
    """What 'child' answers."""
    one, other = self.one, self.other
    #  QStandardItem *QStandardItem::child(int row, int column) const
    self.assertIsNone(one.child(2, 3))
    self.assertIsNone(other.child(3, 5))
    self.assertIsNone(one.child(2))

  def test_clone(self) -> None:
    """What 'clone' answers."""
    one, other = self.one, self.other
    #  QStandardItem *QStandardItem::clone() const
    self.assertIsNotNone(one.clone())
    self.assertIsNotNone(other.clone())

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  int QStandardItem::type() const
    self.assertAnswer(one.type(), 0)
    self.assertAnswer(other.type(), 0)

  def test_set_data(self) -> None:
    """What 'setData' answers."""
    one, other = self.one, self.other
    #  void QStandardItem::setData(const QVariant &value, int role)
    one.setData(QVariant(5), Qt.ItemDataRole.DecorationRole)
    other.setData(QVariant('12'), Qt.ItemDataRole.RemoteObjectsCacheRole)
    self.assertAnswer(
        other.flags(),
        Qt.ItemFlags.ItemIsDragEnabled | Qt.ItemFlags.ItemIsDropEnabled)
    self.assertAnswer(other.isEnabled(), False)
    self.assertAnswer(other.isEditable(), False)
    self.assertAnswer(other.isSelectable(), False)
    one.setData(QVariant(5), 2)
    self.assertAnswer(one.text(), '5')
    other.setData(QVariant('12'), 3)
    self.assertAnswer(other.toolTip(), '12')
    one.setData(QVariant(5))

  def test_set_text(self) -> None:
    """What 'setText' answers."""
    one, other = self.one, self.other
    #  void QStandardItem::setText(const QString &text)
    one.setText('Hello World')
    other.setText('abcdefgh')
    self.assertAnswer(other.text(), 'abcdefgh')

  def test_set_icon(self) -> None:
    """What 'setIcon' answers."""
    one, other = self.one, self.other
    #  void QStandardItem::setIcon(const QIcon &icon)
    one.setIcon(QIcon())
    other.setIcon(QIcon())

  def test_set_tool_tip(self) -> None:
    """What 'setToolTip' answers."""
    one, other = self.one, self.other
    #  void QStandardItem::setToolTip(const QString &toolTip)
    one.setToolTip('Hello World')
    self.assertAnswer(one.toolTip(), 'Hello World')
    other.setToolTip('abcdefgh')
    self.assertAnswer(other.toolTip(), 'abcdefgh')

  def test_set_status_tip(self) -> None:
    """What 'setStatusTip' answers."""
    one, other = self.one, self.other
    #  void QStandardItem::setStatusTip(const QString &statusTip)
    one.setStatusTip('Hello World')
    self.assertAnswer(one.statusTip(), 'Hello World')
    other.setStatusTip('abcdefgh')
    self.assertAnswer(other.statusTip(), 'abcdefgh')

  def test_set_whats_this(self) -> None:
    """What 'setWhatsThis' answers."""
    one, other = self.one, self.other
    #  void QStandardItem::setWhatsThis(const QString &whatsThis)
    one.setWhatsThis('Hello World')
    self.assertAnswer(one.whatsThis(), 'Hello World')
    other.setWhatsThis('abcdefgh')
    self.assertAnswer(other.whatsThis(), 'abcdefgh')

  def test_set_size_hint(self) -> None:
    """What 'setSizeHint' answers."""
    one, other = self.one, self.other
    #  void QStandardItem::setSizeHint(const QSize &sizeHint)
    one.setSizeHint(QSize(30, 20))
    self.assertAnswer(one.sizeHint(), QSize(30, 20))
    other.setSizeHint(QSize(7, 45))
    self.assertAnswer(other.sizeHint(), QSize(7, 45))

  def test_set_font(self) -> None:
    """What 'setFont' answers."""
    one, other = self.one, self.other
    #  void QStandardItem::setFont(const QFont &font)
    one.setFont(QFont('Hello World', 12))
    self.assertAnswer(one.font(), QFont('Hello World', 12, 400, False))
    other.setFont(QFont('abcdefgh', 9, 75))
    self.assertAnswer(other.font(), QFont('abcdefgh', 9, 75, False))

  def test_set_text_alignment(self) -> None:
    """What 'setTextAlignment' answers."""
    one, other = self.one, self.other
    #  void QStandardItem::setTextAlignment(Qt::Alignment textAlignment)
    one.setTextAlignment(Qt.Alignment.AlignLeft)
    self.assertAnswer(one.textAlignment(), Qt.Alignment.AlignLeft)
    other.setTextAlignment(Qt.Alignment.AlignCenter)
    self.assertAnswer(other.textAlignment(), Qt.Alignment.AlignCenter)

  def test_set_background(self) -> None:
    """What 'setBackground' answers."""
    one, other = self.one, self.other
    #  void QStandardItem::setBackground(const QBrush &brush)
    one.setBackground(QBrush(QColor(12, 34, 56)))
    self.assertAnswer(
        one.background(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    other.setBackground(
        QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern))
    self.assertAnswer(
        other.background(),
        QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))

  def test_set_foreground(self) -> None:
    """What 'setForeground' answers."""
    one, other = self.one, self.other
    #  void QStandardItem::setForeground(const QBrush &brush)
    one.setForeground(QBrush(QColor(12, 34, 56)))
    self.assertAnswer(
        one.foreground(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    other.setForeground(
        QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern))
    self.assertAnswer(
        other.foreground(),
        QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))

  def test_set_check_state(self) -> None:
    """What 'setCheckState' answers."""
    one, other = self.one, self.other
    #  void QStandardItem::setCheckState(Qt::CheckState checkState)
    one.setCheckState(Qt.CheckState.PartiallyChecked)
    self.assertAnswer(one.checkState(), Qt.CheckState.PartiallyChecked)
    other.setCheckState(Qt.CheckState.Checked)
    self.assertAnswer(other.checkState(), Qt.CheckState.Checked)

  def test_set_accessible_text(self) -> None:
    """What 'setAccessibleText' answers."""
    one, other = self.one, self.other
    #  void QStandardItem::setAccessibleText(const QString &accessibleText)
    one.setAccessibleText('Hello World')
    self.assertAnswer(one.accessibleText(), 'Hello World')
    other.setAccessibleText('abcdefgh')
    self.assertAnswer(other.accessibleText(), 'abcdefgh')

  def test_set_accessible_description(self) -> None:
    """What 'setAccessibleDescription' answers."""
    one, other = self.one, self.other
    #  void QStandardItem::setAccessibleDescription(const QString
    #      &accessibleDescription)
    one.setAccessibleDescription('Hello World')
    self.assertAnswer(one.accessibleDescription(), 'Hello World')
    other.setAccessibleDescription('abcdefgh')
    self.assertAnswer(other.accessibleDescription(), 'abcdefgh')

  def test_set_flags(self) -> None:
    """What 'setFlags' answers."""
    one, other = self.one, self.other
    #  void QStandardItem::setFlags(Qt::ItemFlags flags)
    one.setFlags(Qt.ItemFlags.ItemIsSelectable)
    self.assertAnswer(one.flags(), Qt.ItemFlags.ItemIsSelectable)
    self.assertAnswer(one.isEnabled(), False)
    self.assertAnswer(one.isEditable(), False)
    self.assertAnswer(one.isDragEnabled(), False)
    self.assertAnswer(one.isDropEnabled(), False)
    other.setFlags(Qt.ItemFlags.ItemIsUserTristate)
    self.assertAnswer(other.flags(), Qt.ItemFlags.ItemIsUserTristate)
    self.assertAnswer(other.isEnabled(), False)
    self.assertAnswer(other.isEditable(), False)
    self.assertAnswer(other.isSelectable(), False)
    self.assertAnswer(other.isUserTristate(), True)
    self.assertAnswer(other.isDragEnabled(), False)
    self.assertAnswer(other.isDropEnabled(), False)

  def test_set_enabled(self) -> None:
    """What 'setEnabled' answers."""
    one, other = self.one, self.other
    #  void QStandardItem::setEnabled(bool enabled)
    one.setEnabled(True)
    other.setEnabled(False)
    self.assertAnswer(
        other.flags(),
        Qt.ItemFlags.ItemIsSelectable |
        Qt.ItemFlags.ItemIsEditable |
        Qt.ItemFlags.ItemIsDragEnabled |
        Qt.ItemFlags.ItemIsDropEnabled)
    self.assertAnswer(other.isEnabled(), False)

  def test_set_editable(self) -> None:
    """What 'setEditable' answers."""
    one, other = self.one, self.other
    #  void QStandardItem::setEditable(bool editable)
    one.setEditable(True)
    other.setEditable(False)
    self.assertAnswer(
        other.flags(),
        Qt.ItemFlags.ItemIsSelectable |
        Qt.ItemFlags.ItemIsDragEnabled |
        Qt.ItemFlags.ItemIsDropEnabled |
        Qt.ItemFlags.ItemIsEnabled)
    self.assertAnswer(other.isEditable(), False)

  def test_set_selectable(self) -> None:
    """What 'setSelectable' answers."""
    one, other = self.one, self.other
    #  void QStandardItem::setSelectable(bool selectable)
    one.setSelectable(True)
    other.setSelectable(False)
    self.assertAnswer(
        other.flags(),
        Qt.ItemFlags.ItemIsEditable |
        Qt.ItemFlags.ItemIsDragEnabled |
        Qt.ItemFlags.ItemIsDropEnabled |
        Qt.ItemFlags.ItemIsEnabled)
    self.assertAnswer(other.isSelectable(), False)

  def test_set_checkable(self) -> None:
    """What 'setCheckable' answers."""
    one, other = self.one, self.other
    #  void QStandardItem::setCheckable(bool checkable)
    one.setCheckable(True)
    self.assertAnswer(
        one.flags(),
        Qt.ItemFlags.ItemIsSelectable |
        Qt.ItemFlags.ItemIsEditable |
        Qt.ItemFlags.ItemIsDragEnabled |
        Qt.ItemFlags.ItemIsDropEnabled |
        Qt.ItemFlags.ItemIsUserCheckable |
        Qt.ItemFlags.ItemIsEnabled)
    self.assertAnswer(one.isCheckable(), True)
    other.setCheckable(False)

  def test_set_auto_tristate(self) -> None:
    """What 'setAutoTristate' answers."""
    one, other = self.one, self.other
    #  void QStandardItem::setAutoTristate(bool tristate)
    one.setAutoTristate(True)
    self.assertAnswer(
        one.flags(),
        Qt.ItemFlags.ItemIsSelectable |
        Qt.ItemFlags.ItemIsEditable |
        Qt.ItemFlags.ItemIsDragEnabled |
        Qt.ItemFlags.ItemIsDropEnabled |
        Qt.ItemFlags.ItemIsEnabled |
        Qt.ItemFlags.ItemIsAutoTristate)
    self.assertAnswer(one.isAutoTristate(), True)
    other.setAutoTristate(False)

  def test_set_user_tristate(self) -> None:
    """What 'setUserTristate' answers."""
    one, other = self.one, self.other
    #  void QStandardItem::setUserTristate(bool tristate)
    one.setUserTristate(True)
    self.assertAnswer(
        one.flags(),
        Qt.ItemFlags.ItemIsSelectable |
        Qt.ItemFlags.ItemIsEditable |
        Qt.ItemFlags.ItemIsDragEnabled |
        Qt.ItemFlags.ItemIsDropEnabled |
        Qt.ItemFlags.ItemIsEnabled |
        Qt.ItemFlags.ItemIsUserTristate)
    self.assertAnswer(one.isUserTristate(), True)
    other.setUserTristate(False)

  def test_set_drag_enabled(self) -> None:
    """What 'setDragEnabled' answers."""
    one, other = self.one, self.other
    #  void QStandardItem::setDragEnabled(bool dragEnabled)
    one.setDragEnabled(True)
    other.setDragEnabled(False)
    self.assertAnswer(
        other.flags(),
        Qt.ItemFlags.ItemIsSelectable |
        Qt.ItemFlags.ItemIsEditable |
        Qt.ItemFlags.ItemIsDropEnabled |
        Qt.ItemFlags.ItemIsEnabled)
    self.assertAnswer(other.isDragEnabled(), False)

  def test_set_drop_enabled(self) -> None:
    """What 'setDropEnabled' answers."""
    one, other = self.one, self.other
    #  void QStandardItem::setDropEnabled(bool dropEnabled)
    one.setDropEnabled(True)
    other.setDropEnabled(False)
    self.assertAnswer(
        other.flags(),
        Qt.ItemFlags.ItemIsSelectable |
        Qt.ItemFlags.ItemIsEditable |
        Qt.ItemFlags.ItemIsDragEnabled |
        Qt.ItemFlags.ItemIsEnabled)
    self.assertAnswer(other.isDropEnabled(), False)

  def test_set_row_count(self) -> None:
    """What 'setRowCount' answers."""
    one, other = self.one, self.other
    #  void QStandardItem::setRowCount(int rows)
    one.setRowCount(2)
    self.assertAnswer(one.rowCount(), 2)
    other.setRowCount(3)
    self.assertAnswer(other.rowCount(), 3)

  def test_set_column_count(self) -> None:
    """What 'setColumnCount' answers."""
    one, other = self.one, self.other
    #  void QStandardItem::setColumnCount(int columns)
    one.setColumnCount(2)
    self.assertAnswer(one.columnCount(), 2)
    other.setColumnCount(3)
    self.assertAnswer(other.columnCount(), 3)

  def test_set_child(self) -> None:
    """What 'setChild' answers."""
    one, other = self.one, self.other
    #  void QStandardItem::setChild(int row, int column, QStandardItem *item)
    item = QStandardItem('Hello World')
    one.setChild(2, 3, item)
    self.assertAnswer(one.rowCount(), 3)
    self.assertAnswer(one.columnCount(), 4)
    self.assertAnswer(one.hasChildren(), True)
    item2 = QStandardItem('abcdefgh')
    other.setChild(3, 5, item2)
    self.assertAnswer(other.rowCount(), 4)
    self.assertAnswer(other.columnCount(), 6)
    self.assertAnswer(other.hasChildren(), True)
    #  void QStandardItem::setChild(int row, QStandardItem *item)
    item3 = QStandardItem('Hello World')
    one.setChild(2, item3)
    item4 = QStandardItem('abcdefgh')
    other.setChild(3, item4)

  def test_lt(self) -> None:
    """What 'operator<' answers."""
    one, other = self.one, self.other
    #  bool QStandardItem::operator<(const QStandardItem &other) const
    self.assertAnswer(one < other, True)
    self.assertAnswer(other < one, False)
    self.assertAnswer(one < one, False)
    self.assertAnswer(other < QStandardItem(QIcon(), 'Hello World'), False)

  def test_made(self) -> None:
    """What a new QStandardItem answers."""
    one, other = self.one, self.other
    #  QStandardItem::QStandardItem()
    made = QStandardItem()
    self.assertAnswer(made.text(), '')
    #  QStandardItem::QStandardItem(const QString &text)
    made = QStandardItem('Hello World')
    made = QStandardItem('abcdefgh')
    self.assertAnswer(made.text(), 'abcdefgh')
    #  QStandardItem::QStandardItem(const QIcon &icon, const QString &text)
    made = QStandardItem(QIcon(), 'Hello World')
    made = QStandardItem(QIcon(), 'abcdefgh')
    self.assertAnswer(made.text(), 'abcdefgh')
    #  QStandardItem::QStandardItem(int rows, int columns)
    made = QStandardItem(2, 3)
    self.assertAnswer(made.text(), '')
    self.assertAnswer(made.rowCount(), 2)
    self.assertAnswer(made.columnCount(), 3)
    self.assertAnswer(made.hasChildren(), True)
    made = QStandardItem(3, 5)
    self.assertAnswer(made.text(), '')
    self.assertAnswer(made.rowCount(), 3)
    self.assertAnswer(made.columnCount(), 5)
    self.assertAnswer(made.hasChildren(), True)
    made = QStandardItem(2)
    self.assertAnswer(made.text(), '')
    self.assertAnswer(made.rowCount(), 2)
    self.assertAnswer(made.columnCount(), 1)
    self.assertAnswer(made.hasChildren(), True)
    #  QStandardItem::QStandardItem(const QStandardItem &other)
    made = QStandardItem(other)
    self.assertAnswer(made.text(), '')
    made = QStandardItem(one)

  def test_multi_data(self) -> None:
    """What 'multiData' answers."""
    one, other = self.one, self.other
    #  void QStandardItem::multiData(QModelRoleDataSpan roleDataSpan) const
    one.multiData(QModelRoleDataSpan())
    other.multiData(QModelRoleDataSpan())

  def test_clear_data(self) -> None:
    """What 'clearData' answers."""
    one, other = self.one, self.other
    #  void QStandardItem::clearData()
    one.clearData()
    self.assertAnswer(one.text(), '')
    other.clearData()

  def test_insert_row(self) -> None:
    """What 'insertRow' answers."""
    one, other = self.one, self.other
    #  void QStandardItem::insertRow(int row, const QList<QStandardItem *>
    #      &items)
    one.insertRow(
        2, QList[QStandardItem]([QStandardItem(), QStandardItem()]))
    self.assertAnswer(one.columnCount(), 2)
    other.insertRow(
        3, QList[QStandardItem]([QStandardItem(), QStandardItem()]))
    self.assertAnswer(other.columnCount(), 2)
    #  void QStandardItem::insertRow(int row, QStandardItem *item)
    item = QStandardItem('Hello World')
    one.insertRow(2, item)
    item2 = QStandardItem('abcdefgh')
    other.insertRow(3, item2)

  def test_insert_column(self) -> None:
    """What 'insertColumn' answers."""
    one, other = self.one, self.other
    #  void QStandardItem::insertColumn(int column, const QList<QStandardItem
    #      *> &items)
    one.insertColumn(
        2, QList[QStandardItem]([QStandardItem(), QStandardItem()]))
    self.assertAnswer(one.rowCount(), 2)
    other.insertColumn(
        3, QList[QStandardItem]([QStandardItem(), QStandardItem()]))
    self.assertAnswer(other.rowCount(), 2)

  def test_insert_rows(self) -> None:
    """What 'insertRows' answers."""
    one, other = self.one, self.other
    #  void QStandardItem::insertRows(int row, const QList<QStandardItem *>
    #      &items)
    one.insertRows(
        2, QList[QStandardItem]([QStandardItem(), QStandardItem()]))
    other.insertRows(
        3, QList[QStandardItem]([QStandardItem(), QStandardItem()]))
    #  void QStandardItem::insertRows(int row, int count)
    one.insertRows(2, 3)
    self.assertAnswer(one.rowCount(), 5)
    other.insertRows(3, 5)
    self.assertAnswer(other.rowCount(), 8)

  def test_insert_columns(self) -> None:
    """What 'insertColumns' answers."""
    one, other = self.one, self.other
    #  void QStandardItem::insertColumns(int column, int count)
    one.insertColumns(2, 3)
    self.assertAnswer(one.columnCount(), 5)
    other.insertColumns(3, 5)
    self.assertAnswer(other.columnCount(), 8)

  def test_remove_row(self) -> None:
    """What 'removeRow' answers."""
    one, other = self.one, self.other
    #  void QStandardItem::removeRow(int row)
    one.removeRow(2)
    other.removeRow(3)

  def test_remove_column(self) -> None:
    """What 'removeColumn' answers."""
    one, other = self.one, self.other
    #  void QStandardItem::removeColumn(int column)
    one.removeColumn(2)
    other.removeColumn(3)

  def test_remove_rows(self) -> None:
    """What 'removeRows' answers."""
    one, other = self.one, self.other
    #  void QStandardItem::removeRows(int row, int count)
    one.removeRows(2, 3)
    other.removeRows(3, 5)

  def test_remove_columns(self) -> None:
    """What 'removeColumns' answers."""
    one, other = self.one, self.other
    #  void QStandardItem::removeColumns(int column, int count)
    one.removeColumns(2, 3)
    other.removeColumns(3, 5)

  def test_append_row(self) -> None:
    """What 'appendRow' answers."""
    one, other = self.one, self.other
    #  void QStandardItem::appendRow(const QList<QStandardItem *> &items)
    one.appendRow(QList[QStandardItem]([QStandardItem(), QStandardItem()]))
    self.assertAnswer(one.rowCount(), 1)
    self.assertAnswer(one.columnCount(), 2)
    self.assertAnswer(one.hasChildren(), True)
    other.appendRow(QList[QStandardItem]([QStandardItem(), QStandardItem()]))
    self.assertAnswer(other.rowCount(), 1)
    self.assertAnswer(other.columnCount(), 2)
    self.assertAnswer(other.hasChildren(), True)
    #  void QStandardItem::appendRow(QStandardItem *item)
    item = QStandardItem('Hello World')
    one.appendRow(item)
    self.assertAnswer(one.rowCount(), 2)
    item2 = QStandardItem('abcdefgh')
    other.appendRow(item2)
    self.assertAnswer(other.rowCount(), 2)

  def test_append_rows(self) -> None:
    """What 'appendRows' answers."""
    one, other = self.one, self.other
    #  void QStandardItem::appendRows(const QList<QStandardItem *> &items)
    one.appendRows(QList[QStandardItem]([QStandardItem(), QStandardItem()]))
    self.assertAnswer(one.rowCount(), 2)
    self.assertAnswer(one.columnCount(), 1)
    self.assertAnswer(one.hasChildren(), True)
    other.appendRows(
        QList[QStandardItem]([QStandardItem(), QStandardItem()]))
    self.assertAnswer(other.rowCount(), 2)
    self.assertAnswer(other.columnCount(), 1)
    self.assertAnswer(other.hasChildren(), True)

  def test_append_column(self) -> None:
    """What 'appendColumn' answers."""
    one, other = self.one, self.other
    #  void QStandardItem::appendColumn(const QList<QStandardItem *> &items)
    one.appendColumn(
        QList[QStandardItem]([QStandardItem(), QStandardItem()]))
    self.assertAnswer(one.rowCount(), 2)
    self.assertAnswer(one.columnCount(), 1)
    self.assertAnswer(one.hasChildren(), True)
    other.appendColumn(
        QList[QStandardItem]([QStandardItem(), QStandardItem()]))
    self.assertAnswer(other.rowCount(), 2)
    self.assertAnswer(other.columnCount(), 1)
    self.assertAnswer(other.hasChildren(), True)

  def test_take_child(self) -> None:
    """What 'takeChild' answers."""
    one, other = self.one, self.other
    #  QStandardItem *QStandardItem::takeChild(int row, int column)
    self.assertIsNone(one.takeChild(2, 3))
    self.assertIsNone(other.takeChild(3, 5))
    self.assertIsNone(one.takeChild(2))

  def test_take_row(self) -> None:
    """What 'takeRow' answers."""
    one, other = self.one, self.other
    #  QList<QStandardItem *> QStandardItem::takeRow(int row)
    self.assertEqual(len(one.takeRow(2)), 0)
    self.assertEqual(len(other.takeRow(3)), 0)

  def test_take_column(self) -> None:
    """What 'takeColumn' answers."""
    one, other = self.one, self.other
    #  QList<QStandardItem *> QStandardItem::takeColumn(int column)
    self.assertEqual(len(one.takeColumn(2)), 0)
    self.assertEqual(len(other.takeColumn(3)), 0)

  def test_sort_children(self) -> None:
    """What 'sortChildren' answers."""
    one, other = self.one, self.other
    #  void QStandardItem::sortChildren(int column, Qt::SortOrder order)
    one.sortChildren(2, Qt.SortOrder.DescendingOrder)
    other.sortChildren(3, Qt.SortOrder.DescendingOrder)
    one.sortChildren(2)

  def test_emit_data_changed(self) -> None:
    """What 'emitDataChanged' answers."""
    one, other = self.one, self.other
    #  void QStandardItem::emitDataChanged()
    one.emitDataChanged()
    other.emitDataChanged()

class TestQStandardItemOfQt(TestQStandardItem):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
