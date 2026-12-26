"""
TestQTreeWidgetItem asks each function of QTreeWidgetItem what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, QSize, QStringList, QVariant, Qt
from cutienator.QtGui import QBrush, QColor, QFont, QIcon
from cutienator.QtWidgets import QApplication, QTreeWidget, QTreeWidgetItem

from tests.charon_test import CharonTest


class TestQTreeWidgetItem(CharonTest):
  """The functions of QTreeWidgetItem."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTreeWidgetItem(
        QTreeWidget(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']),
        2)
    self.other = QTreeWidgetItem()

  def test_clone(self) -> None:
    """What 'clone' answers."""
    one, other = self.one, self.other
    #  QTreeWidgetItem *QTreeWidgetItem::clone() const
    self.assertIsNotNone(one.clone())
    self.assertIsNotNone(other.clone())

  def test_tree_widget(self) -> None:
    """What 'treeWidget' answers."""
    one, other = self.one, self.other
    #  QTreeWidget *QTreeWidgetItem::treeWidget() const
    self.assertIs(type(one.treeWidget()), QTreeWidget)
    self.assertIsNone(other.treeWidget())

  def test_is_selected(self) -> None:
    """What 'isSelected' answers."""
    one, other = self.one, self.other
    #  bool QTreeWidgetItem::isSelected() const
    self.assertAnswer(one.isSelected(), False)
    self.assertAnswer(other.isSelected(), False)

  def test_is_hidden(self) -> None:
    """What 'isHidden' answers."""
    one, other = self.one, self.other
    #  bool QTreeWidgetItem::isHidden() const
    self.assertAnswer(one.isHidden(), False)
    self.assertAnswer(other.isHidden(), False)

  def test_is_expanded(self) -> None:
    """What 'isExpanded' answers."""
    one, other = self.one, self.other
    #  bool QTreeWidgetItem::isExpanded() const
    self.assertAnswer(one.isExpanded(), False)
    self.assertAnswer(other.isExpanded(), False)

  def test_is_first_column_spanned(self) -> None:
    """What 'isFirstColumnSpanned' answers."""
    one, other = self.one, self.other
    #  bool QTreeWidgetItem::isFirstColumnSpanned() const
    self.assertAnswer(one.isFirstColumnSpanned(), False)
    self.assertAnswer(other.isFirstColumnSpanned(), False)

  def test_is_disabled(self) -> None:
    """What 'isDisabled' answers."""
    one, other = self.one, self.other
    #  bool QTreeWidgetItem::isDisabled() const
    self.assertAnswer(one.isDisabled(), False)
    self.assertAnswer(other.isDisabled(), False)

  def test_child_indicator_policy(self) -> None:
    """What 'childIndicatorPolicy' answers."""
    one, other = self.one, self.other
    #  QTreeWidgetItem::ChildIndicatorPolicy
    #      QTreeWidgetItem::childIndicatorPolicy() const
    self.assertAnswer(
        one.childIndicatorPolicy(),
        QTreeWidgetItem.ChildIndicatorPolicy.DontShowIndicatorWhenChildless)
    self.assertAnswer(
        other.childIndicatorPolicy(),
        QTreeWidgetItem.ChildIndicatorPolicy.DontShowIndicatorWhenChildless)

  def test_flags(self) -> None:
    """What 'flags' answers."""
    one, other = self.one, self.other
    #  Qt::ItemFlags QTreeWidgetItem::flags() const
    self.assertAnswer(
        one.flags(),
        Qt.ItemFlags.ItemIsSelectable |
        Qt.ItemFlags.ItemIsDragEnabled |
        Qt.ItemFlags.ItemIsDropEnabled |
        Qt.ItemFlags.ItemIsUserCheckable |
        Qt.ItemFlags.ItemIsEnabled)
    self.assertAnswer(
        other.flags(),
        Qt.ItemFlags.ItemIsSelectable |
        Qt.ItemFlags.ItemIsDragEnabled |
        Qt.ItemFlags.ItemIsDropEnabled |
        Qt.ItemFlags.ItemIsUserCheckable |
        Qt.ItemFlags.ItemIsEnabled)

  def test_text(self) -> None:
    """What 'text' answers."""
    one, other = self.one, self.other
    #  QString QTreeWidgetItem::text(int column) const
    self.assertAnswer(one.text(2), 'def')
    self.assertAnswer(other.text(3), '')

  def test_icon(self) -> None:
    """What 'icon' answers."""
    one, other = self.one, self.other
    #  QIcon QTreeWidgetItem::icon(int column) const
    given = one.icon(2)
    self.assertIs(type(given), QIcon)
    given = other.icon(3)
    self.assertIs(type(given), QIcon)

  def test_status_tip(self) -> None:
    """What 'statusTip' answers."""
    one, other = self.one, self.other
    #  QString QTreeWidgetItem::statusTip(int column) const
    self.assertAnswer(one.statusTip(2), '')
    self.assertAnswer(other.statusTip(3), '')

  def test_tool_tip(self) -> None:
    """What 'toolTip' answers."""
    one, other = self.one, self.other
    #  QString QTreeWidgetItem::toolTip(int column) const
    self.assertAnswer(one.toolTip(2), '')
    self.assertAnswer(other.toolTip(3), '')

  def test_whats_this(self) -> None:
    """What 'whatsThis' answers."""
    one, other = self.one, self.other
    #  QString QTreeWidgetItem::whatsThis(int column) const
    self.assertAnswer(one.whatsThis(2), '')
    self.assertAnswer(other.whatsThis(3), '')

  def test_text_alignment(self) -> None:
    """What 'textAlignment' answers."""
    one, other = self.one, self.other
    #  int QTreeWidgetItem::textAlignment(int column) const
    self.assertAnswer(one.textAlignment(2), 0)
    self.assertAnswer(other.textAlignment(3), 0)

  def test_background(self) -> None:
    """What 'background' answers."""
    one, other = self.one, self.other
    #  QBrush QTreeWidgetItem::background(int column) const
    self.assertAnswer(
        one.background(2), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(
        other.background(3), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))

  def test_foreground(self) -> None:
    """What 'foreground' answers."""
    one, other = self.one, self.other
    #  QBrush QTreeWidgetItem::foreground(int column) const
    self.assertAnswer(
        one.foreground(2), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(
        other.foreground(3), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))

  def test_check_state(self) -> None:
    """What 'checkState' answers."""
    one, other = self.one, self.other
    #  Qt::CheckState QTreeWidgetItem::checkState(int column) const
    self.assertAnswer(one.checkState(2), Qt.CheckState.Unchecked)
    self.assertAnswer(other.checkState(3), Qt.CheckState.Unchecked)

  def test_size_hint(self) -> None:
    """What 'sizeHint' answers."""
    one, other = self.one, self.other
    #  QSize QTreeWidgetItem::sizeHint(int column) const
    self.assertAnswer(one.sizeHint(2), QSize(-1, -1))
    self.assertAnswer(other.sizeHint(3), QSize(-1, -1))

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other = self.one, self.other
    #  QVariant QTreeWidgetItem::data(int column, int role) const
    self.assertAnswer(
        one.data(2, Qt.ItemDataRole.RemoteObjectsCacheRole), QVariant())
    self.assertAnswer(
        other.data(3, Qt.ItemDataRole.SizeHintRole), QVariant())
    self.assertAnswer(one.data(2, 3), QVariant())
    self.assertAnswer(other.data(3, 5), QVariant())

  def test_parent(self) -> None:
    """What 'parent' answers."""
    one, other = self.one, self.other
    #  QTreeWidgetItem *QTreeWidgetItem::parent() const
    self.assertIsNone(one.parent())
    self.assertIsNone(other.parent())

  def test_child(self) -> None:
    """What 'child' answers."""
    one, other = self.one, self.other
    #  QTreeWidgetItem *QTreeWidgetItem::child(int index) const
    self.assertIsNone(one.child(2))
    self.assertIsNone(other.child(3))

  def test_child_count(self) -> None:
    """What 'childCount' answers."""
    one, other = self.one, self.other
    #  int QTreeWidgetItem::childCount() const
    self.assertAnswer(one.childCount(), 0)
    self.assertAnswer(other.childCount(), 0)

  def test_column_count(self) -> None:
    """What 'columnCount' answers."""
    one, other = self.one, self.other
    #  int QTreeWidgetItem::columnCount() const
    self.assertAnswer(one.columnCount(), 8)
    self.assertAnswer(other.columnCount(), 0)

  def test_index_of_child(self) -> None:
    """What 'indexOfChild' answers."""
    one, other = self.one, self.other
    #  int QTreeWidgetItem::indexOfChild(QTreeWidgetItem *child) const
    child = QTreeWidgetItem(QStringList(['a', 'bc']))
    self.assertAnswer(one.indexOfChild(child), -1)
    child2 = QTreeWidgetItem(QStringList(['x', 'gh']))
    self.assertAnswer(other.indexOfChild(child2), -1)

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  int QTreeWidgetItem::type() const
    self.assertAnswer(one.type(), 2)
    self.assertAnswer(other.type(), 0)

  def test_set_selected(self) -> None:
    """What 'setSelected' answers."""
    one, other = self.one, self.other
    #  void QTreeWidgetItem::setSelected(bool select)
    one.setSelected(True)
    self.assertAnswer(one.isSelected(), True)
    other.setSelected(False)

  def test_set_hidden(self) -> None:
    """What 'setHidden' answers."""
    one, other = self.one, self.other
    #  void QTreeWidgetItem::setHidden(bool hide)
    one.setHidden(True)
    self.assertAnswer(one.isHidden(), True)
    other.setHidden(False)

  def test_set_expanded(self) -> None:
    """What 'setExpanded' answers."""
    one, other = self.one, self.other
    #  void QTreeWidgetItem::setExpanded(bool expand)
    one.setExpanded(True)
    self.assertAnswer(one.isExpanded(), True)
    other.setExpanded(False)

  def test_set_first_column_spanned(self) -> None:
    """What 'setFirstColumnSpanned' answers."""
    one, other = self.one, self.other
    #  void QTreeWidgetItem::setFirstColumnSpanned(bool span)
    one.setFirstColumnSpanned(True)
    self.assertAnswer(one.isFirstColumnSpanned(), True)
    other.setFirstColumnSpanned(False)

  def test_set_disabled(self) -> None:
    """What 'setDisabled' answers."""
    one, other = self.one, self.other
    #  void QTreeWidgetItem::setDisabled(bool disabled)
    one.setDisabled(True)
    self.assertAnswer(one.isDisabled(), True)
    self.assertAnswer(
        one.flags(),
        Qt.ItemFlags.ItemIsSelectable |
        Qt.ItemFlags.ItemIsDragEnabled |
        Qt.ItemFlags.ItemIsDropEnabled |
        Qt.ItemFlags.ItemIsUserCheckable)
    other.setDisabled(False)

  def test_set_child_indicator_policy(self) -> None:
    """What 'setChildIndicatorPolicy' answers."""
    one, other = self.one, self.other
    #  void QTreeWidgetItem::setChildIndicatorPolicy(QTreeWidgetItem::ChildIn
    #      dicatorPolicy policy)
    one.setChildIndicatorPolicy(
        QTreeWidgetItem.ChildIndicatorPolicy.DontShowIndicator)
    self.assertAnswer(
        one.childIndicatorPolicy(),
        QTreeWidgetItem.ChildIndicatorPolicy.DontShowIndicator)
    other.setChildIndicatorPolicy(
        QTreeWidgetItem.ChildIndicatorPolicy.DontShowIndicatorWhenChildless)

  def test_set_flags(self) -> None:
    """What 'setFlags' answers."""
    one, other = self.one, self.other
    #  void QTreeWidgetItem::setFlags(Qt::ItemFlags flags)
    one.setFlags(Qt.ItemFlags.ItemIsSelectable)
    self.assertAnswer(one.isDisabled(), True)
    self.assertAnswer(one.flags(), Qt.ItemFlags.ItemIsSelectable)
    other.setFlags(Qt.ItemFlags.ItemIsUserTristate)
    self.assertAnswer(other.isDisabled(), True)
    self.assertAnswer(other.flags(), Qt.ItemFlags.ItemIsUserTristate)

  def test_set_text(self) -> None:
    """What 'setText' answers."""
    one, other = self.one, self.other
    #  void QTreeWidgetItem::setText(int column, const QString &text)
    one.setText(2, 'Hello World')
    other.setText(3, 'abcdefgh')
    self.assertAnswer(other.columnCount(), 4)

  def test_set_icon(self) -> None:
    """What 'setIcon' answers."""
    one, other = self.one, self.other
    #  void QTreeWidgetItem::setIcon(int column, const QIcon &icon)
    one.setIcon(2, QIcon())
    other.setIcon(3, QIcon())
    self.assertAnswer(other.columnCount(), 4)

  def test_set_status_tip(self) -> None:
    """What 'setStatusTip' answers."""
    one, other = self.one, self.other
    #  void QTreeWidgetItem::setStatusTip(int column, const QString
    #      &statusTip)
    one.setStatusTip(2, 'Hello World')
    other.setStatusTip(3, 'abcdefgh')
    self.assertAnswer(other.columnCount(), 4)

  def test_set_tool_tip(self) -> None:
    """What 'setToolTip' answers."""
    one, other = self.one, self.other
    #  void QTreeWidgetItem::setToolTip(int column, const QString &toolTip)
    one.setToolTip(2, 'Hello World')
    other.setToolTip(3, 'abcdefgh')
    self.assertAnswer(other.columnCount(), 4)

  def test_set_whats_this(self) -> None:
    """What 'setWhatsThis' answers."""
    one, other = self.one, self.other
    #  void QTreeWidgetItem::setWhatsThis(int column, const QString
    #      &whatsThis)
    one.setWhatsThis(2, 'Hello World')
    other.setWhatsThis(3, 'abcdefgh')
    self.assertAnswer(other.columnCount(), 4)

  def test_set_font(self) -> None:
    """What 'setFont' answers."""
    one, other = self.one, self.other
    #  void QTreeWidgetItem::setFont(int column, const QFont &font)
    one.setFont(2, QFont('Hello World', 12))
    other.setFont(3, QFont('abcdefgh', 9, 75))
    self.assertAnswer(other.columnCount(), 4)

  def test_set_text_alignment(self) -> None:
    """What 'setTextAlignment' answers."""
    one, other = self.one, self.other
    #  void QTreeWidgetItem::setTextAlignment(int column, int alignment)
    one.setTextAlignment(2, 3)
    other.setTextAlignment(3, 5)
    self.assertAnswer(other.columnCount(), 4)
    #  void QTreeWidgetItem::setTextAlignment(int column, Qt::AlignmentFlag
    #      alignment)
    one.setTextAlignment(2, Qt.AlignmentFlag.AlignLeft)
    other.setTextAlignment(3, Qt.AlignmentFlag.AlignCenter)

  def test_set_background(self) -> None:
    """What 'setBackground' answers."""
    one, other = self.one, self.other
    #  void QTreeWidgetItem::setBackground(int column, const QBrush &brush)
    one.setBackground(2, QBrush(QColor(12, 34, 56)))
    other.setBackground(
        3, QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern))
    self.assertAnswer(other.columnCount(), 4)

  def test_set_foreground(self) -> None:
    """What 'setForeground' answers."""
    one, other = self.one, self.other
    #  void QTreeWidgetItem::setForeground(int column, const QBrush &brush)
    one.setForeground(2, QBrush(QColor(12, 34, 56)))
    other.setForeground(
        3, QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern))
    self.assertAnswer(other.columnCount(), 4)

  def test_set_check_state(self) -> None:
    """What 'setCheckState' answers."""
    one, other = self.one, self.other
    #  void QTreeWidgetItem::setCheckState(int column, Qt::CheckState state)
    one.setCheckState(2, Qt.CheckState.PartiallyChecked)
    other.setCheckState(3, Qt.CheckState.Checked)
    self.assertAnswer(other.columnCount(), 4)

  def test_set_size_hint(self) -> None:
    """What 'setSizeHint' answers."""
    one, other = self.one, self.other
    #  void QTreeWidgetItem::setSizeHint(int column, const QSize &size)
    one.setSizeHint(2, QSize(30, 20))
    other.setSizeHint(3, QSize(7, 45))
    self.assertAnswer(other.columnCount(), 4)

  def test_set_data(self) -> None:
    """What 'setData' answers."""
    one, other = self.one, self.other
    #  void QTreeWidgetItem::setData(int column, int role, const QVariant
    #      &value)
    one.setData(2, Qt.ItemDataRole.RemoteObjectsCacheRole, QVariant(5))
    other.setData(3, Qt.ItemDataRole.SizeHintRole, QVariant('12'))
    self.assertAnswer(other.columnCount(), 4)
    one.setData(2, 3, QVariant(5))
    other.setData(3, 5, QVariant('12'))

  def test_lt(self) -> None:
    """What 'operator<' answers."""
    one, other = self.one, self.other
    #  bool QTreeWidgetItem::operator<(const QTreeWidgetItem &other) const
    self.assertAnswer(one < other, False)
    self.assertAnswer(other < one, True)
    self.assertAnswer(one < one, False)
    self.assertAnswer(
        other < QTreeWidgetItem(
            QTreeWidget(),
            QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']),
            2),
        True)

  def test_made(self) -> None:
    """What a new QTreeWidgetItem answers."""
    #  QTreeWidgetItem::QTreeWidgetItem(int type)
    made = QTreeWidgetItem(2)
    self.assertAnswer(made.columnCount(), 0)
    made = QTreeWidgetItem(3)
    self.assertAnswer(made.columnCount(), 0)
    self.assertAnswer(made.type(), 3)
    made = QTreeWidgetItem()
    self.assertAnswer(made.columnCount(), 0)
    self.assertAnswer(made.type(), 0)
    #  QTreeWidgetItem::QTreeWidgetItem(const QStringList &strings, int type)
    made = QTreeWidgetItem(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']), 2)
    made = QTreeWidgetItem(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']), 3)
    self.assertAnswer(made.type(), 3)
    made = QTreeWidgetItem(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(made.type(), 0)
    #  QTreeWidgetItem::QTreeWidgetItem(QTreeWidget *treeview, int type)
    treeview7 = QTreeWidget()
    made = QTreeWidgetItem(treeview7, 2)
    self.assertAnswer(made.columnCount(), 0)
    treeview8 = QTreeWidget()
    made = QTreeWidgetItem(treeview8, 3)
    self.assertAnswer(made.columnCount(), 0)
    self.assertAnswer(made.type(), 3)
    treeview9 = QTreeWidget()
    made = QTreeWidgetItem(treeview9)
    self.assertAnswer(made.columnCount(), 0)
    self.assertAnswer(made.type(), 0)
    #  QTreeWidgetItem::QTreeWidgetItem(QTreeWidget *treeview, const
    #      QStringList &strings, int type)
    treeview10 = QTreeWidget()
    made = QTreeWidgetItem(
        treeview10,
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']),
        2)
    treeview11 = QTreeWidget()
    made = QTreeWidgetItem(
        treeview11,
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']),
        3)
    self.assertAnswer(made.type(), 3)
    treeview12 = QTreeWidget()
    made = QTreeWidgetItem(
        treeview12,
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(made.type(), 0)
    #  QTreeWidgetItem::QTreeWidgetItem(QTreeWidget *treeview,
    #      QTreeWidgetItem *after, int type)
    treeview13 = QTreeWidget()
    after5 = QTreeWidgetItem(QStringList(['a', 'bc']))
    made = QTreeWidgetItem(treeview13, after5, 2)
    self.assertAnswer(made.columnCount(), 0)
    treeview14 = QTreeWidget()
    after6 = QTreeWidgetItem(QStringList(['x', 'gh']))
    made = QTreeWidgetItem(treeview14, after6, 3)
    self.assertAnswer(made.columnCount(), 0)
    self.assertAnswer(made.type(), 3)
    treeview15 = QTreeWidget()
    after7 = QTreeWidgetItem(QStringList(['a', 'bc']))
    made = QTreeWidgetItem(treeview15, after7)
    self.assertAnswer(made.columnCount(), 0)
    self.assertAnswer(made.type(), 0)
    #  QTreeWidgetItem::QTreeWidgetItem(QTreeWidgetItem *parent, int type)
    parent7 = QTreeWidgetItem(QStringList(['a', 'bc']))
    made = QTreeWidgetItem(parent7, 2)
    self.assertAnswer(made.columnCount(), 0)
    parent8 = QTreeWidgetItem(QStringList(['x', 'gh']))
    made = QTreeWidgetItem(parent8, 3)
    self.assertAnswer(made.columnCount(), 0)
    self.assertAnswer(made.type(), 3)
    parent9 = QTreeWidgetItem(QStringList(['a', 'bc']))
    made = QTreeWidgetItem(parent9)
    self.assertAnswer(made.columnCount(), 0)
    self.assertAnswer(made.type(), 0)
    #  QTreeWidgetItem::QTreeWidgetItem(QTreeWidgetItem *parent, const
    #      QStringList &strings, int type)
    parent10 = QTreeWidgetItem(QStringList(['a', 'bc']))
    made = QTreeWidgetItem(
        parent10,
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']),
        2)
    parent11 = QTreeWidgetItem(QStringList(['x', 'gh']))
    made = QTreeWidgetItem(
        parent11,
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']),
        3)
    self.assertAnswer(made.type(), 3)
    parent12 = QTreeWidgetItem(QStringList(['a', 'bc']))
    made = QTreeWidgetItem(
        parent12,
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(made.type(), 0)
    #  QTreeWidgetItem::QTreeWidgetItem(QTreeWidgetItem *parent,
    #      QTreeWidgetItem *after, int type)
    parent13 = QTreeWidgetItem(QStringList(['a', 'bc']))
    after8 = QTreeWidgetItem(QStringList(['a', 'bc']))
    made = QTreeWidgetItem(parent13, after8, 2)
    self.assertAnswer(made.columnCount(), 0)
    parent14 = QTreeWidgetItem(QStringList(['x', 'gh']))
    after9 = QTreeWidgetItem(QStringList(['x', 'gh']))
    made = QTreeWidgetItem(parent14, after9, 3)
    self.assertAnswer(made.columnCount(), 0)
    self.assertAnswer(made.type(), 3)
    parent15 = QTreeWidgetItem(QStringList(['a', 'bc']))
    after10 = QTreeWidgetItem(QStringList(['a', 'bc']))
    made = QTreeWidgetItem(parent15, after10)
    self.assertAnswer(made.columnCount(), 0)
    self.assertAnswer(made.type(), 0)

  def test_add_child(self) -> None:
    """What 'addChild' answers."""
    one, other = self.one, self.other
    #  void QTreeWidgetItem::addChild(QTreeWidgetItem *child)
    child = QTreeWidgetItem(QStringList(['a', 'bc']))
    one.addChild(child)
    self.assertAnswer(one.childCount(), 1)
    child2 = QTreeWidgetItem(QStringList(['x', 'gh']))
    other.addChild(child2)
    self.assertAnswer(other.childCount(), 1)

  def test_insert_child(self) -> None:
    """What 'insertChild' answers."""
    one, other = self.one, self.other
    #  void QTreeWidgetItem::insertChild(int index, QTreeWidgetItem *child)
    child = QTreeWidgetItem(QStringList(['a', 'bc']))
    one.insertChild(2, child)
    child2 = QTreeWidgetItem(QStringList(['x', 'gh']))
    other.insertChild(3, child2)

  def test_remove_child(self) -> None:
    """What 'removeChild' answers."""
    one, other = self.one, self.other
    #  void QTreeWidgetItem::removeChild(QTreeWidgetItem *child)
    child = QTreeWidgetItem(QStringList(['a', 'bc']))
    one.removeChild(child)
    child2 = QTreeWidgetItem(QStringList(['x', 'gh']))
    other.removeChild(child2)

  def test_take_child(self) -> None:
    """What 'takeChild' answers."""
    one, other = self.one, self.other
    #  QTreeWidgetItem *QTreeWidgetItem::takeChild(int index)
    self.assertIsNone(one.takeChild(2))
    self.assertIsNone(other.takeChild(3))

  def test_add_children(self) -> None:
    """What 'addChildren' answers."""
    one, other = self.one, self.other
    #  void QTreeWidgetItem::addChildren(const QList<QTreeWidgetItem *>
    #      &children)
    one.addChildren(
        QList[QTreeWidgetItem]([QTreeWidgetItem(), QTreeWidgetItem()]))
    self.assertAnswer(one.childCount(), 2)
    other.addChildren(
        QList[QTreeWidgetItem]([QTreeWidgetItem(), QTreeWidgetItem()]))
    self.assertAnswer(other.childCount(), 2)

  def test_insert_children(self) -> None:
    """What 'insertChildren' answers."""
    one, other = self.one, self.other
    #  void QTreeWidgetItem::insertChildren(int index, const
    #      QList<QTreeWidgetItem *> &children)
    one.insertChildren(
        2, QList[QTreeWidgetItem]([QTreeWidgetItem(), QTreeWidgetItem()]))
    other.insertChildren(
        3, QList[QTreeWidgetItem]([QTreeWidgetItem(), QTreeWidgetItem()]))

  def test_take_children(self) -> None:
    """What 'takeChildren' answers."""
    one, other = self.one, self.other
    #  QList<QTreeWidgetItem *> QTreeWidgetItem::takeChildren()
    self.assertEqual(len(one.takeChildren()), 0)
    self.assertEqual(len(other.takeChildren()), 0)

  def test_sort_children(self) -> None:
    """What 'sortChildren' answers."""
    one, other = self.one, self.other
    #  void QTreeWidgetItem::sortChildren(int column, Qt::SortOrder order)
    one.sortChildren(2, Qt.SortOrder.DescendingOrder)
    other.sortChildren(3, Qt.SortOrder.DescendingOrder)

  def test_emit_data_changed(self) -> None:
    """What 'emitDataChanged' answers."""
    one, other = self.one, self.other
    #  void QTreeWidgetItem::emitDataChanged()
    one.emitDataChanged()
    other.emitDataChanged()

class TestQTreeWidgetItemOfQt(TestQTreeWidgetItem):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
