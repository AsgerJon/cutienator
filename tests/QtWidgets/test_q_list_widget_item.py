"""
TestQListWidgetItem asks each function of QListWidgetItem what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QSize, QVariant, Qt
from cutienator.QtGui import QBrush, QColor, QFont, QIcon
from cutienator.QtWidgets import QApplication, QListWidget, QListWidgetItem

from tests.charon_test import CharonTest


class TestQListWidgetItem(CharonTest):
  """The functions of QListWidgetItem."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QListWidgetItem(QIcon(), 'Hello World', QListWidget(), 2)
    self.other = QListWidgetItem()

  def test_clone(self) -> None:
    """What 'clone' answers."""
    one, other = self.one, self.other
    #  QListWidgetItem *QListWidgetItem::clone() const
    self.assertIsNotNone(one.clone())
    self.assertIsNotNone(other.clone())

  def test_list_widget(self) -> None:
    """What 'listWidget' answers."""
    one, other = self.one, self.other
    #  QListWidget *QListWidgetItem::listWidget() const
    self.assertIs(type(one.listWidget()), QListWidget)
    self.assertIsNone(other.listWidget())

  def test_is_selected(self) -> None:
    """What 'isSelected' answers."""
    one, other = self.one, self.other
    #  bool QListWidgetItem::isSelected() const
    self.assertAnswer(one.isSelected(), False)
    self.assertAnswer(other.isSelected(), False)

  def test_is_hidden(self) -> None:
    """What 'isHidden' answers."""
    one, other = self.one, self.other
    #  bool QListWidgetItem::isHidden() const
    self.assertAnswer(one.isHidden(), False)
    self.assertAnswer(other.isHidden(), False)

  def test_flags(self) -> None:
    """What 'flags' answers."""
    one, other = self.one, self.other
    #  Qt::ItemFlags QListWidgetItem::flags() const
    self.assertAnswer(
        one.flags(),
        Qt.ItemFlags.ItemIsSelectable |
        Qt.ItemFlags.ItemIsDragEnabled |
        Qt.ItemFlags.ItemIsUserCheckable |
        Qt.ItemFlags.ItemIsEnabled)
    self.assertAnswer(
        other.flags(),
        Qt.ItemFlags.ItemIsSelectable |
        Qt.ItemFlags.ItemIsDragEnabled |
        Qt.ItemFlags.ItemIsUserCheckable |
        Qt.ItemFlags.ItemIsEnabled)

  def test_text(self) -> None:
    """What 'text' answers."""
    one, other = self.one, self.other
    #  QString QListWidgetItem::text() const
    self.assertAnswer(one.text(), 'Hello World')
    self.assertAnswer(other.text(), '')

  def test_icon(self) -> None:
    """What 'icon' answers."""
    one, other = self.one, self.other
    #  QIcon QListWidgetItem::icon() const
    given = one.icon()
    self.assertIs(type(given), QIcon)
    given = other.icon()
    self.assertIs(type(given), QIcon)

  def test_status_tip(self) -> None:
    """What 'statusTip' answers."""
    one, other = self.one, self.other
    #  QString QListWidgetItem::statusTip() const
    self.assertAnswer(one.statusTip(), '')
    self.assertAnswer(other.statusTip(), '')

  def test_tool_tip(self) -> None:
    """What 'toolTip' answers."""
    one, other = self.one, self.other
    #  QString QListWidgetItem::toolTip() const
    self.assertAnswer(one.toolTip(), '')
    self.assertAnswer(other.toolTip(), '')

  def test_whats_this(self) -> None:
    """What 'whatsThis' answers."""
    one, other = self.one, self.other
    #  QString QListWidgetItem::whatsThis() const
    self.assertAnswer(one.whatsThis(), '')
    self.assertAnswer(other.whatsThis(), '')

  def test_text_alignment(self) -> None:
    """What 'textAlignment' answers."""
    one, other = self.one, self.other
    #  int QListWidgetItem::textAlignment() const
    self.assertAnswer(one.textAlignment(), 0)
    self.assertAnswer(other.textAlignment(), 0)

  def test_background(self) -> None:
    """What 'background' answers."""
    one, other = self.one, self.other
    #  QBrush QListWidgetItem::background() const
    self.assertAnswer(
        one.background(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(
        other.background(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))

  def test_foreground(self) -> None:
    """What 'foreground' answers."""
    one, other = self.one, self.other
    #  QBrush QListWidgetItem::foreground() const
    self.assertAnswer(
        one.foreground(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(
        other.foreground(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))

  def test_check_state(self) -> None:
    """What 'checkState' answers."""
    one, other = self.one, self.other
    #  Qt::CheckState QListWidgetItem::checkState() const
    self.assertAnswer(one.checkState(), Qt.CheckState.Unchecked)
    self.assertAnswer(other.checkState(), Qt.CheckState.Unchecked)

  def test_size_hint(self) -> None:
    """What 'sizeHint' answers."""
    one, other = self.one, self.other
    #  QSize QListWidgetItem::sizeHint() const
    self.assertAnswer(one.sizeHint(), QSize(-1, -1))
    self.assertAnswer(other.sizeHint(), QSize(-1, -1))

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other = self.one, self.other
    #  QVariant QListWidgetItem::data(int role) const
    self.assertAnswer(
        other.data(Qt.ItemDataRole.RemoteObjectsCacheRole), QVariant())
    self.assertAnswer(one.data(2), QVariant('Hello World'))
    self.assertAnswer(other.data(3), QVariant())

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  int QListWidgetItem::type() const
    self.assertAnswer(one.type(), 2)
    self.assertAnswer(other.type(), 0)

  def test_set_selected(self) -> None:
    """What 'setSelected' answers."""
    one, other = self.one, self.other
    #  void QListWidgetItem::setSelected(bool select)
    one.setSelected(True)
    self.assertAnswer(one.isSelected(), True)
    other.setSelected(False)

  def test_set_hidden(self) -> None:
    """What 'setHidden' answers."""
    one, other = self.one, self.other
    #  void QListWidgetItem::setHidden(bool hide)
    one.setHidden(True)
    self.assertAnswer(one.isHidden(), True)
    other.setHidden(False)

  def test_set_flags(self) -> None:
    """What 'setFlags' answers."""
    one, other = self.one, self.other
    #  void QListWidgetItem::setFlags(Qt::ItemFlags flags)
    one.setFlags(Qt.ItemFlags.ItemIsSelectable)
    self.assertAnswer(one.flags(), Qt.ItemFlags.ItemIsSelectable)
    other.setFlags(Qt.ItemFlags.ItemIsUserTristate)
    self.assertAnswer(other.flags(), Qt.ItemFlags.ItemIsUserTristate)

  def test_set_text(self) -> None:
    """What 'setText' answers."""
    one, other = self.one, self.other
    #  void QListWidgetItem::setText(const QString &text)
    one.setText('Hello World')
    other.setText('abcdefgh')
    self.assertAnswer(other.text(), 'abcdefgh')

  def test_set_icon(self) -> None:
    """What 'setIcon' answers."""
    one, other = self.one, self.other
    #  void QListWidgetItem::setIcon(const QIcon &icon)
    one.setIcon(QIcon())
    other.setIcon(QIcon())

  def test_set_status_tip(self) -> None:
    """What 'setStatusTip' answers."""
    one, other = self.one, self.other
    #  void QListWidgetItem::setStatusTip(const QString &statusTip)
    one.setStatusTip('Hello World')
    self.assertAnswer(one.statusTip(), 'Hello World')
    other.setStatusTip('abcdefgh')
    self.assertAnswer(other.statusTip(), 'abcdefgh')

  def test_set_tool_tip(self) -> None:
    """What 'setToolTip' answers."""
    one, other = self.one, self.other
    #  void QListWidgetItem::setToolTip(const QString &toolTip)
    one.setToolTip('Hello World')
    self.assertAnswer(one.toolTip(), 'Hello World')
    other.setToolTip('abcdefgh')
    self.assertAnswer(other.toolTip(), 'abcdefgh')

  def test_set_whats_this(self) -> None:
    """What 'setWhatsThis' answers."""
    one, other = self.one, self.other
    #  void QListWidgetItem::setWhatsThis(const QString &whatsThis)
    one.setWhatsThis('Hello World')
    self.assertAnswer(one.whatsThis(), 'Hello World')
    other.setWhatsThis('abcdefgh')
    self.assertAnswer(other.whatsThis(), 'abcdefgh')

  def test_set_font(self) -> None:
    """What 'setFont' answers."""
    one, other = self.one, self.other
    #  void QListWidgetItem::setFont(const QFont &font)
    one.setFont(QFont('Hello World', 12))
    self.assertAnswer(one.font(), QFont('Hello World', 12, 400, False))
    other.setFont(QFont('abcdefgh', 9, 75))
    self.assertAnswer(other.font(), QFont('abcdefgh', 9, 75, False))

  def test_set_text_alignment(self) -> None:
    """What 'setTextAlignment' answers."""
    one, other = self.one, self.other
    #  void QListWidgetItem::setTextAlignment(int alignment)
    one.setTextAlignment(2)
    self.assertAnswer(one.textAlignment(), 2)
    other.setTextAlignment(3)
    self.assertAnswer(other.textAlignment(), 3)
    #  void QListWidgetItem::setTextAlignment(Qt::AlignmentFlag alignment)
    one.setTextAlignment(Qt.AlignmentFlag.AlignLeft)
    self.assertAnswer(one.textAlignment(), 1)
    other.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
    self.assertAnswer(other.textAlignment(), 132)

  def test_set_background(self) -> None:
    """What 'setBackground' answers."""
    one, other = self.one, self.other
    #  void QListWidgetItem::setBackground(const QBrush &brush)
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
    #  void QListWidgetItem::setForeground(const QBrush &brush)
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
    #  void QListWidgetItem::setCheckState(Qt::CheckState state)
    one.setCheckState(Qt.CheckState.PartiallyChecked)
    self.assertAnswer(one.checkState(), Qt.CheckState.PartiallyChecked)
    other.setCheckState(Qt.CheckState.Checked)
    self.assertAnswer(other.checkState(), Qt.CheckState.Checked)

  def test_set_size_hint(self) -> None:
    """What 'setSizeHint' answers."""
    one, other = self.one, self.other
    #  void QListWidgetItem::setSizeHint(const QSize &size)
    one.setSizeHint(QSize(30, 20))
    self.assertAnswer(one.sizeHint(), QSize(30, 20))
    other.setSizeHint(QSize(7, 45))
    self.assertAnswer(other.sizeHint(), QSize(7, 45))

  def test_set_data(self) -> None:
    """What 'setData' answers."""
    one, other = self.one, self.other
    #  void QListWidgetItem::setData(int role, const QVariant &value)
    one.setData(Qt.ItemDataRole.DecorationRole, QVariant(5))
    other.setData(Qt.ItemDataRole.RemoteObjectsCacheRole, QVariant('12'))
    one.setData(2, QVariant(5))
    self.assertAnswer(one.text(), '5')
    other.setData(3, QVariant('12'))
    self.assertAnswer(other.toolTip(), '12')

  def test_lt(self) -> None:
    """What 'operator<' answers."""
    one, other = self.one, self.other
    #  bool QListWidgetItem::operator<(const QListWidgetItem &other) const
    self.assertAnswer(one < other, False)
    self.assertAnswer(other < one, True)
    self.assertAnswer(one < one, False)
    self.assertAnswer(
        other < QListWidgetItem(QIcon(), 'Hello World', QListWidget(), 2),
        True)

  def test_made(self) -> None:
    """What a new QListWidgetItem answers."""
    one, other = self.one, self.other
    #  QListWidgetItem::QListWidgetItem(QListWidget *listview, int type)
    listview = QListWidget()
    made = QListWidgetItem(listview, 2)
    self.assertAnswer(made.text(), '')
    listview2 = QListWidget()
    made = QListWidgetItem(listview2, 3)
    self.assertAnswer(made.text(), '')
    self.assertAnswer(made.type(), 3)
    made = QListWidgetItem()
    self.assertAnswer(made.text(), '')
    self.assertAnswer(made.type(), 0)
    listview3 = QListWidget()
    made = QListWidgetItem(listview3)
    self.assertAnswer(made.text(), '')
    self.assertAnswer(made.type(), 0)
    #  QListWidgetItem::QListWidgetItem(const QString &text, QListWidget
    #      *listview, int type)
    listview4 = QListWidget()
    made = QListWidgetItem('Hello World', listview4, 2)
    listview5 = QListWidget()
    made = QListWidgetItem('abcdefgh', listview5, 3)
    self.assertAnswer(made.text(), 'abcdefgh')
    self.assertAnswer(made.type(), 3)
    made = QListWidgetItem('Hello World')
    self.assertAnswer(made.type(), 0)
    listview6 = QListWidget()
    made = QListWidgetItem('Hello World', listview6)
    self.assertAnswer(made.type(), 0)
    #  QListWidgetItem::QListWidgetItem(const QIcon &icon, const QString
    #      &text, QListWidget *listview, int type)
    listview7 = QListWidget()
    made = QListWidgetItem(QIcon(), 'Hello World', listview7, 2)
    listview8 = QListWidget()
    made = QListWidgetItem(QIcon(), 'abcdefgh', listview8, 3)
    self.assertAnswer(made.text(), 'abcdefgh')
    self.assertAnswer(made.type(), 3)
    made = QListWidgetItem(QIcon(), 'Hello World')
    self.assertAnswer(made.type(), 0)
    listview9 = QListWidget()
    made = QListWidgetItem(QIcon(), 'Hello World', listview9)
    self.assertAnswer(made.type(), 0)
    #  QListWidgetItem::QListWidgetItem(const QListWidgetItem &other)
    made = QListWidgetItem(other)
    self.assertAnswer(made.text(), '')
    self.assertAnswer(made.type(), 0)
    made = QListWidgetItem(one)
    self.assertAnswer(made.type(), 0)

class TestQListWidgetItemOfQt(TestQListWidgetItem):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
