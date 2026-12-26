"""
TestQComboBox asks each function of QComboBox what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QModelIndex, QPoint, QPointF, QRect
from cutienator.QtCore import QSize, QStringList, QStringListModel, QVariant
from cutienator.QtCore import Qt
from cutienator.QtGui import QContextMenuEvent, QFocusEvent, QHideEvent
from cutienator.QtGui import QIcon, QInputMethodEvent, QIntValidator
from cutienator.QtGui import QKeyEvent, QMouseEvent, QPaintEvent
from cutienator.QtGui import QResizeEvent, QShowEvent, QStandardItemModel
from cutienator.QtGui import QWheelEvent
from cutienator.QtWidgets import QApplication, QComboBox, QCompleter
from cutienator.QtWidgets import QLineEdit, QListView, QStyleOptionComboBox
from cutienator.QtWidgets import QStyledItemDelegate, QWidget

from tests.charon_test import CharonTest


class TestQComboBox(CharonTest):
  """The functions of QComboBox."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QComboBox()
    self.other = QComboBox()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QComboBox::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QComboBox.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QComboBox.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QComboBox.tr('Hello World'), 'Hello World')
    self.assertAnswer(QComboBox.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QComboBox::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_max_visible_items(self) -> None:
    """What 'maxVisibleItems' answers."""
    one, other = self.one, self.other
    #  int QComboBox::maxVisibleItems() const
    self.assertAnswer(one.maxVisibleItems(), 10)
    self.assertAnswer(other.maxVisibleItems(), 10)

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  int QComboBox::count() const
    self.assertAnswer(one.count(), 0)
    self.assertAnswer(other.count(), 0)

  def test_max_count(self) -> None:
    """What 'maxCount' answers."""
    one, other = self.one, self.other
    #  int QComboBox::maxCount() const
    self.assertAnswer(one.maxCount(), 2147483647)
    self.assertAnswer(other.maxCount(), 2147483647)

  def test_duplicates_enabled(self) -> None:
    """What 'duplicatesEnabled' answers."""
    one, other = self.one, self.other
    #  bool QComboBox::duplicatesEnabled() const
    self.assertAnswer(one.duplicatesEnabled(), False)
    self.assertAnswer(other.duplicatesEnabled(), False)

  def test_has_frame(self) -> None:
    """What 'hasFrame' answers."""
    one, other = self.one, self.other
    #  bool QComboBox::hasFrame() const
    self.assertAnswer(one.hasFrame(), True)
    self.assertAnswer(other.hasFrame(), True)

  def test_find_text(self) -> None:
    """What 'findText' answers."""
    one, other = self.one, self.other
    #  int QComboBox::findText(const QString &text, Qt::MatchFlags flags)
    #      const
    self.assertAnswer(
        one.findText('Hello World', Qt.MatchFlags.MatchContains), -1)
    self.assertAnswer(
        other.findText('abcdefgh', Qt.MatchFlags.MatchRecursive), -1)
    self.assertAnswer(one.findText('Hello World'), -1)

  def test_find_data(self) -> None:
    """What 'findData' answers."""
    one, other = self.one, self.other
    #  int QComboBox::findData(const QVariant &data, int role, Qt::MatchFlags
    #      flags) const
    self.assertAnswer(
        one.findData(
            QVariant(5),
            Qt.ItemDataRole.DecorationRole,
            Qt.MatchFlags.MatchContains),
        -1)
    self.assertAnswer(
        other.findData(
            QVariant('12'),
            Qt.ItemDataRole.RemoteObjectsCacheRole,
            Qt.MatchFlags.MatchRecursive),
        -1)
    self.assertAnswer(
        one.findData(QVariant(5), Qt.ItemDataRole.DecorationRole), -1)
    self.assertAnswer(
        one.findData(QVariant(5), 2, Qt.MatchFlags.MatchContains), -1)
    self.assertAnswer(
        other.findData(QVariant('12'), 3, Qt.MatchFlags.MatchRecursive), -1)
    self.assertAnswer(one.findData(QVariant(5)), -1)
    self.assertAnswer(one.findData(QVariant(5), 2), -1)

  def test_insert_policy(self) -> None:
    """What 'insertPolicy' answers."""
    one, other = self.one, self.other
    #  InsertPolicy QComboBox::insertPolicy() const
    self.assertAnswer(
        one.insertPolicy(), QComboBox.InsertPolicy.InsertAtBottom)
    self.assertAnswer(
        other.insertPolicy(), QComboBox.InsertPolicy.InsertAtBottom)

  def test_size_adjust_policy(self) -> None:
    """What 'sizeAdjustPolicy' answers."""
    one, other = self.one, self.other
    #  SizeAdjustPolicy QComboBox::sizeAdjustPolicy() const
    self.assertAnswer(
        one.sizeAdjustPolicy(),
        QComboBox.SizeAdjustPolicy.AdjustToContentsOnFirstShow)
    self.assertAnswer(
        other.sizeAdjustPolicy(),
        QComboBox.SizeAdjustPolicy.AdjustToContentsOnFirstShow)

  def test_minimum_contents_length(self) -> None:
    """What 'minimumContentsLength' answers."""
    one, other = self.one, self.other
    #  int QComboBox::minimumContentsLength() const
    self.assertAnswer(one.minimumContentsLength(), 0)
    self.assertAnswer(other.minimumContentsLength(), 0)

  def test_icon_size(self) -> None:
    """What 'iconSize' answers."""
    one, other = self.one, self.other
    #  QSize QComboBox::iconSize() const
    self.assertAnswer(one.iconSize(), QSize(16, 16))
    self.assertAnswer(other.iconSize(), QSize(16, 16))

  def test_placeholder_text(self) -> None:
    """What 'placeholderText' answers."""
    one, other = self.one, self.other
    #  QString QComboBox::placeholderText() const
    self.assertAnswer(one.placeholderText(), '')
    self.assertAnswer(other.placeholderText(), '')

  def test_is_editable(self) -> None:
    """What 'isEditable' answers."""
    one, other = self.one, self.other
    #  bool QComboBox::isEditable() const
    self.assertAnswer(one.isEditable(), False)
    self.assertAnswer(other.isEditable(), False)

  def test_line_edit(self) -> None:
    """What 'lineEdit' answers."""
    one, other = self.one, self.other
    #  QLineEdit *QComboBox::lineEdit() const
    self.assertIsNone(one.lineEdit())
    self.assertIsNone(other.lineEdit())

  def test_validator(self) -> None:
    """What 'validator' answers."""
    one, other = self.one, self.other
    #  const QValidator *QComboBox::validator() const
    self.assertIsNone(one.validator())
    self.assertIsNone(other.validator())

  def test_completer(self) -> None:
    """What 'completer' answers."""
    one, other = self.one, self.other
    #  QCompleter *QComboBox::completer() const
    self.assertIsNone(one.completer())
    self.assertIsNone(other.completer())

  def test_model(self) -> None:
    """What 'model' answers."""
    one, other = self.one, self.other
    #  QAbstractItemModel *QComboBox::model() const
    self.assertIs(type(one.model()), QStandardItemModel)
    self.assertIs(type(other.model()), QStandardItemModel)

  def test_root_model_index(self) -> None:
    """What 'rootModelIndex' answers."""
    one, other = self.one, self.other
    #  QModelIndex QComboBox::rootModelIndex() const
    self.assertAnswer(one.rootModelIndex(), QModelIndex())
    self.assertAnswer(other.rootModelIndex(), QModelIndex())

  def test_model_column(self) -> None:
    """What 'modelColumn' answers."""
    one, other = self.one, self.other
    #  int QComboBox::modelColumn() const
    self.assertAnswer(one.modelColumn(), 0)
    self.assertAnswer(other.modelColumn(), 0)

  def test_label_drawing_mode(self) -> None:
    """What 'labelDrawingMode' answers."""
    one, other = self.one, self.other
    #  LabelDrawingMode QComboBox::labelDrawingMode() const
    self.assertAnswer(
        one.labelDrawingMode(), QComboBox.LabelDrawingMode.UseStyle)
    self.assertAnswer(
        other.labelDrawingMode(), QComboBox.LabelDrawingMode.UseStyle)

  def test_current_index(self) -> None:
    """What 'currentIndex' answers."""
    one, other = self.one, self.other
    #  int QComboBox::currentIndex() const
    self.assertAnswer(one.currentIndex(), -1)
    self.assertAnswer(other.currentIndex(), -1)

  def test_current_text(self) -> None:
    """What 'currentText' answers."""
    one, other = self.one, self.other
    #  QString QComboBox::currentText() const
    self.assertAnswer(one.currentText(), '')
    self.assertAnswer(other.currentText(), '')

  def test_current_data(self) -> None:
    """What 'currentData' answers."""
    one, other = self.one, self.other
    #  QVariant QComboBox::currentData(int role) const
    self.assertAnswer(
        one.currentData(Qt.ItemDataRole.DecorationRole), QVariant())
    self.assertAnswer(
        other.currentData(Qt.ItemDataRole.RemoteObjectsCacheRole),
        QVariant())
    self.assertAnswer(one.currentData(2), QVariant())
    self.assertAnswer(other.currentData(3), QVariant())
    self.assertAnswer(one.currentData(), QVariant())

  def test_item_text(self) -> None:
    """What 'itemText' answers."""
    one, other = self.one, self.other
    #  QString QComboBox::itemText(int index) const
    self.assertAnswer(one.itemText(2), '')
    self.assertAnswer(other.itemText(3), '')

  def test_item_icon(self) -> None:
    """What 'itemIcon' answers."""
    one, other = self.one, self.other
    #  QIcon QComboBox::itemIcon(int index) const
    given = one.itemIcon(2)
    self.assertIs(type(given), QIcon)
    given = other.itemIcon(3)
    self.assertIs(type(given), QIcon)

  def test_item_data(self) -> None:
    """What 'itemData' answers."""
    one, other = self.one, self.other
    #  QVariant QComboBox::itemData(int index, int role) const
    self.assertAnswer(
        one.itemData(2, Qt.ItemDataRole.RemoteObjectsCacheRole), QVariant(8))
    self.assertAnswer(
        other.itemData(3, Qt.ItemDataRole.SizeHintRole), QVariant())
    self.assertAnswer(one.itemData(2, 3), QVariant())
    self.assertAnswer(other.itemData(3, 5), QVariant())
    self.assertAnswer(one.itemData(2), QVariant())

  def test_view(self) -> None:
    """What 'view' answers."""
    one, other = self.one, self.other
    #  QAbstractItemView *QComboBox::view() const
    self.assertIs(type(one.view()), QListView)
    self.assertIs(type(other.view()), QListView)

  def test_input_method_query(self) -> None:
    """What 'inputMethodQuery' answers."""
    one, other = self.one, self.other
    #  QVariant QComboBox::inputMethodQuery(Qt::InputMethodQuery a0) const
    self.assertAnswer(
        one.inputMethodQuery(Qt.InputMethodQuery.ImEnabled), QVariant())
    self.assertAnswer(
        other.inputMethodQuery(Qt.InputMethodQuery.ImQueryAll), QVariant())
    #  QVariant QComboBox::inputMethodQuery(Qt::InputMethodQuery query, const
    #      QVariant &argument) const
    self.assertAnswer(
        one.inputMethodQuery(Qt.InputMethodQuery.ImEnabled, QVariant(5)),
        QVariant())
    self.assertAnswer(
        other.inputMethodQuery(
            Qt.InputMethodQuery.ImQueryAll, QVariant('12')),
        QVariant())

  def test_set_max_visible_items(self) -> None:
    """What 'setMaxVisibleItems' answers."""
    one, other = self.one, self.other
    #  void QComboBox::setMaxVisibleItems(int maxItems)
    one.setMaxVisibleItems(2)
    self.assertAnswer(one.maxVisibleItems(), 2)
    other.setMaxVisibleItems(3)
    self.assertAnswer(other.maxVisibleItems(), 3)

  def test_set_max_count(self) -> None:
    """What 'setMaxCount' answers."""
    one, other = self.one, self.other
    #  void QComboBox::setMaxCount(int max)
    one.setMaxCount(2)
    self.assertAnswer(one.maxCount(), 2)
    other.setMaxCount(3)
    self.assertAnswer(other.maxCount(), 3)

  def test_set_duplicates_enabled(self) -> None:
    """What 'setDuplicatesEnabled' answers."""
    one, other = self.one, self.other
    #  void QComboBox::setDuplicatesEnabled(bool enable)
    one.setDuplicatesEnabled(True)
    self.assertAnswer(one.duplicatesEnabled(), True)
    other.setDuplicatesEnabled(False)

  def test_set_frame(self) -> None:
    """What 'setFrame' answers."""
    one, other = self.one, self.other
    #  void QComboBox::setFrame(bool a0)
    one.setFrame(True)
    other.setFrame(False)
    self.assertAnswer(other.hasFrame(), False)

  def test_set_insert_policy(self) -> None:
    """What 'setInsertPolicy' answers."""
    one, other = self.one, self.other
    #  void QComboBox::setInsertPolicy(InsertPolicy policy)
    one.setInsertPolicy(QComboBox.InsertPolicy.InsertAtTop)
    self.assertAnswer(one.insertPolicy(), QComboBox.InsertPolicy.InsertAtTop)
    other.setInsertPolicy(QComboBox.InsertPolicy.InsertAlphabetically)
    self.assertAnswer(
        other.insertPolicy(), QComboBox.InsertPolicy.InsertAlphabetically)

  def test_set_size_adjust_policy(self) -> None:
    """What 'setSizeAdjustPolicy' answers."""
    one, other = self.one, self.other
    #  void QComboBox::setSizeAdjustPolicy(SizeAdjustPolicy policy)
    one.setSizeAdjustPolicy(
        QComboBox.SizeAdjustPolicy.AdjustToContentsOnFirstShow)
    other.setSizeAdjustPolicy(
        QComboBox.SizeAdjustPolicy.AdjustToMinimumContentsLengthWithIcon)
    self.assertAnswer(
        other.sizeAdjustPolicy(),
        QComboBox.SizeAdjustPolicy.AdjustToMinimumContentsLengthWithIcon)
    self.assertEqual(len(other.children()), 2)

  def test_set_minimum_contents_length(self) -> None:
    """What 'setMinimumContentsLength' answers."""
    one, other = self.one, self.other
    #  void QComboBox::setMinimumContentsLength(int characters)
    one.setMinimumContentsLength(2)
    self.assertAnswer(one.minimumContentsLength(), 2)
    other.setMinimumContentsLength(3)
    self.assertAnswer(other.minimumContentsLength(), 3)

  def test_set_icon_size(self) -> None:
    """What 'setIconSize' answers."""
    one, other = self.one, self.other
    #  void QComboBox::setIconSize(const QSize &size)
    one.setIconSize(QSize(30, 20))
    self.assertAnswer(one.iconSize(), QSize(30, 20))
    self.assertEqual(len(one.children()), 2)
    other.setIconSize(QSize(7, 45))
    self.assertAnswer(other.iconSize(), QSize(7, 45))
    self.assertEqual(len(other.children()), 2)

  def test_set_placeholder_text(self) -> None:
    """What 'setPlaceholderText' answers."""
    one, other = self.one, self.other
    #  void QComboBox::setPlaceholderText(const QString &placeholderText)
    one.setPlaceholderText('Hello World')
    self.assertAnswer(one.placeholderText(), 'Hello World')
    other.setPlaceholderText('abcdefgh')
    self.assertAnswer(other.placeholderText(), 'abcdefgh')

  def test_set_editable(self) -> None:
    """What 'setEditable' answers."""
    one, other = self.one, self.other
    #  void QComboBox::setEditable(bool editable)
    one.setEditable(True)
    self.assertAnswer(one.isEditable(), True)
    self.assertEqual(len(one.children()), 3)
    other.setEditable(False)

  def test_set_line_edit(self) -> None:
    """What 'setLineEdit' answers."""
    one, other = self.one, self.other
    #  void QComboBox::setLineEdit(QLineEdit *edit)
    edit = QLineEdit()
    one.setLineEdit(edit)
    self.assertAnswer(one.isEditable(), True)
    self.assertEqual(len(one.children()), 2)
    edit2 = QLineEdit()
    other.setLineEdit(edit2)
    self.assertAnswer(other.isEditable(), True)
    self.assertEqual(len(other.children()), 2)

  def test_set_validator(self) -> None:
    """What 'setValidator' answers."""
    one, other = self.one, self.other
    #  void QComboBox::setValidator(const QValidator *v)
    v = QIntValidator(2, 40)
    one.setValidator(v)
    v2 = QIntValidator(-3, 7)
    other.setValidator(v2)

  def test_set_completer(self) -> None:
    """What 'setCompleter' answers."""
    one, other = self.one, self.other
    #  void QComboBox::setCompleter(QCompleter *c)
    c = QCompleter()
    one.setCompleter(c)
    c2 = QCompleter()
    other.setCompleter(c2)

  def test_set_item_delegate(self) -> None:
    """What 'setItemDelegate' answers."""
    one, other = self.one, self.other
    #  void QComboBox::setItemDelegate(QAbstractItemDelegate *delegate)
    delegate = QStyledItemDelegate()
    one.setItemDelegate(delegate)
    self.assertEqual(len(one.children()), 2)
    delegate2 = QStyledItemDelegate()
    other.setItemDelegate(delegate2)
    self.assertEqual(len(other.children()), 2)

  def test_set_model(self) -> None:
    """What 'setModel' answers."""
    one, other = self.one, self.other
    #  void QComboBox::setModel(QAbstractItemModel *model)
    model = QStringListModel(QStringList(['a', 'bc', 'def']))
    one.setModel(model)
    self.assertAnswer(one.count(), 3)
    self.assertAnswer(one.currentIndex(), 0)
    self.assertAnswer(one.currentText(), 'a')
    model2 = QStringListModel(QStringList(['x', 'gh']))
    other.setModel(model2)
    self.assertAnswer(other.count(), 2)
    self.assertAnswer(other.currentIndex(), 0)
    self.assertAnswer(other.currentText(), 'x')

  def test_set_root_model_index(self) -> None:
    """What 'setRootModelIndex' answers."""
    one, other = self.one, self.other
    #  void QComboBox::setRootModelIndex(const QModelIndex &index)
    one.setRootModelIndex(QModelIndex())
    other.setRootModelIndex(QModelIndex())

  def test_set_model_column(self) -> None:
    """What 'setModelColumn' answers."""
    one, other = self.one, self.other
    #  void QComboBox::setModelColumn(int visibleColumn)
    one.setModelColumn(2)
    self.assertAnswer(one.modelColumn(), 2)
    self.assertEqual(len(one.children()), 2)
    other.setModelColumn(3)
    self.assertAnswer(other.modelColumn(), 3)
    self.assertEqual(len(other.children()), 2)

  def test_set_label_drawing_mode(self) -> None:
    """What 'setLabelDrawingMode' answers."""
    one, other = self.one, self.other
    #  void QComboBox::setLabelDrawingMode(LabelDrawingMode labelDrawing)
    one.setLabelDrawingMode(QComboBox.LabelDrawingMode.UseDelegate)
    self.assertAnswer(
        one.labelDrawingMode(), QComboBox.LabelDrawingMode.UseDelegate)
    other.setLabelDrawingMode(QComboBox.LabelDrawingMode.UseDelegate)
    self.assertAnswer(
        other.labelDrawingMode(), QComboBox.LabelDrawingMode.UseDelegate)

  def test_set_item_text(self) -> None:
    """What 'setItemText' answers."""
    one, other = self.one, self.other
    #  void QComboBox::setItemText(int index, const QString &text)
    one.setItemText(2, 'Hello World')
    other.setItemText(3, 'abcdefgh')

  def test_set_item_icon(self) -> None:
    """What 'setItemIcon' answers."""
    one, other = self.one, self.other
    #  void QComboBox::setItemIcon(int index, const QIcon &icon)
    one.setItemIcon(2, QIcon())
    other.setItemIcon(3, QIcon())

  def test_set_item_data(self) -> None:
    """What 'setItemData' answers."""
    one, other = self.one, self.other
    #  void QComboBox::setItemData(int index, const QVariant &value, int
    #      role)
    one.setItemData(2, QVariant(5), 3)
    other.setItemData(3, QVariant('12'), 5)
    one.setItemData(2, QVariant(5))

  def test_set_view(self) -> None:
    """What 'setView' answers."""
    one, other = self.one, self.other
    #  void QComboBox::setView(QAbstractItemView *itemView)
    itemView = QListView()
    one.setView(itemView)
    self.assertEqual(len(one.children()), 2)
    itemView2 = QListView()
    other.setView(itemView2)
    self.assertEqual(len(other.children()), 2)

  def test_set_edit_text(self) -> None:
    """What 'setEditText' answers."""
    one, other = self.one, self.other
    #  void QComboBox::setEditText(const QString &text)
    one.setEditText('Hello World')
    other.setEditText('abcdefgh')

  def test_set_current_index(self) -> None:
    """What 'setCurrentIndex' answers."""
    one, other = self.one, self.other
    #  void QComboBox::setCurrentIndex(int index)
    one.setCurrentIndex(2)
    other.setCurrentIndex(3)

  def test_set_current_text(self) -> None:
    """What 'setCurrentText' answers."""
    one, other = self.one, self.other
    #  void QComboBox::setCurrentText(const QString &text)
    one.setCurrentText('Hello World')
    other.setCurrentText('abcdefgh')

  def test_made(self) -> None:
    """What a new QComboBox answers."""
    #  QComboBox::QComboBox(QWidget *parent)
    parent = QWidget()
    made = QComboBox(parent)
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    parent2 = QWidget()
    made = QComboBox(parent2)
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    made = QComboBox()

  def test_add_item(self) -> None:
    """What 'addItem' answers."""
    one, other = self.one, self.other
    #  void QComboBox::addItem(const QString &text, const QVariant &userData)
    one.addItem('Hello World', QVariant(5))
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(one.currentIndex(), 0)
    self.assertAnswer(one.currentText(), 'Hello World')
    self.assertEqual(len(one.children()), 2)
    other.addItem('abcdefgh', QVariant('12'))
    self.assertAnswer(other.count(), 1)
    self.assertAnswer(other.currentIndex(), 0)
    self.assertAnswer(other.currentText(), 'abcdefgh')
    self.assertEqual(len(other.children()), 2)
    one.addItem('Hello World')
    self.assertAnswer(one.count(), 2)
    #  void QComboBox::addItem(const QIcon &icon, const QString &text, const
    #      QVariant &userData)
    one.addItem(QIcon(), 'Hello World', QVariant(5))
    self.assertAnswer(one.count(), 3)
    other.addItem(QIcon(), 'abcdefgh', QVariant('12'))
    self.assertAnswer(other.count(), 2)
    one.addItem(QIcon(), 'Hello World')
    self.assertAnswer(one.count(), 4)

  def test_add_items(self) -> None:
    """What 'addItems' answers."""
    one, other = self.one, self.other
    #  void QComboBox::addItems(const QStringList &texts)
    one.addItems(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(one.count(), 8)
    self.assertAnswer(one.currentIndex(), 0)
    self.assertAnswer(one.currentText(), 'a')
    self.assertEqual(len(one.children()), 2)
    other.addItems(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(other.count(), 8)
    self.assertAnswer(other.currentIndex(), 0)
    self.assertAnswer(other.currentText(), 'x')
    self.assertEqual(len(other.children()), 2)

  def test_insert_item(self) -> None:
    """What 'insertItem' answers."""
    one, other = self.one, self.other
    #  void QComboBox::insertItem(int index, const QString &text, const
    #      QVariant &userData)
    one.insertItem(2, 'Hello World', QVariant(5))
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(one.currentIndex(), 0)
    self.assertAnswer(one.currentText(), 'Hello World')
    self.assertEqual(len(one.children()), 2)
    other.insertItem(3, 'abcdefgh', QVariant('12'))
    self.assertAnswer(other.count(), 1)
    self.assertAnswer(other.currentIndex(), 0)
    self.assertAnswer(other.currentText(), 'abcdefgh')
    self.assertEqual(len(other.children()), 2)
    one.insertItem(2, 'Hello World')
    self.assertAnswer(one.count(), 2)
    #  void QComboBox::insertItem(int index, const QIcon &icon, const QString
    #      &text, const QVariant &userData)
    one.insertItem(2, QIcon(), 'Hello World', QVariant(5))
    self.assertAnswer(one.count(), 3)
    other.insertItem(3, QIcon(), 'abcdefgh', QVariant('12'))
    self.assertAnswer(other.count(), 2)
    one.insertItem(2, QIcon(), 'Hello World')
    self.assertAnswer(one.count(), 4)

  def test_insert_items(self) -> None:
    """What 'insertItems' answers."""
    one, other = self.one, self.other
    #  void QComboBox::insertItems(int index, const QStringList &texts)
    one.insertItems(
        2, QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(one.count(), 8)
    self.assertAnswer(one.currentIndex(), 0)
    self.assertAnswer(one.currentText(), 'a')
    self.assertEqual(len(one.children()), 2)
    other.insertItems(
        3, QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(other.count(), 8)
    self.assertAnswer(other.currentIndex(), 0)
    self.assertAnswer(other.currentText(), 'x')
    self.assertEqual(len(other.children()), 2)

  def test_insert_separator(self) -> None:
    """What 'insertSeparator' answers."""
    one, other = self.one, self.other
    #  void QComboBox::insertSeparator(int index)
    one.insertSeparator(2)
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(one.currentIndex(), 0)
    self.assertEqual(len(one.children()), 2)
    other.insertSeparator(3)
    self.assertAnswer(other.count(), 1)
    self.assertAnswer(other.currentIndex(), 0)
    self.assertEqual(len(other.children()), 2)

  def test_remove_item(self) -> None:
    """What 'removeItem' answers."""
    one, other = self.one, self.other
    #  void QComboBox::removeItem(int index)
    one.removeItem(2)
    other.removeItem(3)

  def test_show_popup(self) -> None:
    """What 'showPopup' answers."""
    one, other = self.one, self.other
    #  void QComboBox::showPopup()
    one.showPopup()
    other.showPopup()

  def test_hide_popup(self) -> None:
    """What 'hidePopup' answers."""
    one, other = self.one, self.other
    #  void QComboBox::hidePopup()
    one.hidePopup()
    other.hidePopup()

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QComboBox::event(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), True)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), True)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), True)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), True)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QComboBox::clear()
    one.clear()
    other.clear()

  def test_clear_edit_text(self) -> None:
    """What 'clearEditText' answers."""
    one, other = self.one, self.other
    #  void QComboBox::clearEditText()
    one.clearEditText()
    other.clearEditText()

  def test_edit_text_changed(self) -> None:
    """What 'editTextChanged' answers."""
    one, other = self.one, self.other
    #  void QComboBox::editTextChanged(const QString &a0)
    self.assertEmits(one.editTextChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.editTextChanged, ('abcdefgh',), ('abcdefgh',))

  def test_activated(self) -> None:
    """What 'activated' answers."""
    one, other = self.one, self.other
    #  void QComboBox::activated(int index)
    self.assertEmits(one.activated, (2,), (2,))
    self.assertEmits(other.activated, (3,), (3,))

  def test_text_activated(self) -> None:
    """What 'textActivated' answers."""
    one, other = self.one, self.other
    #  void QComboBox::textActivated(const QString &a0)
    self.assertEmits(one.textActivated, ('Hello World',), ('Hello World',))
    self.assertEmits(other.textActivated, ('abcdefgh',), ('abcdefgh',))

  def test_highlighted(self) -> None:
    """What 'highlighted' answers."""
    one, other = self.one, self.other
    #  void QComboBox::highlighted(int index)
    self.assertEmits(one.highlighted, (2,), (2,))
    self.assertEmits(other.highlighted, (3,), (3,))

  def test_text_highlighted(self) -> None:
    """What 'textHighlighted' answers."""
    one, other = self.one, self.other
    #  void QComboBox::textHighlighted(const QString &a0)
    self.assertEmits(one.textHighlighted, ('Hello World',), ('Hello World',))
    self.assertEmits(other.textHighlighted, ('abcdefgh',), ('abcdefgh',))

  def test_current_index_changed(self) -> None:
    """What 'currentIndexChanged' answers."""
    one, other = self.one, self.other
    #  void QComboBox::currentIndexChanged(int index)
    self.assertEmits(one.currentIndexChanged, (2,), (2,))
    self.assertEmits(other.currentIndexChanged, (3,), (3,))

  def test_current_text_changed(self) -> None:
    """What 'currentTextChanged' answers."""
    one, other = self.one, self.other
    #  void QComboBox::currentTextChanged(const QString &a0)
    self.assertEmits(
        one.currentTextChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.currentTextChanged, ('abcdefgh',), ('abcdefgh',))

  def test_focus_in_event(self) -> None:
    """What 'focusInEvent' answers."""
    one, other = self.one, self.other
    #  void QComboBox::focusInEvent(QFocusEvent *e)
    e = QFocusEvent(QEvent.Type.FocusIn, Qt.FocusReason.MouseFocusReason)
    one.focusInEvent(e)
    e = QFocusEvent(QEvent.Type.FocusOut, Qt.FocusReason.TabFocusReason)
    other.focusInEvent(e)

  def test_focus_out_event(self) -> None:
    """What 'focusOutEvent' answers."""
    one, other = self.one, self.other
    #  void QComboBox::focusOutEvent(QFocusEvent *e)
    e = QFocusEvent(QEvent.Type.FocusIn, Qt.FocusReason.MouseFocusReason)
    one.focusOutEvent(e)
    e = QFocusEvent(QEvent.Type.FocusOut, Qt.FocusReason.TabFocusReason)
    other.focusOutEvent(e)

  def test_change_event(self) -> None:
    """What 'changeEvent' answers."""
    one, other = self.one, self.other
    #  void QComboBox::changeEvent(QEvent *e)
    e = QEvent(QEvent.Type.EnabledChange)
    one.changeEvent(e)
    e = QEvent(QEvent.Type.Leave)
    other.changeEvent(e)

  def test_resize_event(self) -> None:
    """What 'resizeEvent' answers."""
    one, other = self.one, self.other
    #  void QComboBox::resizeEvent(QResizeEvent *e)
    e = QResizeEvent(QSize(40, 30), QSize(20, 10))
    one.resizeEvent(e)
    e = QResizeEvent(QSize(25, 15), QSize(40, 30))
    other.resizeEvent(e)

  def test_paint_event(self) -> None:
    """What 'paintEvent' answers."""
    one, other = self.one, self.other
    #  void QComboBox::paintEvent(QPaintEvent *e)
    e = QPaintEvent(QRect(1, 2, 30, 20))
    one.paintEvent(e)
    self.assertEqual(len(one.children()), 2)
    e = QPaintEvent(QRect(0, 0, 5, 4))
    other.paintEvent(e)
    self.assertEqual(len(other.children()), 2)

  def test_show_event(self) -> None:
    """What 'showEvent' answers."""
    one, other = self.one, self.other
    #  void QComboBox::showEvent(QShowEvent *e)
    e = QShowEvent()
    one.showEvent(e)
    e = QShowEvent()
    other.showEvent(e)

  def test_hide_event(self) -> None:
    """What 'hideEvent' answers."""
    one, other = self.one, self.other
    #  void QComboBox::hideEvent(QHideEvent *e)
    e = QHideEvent()
    one.hideEvent(e)
    e = QHideEvent()
    other.hideEvent(e)

  def test_mouse_press_event(self) -> None:
    """What 'mousePressEvent' answers."""
    one, other = self.one, self.other
    #  void QComboBox::mousePressEvent(QMouseEvent *e)
    e = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mousePressEvent(e)
    self.assertEqual(len(one.children()), 2)
    e = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mousePressEvent(e)
    self.assertEqual(len(other.children()), 2)

  def test_mouse_release_event(self) -> None:
    """What 'mouseReleaseEvent' answers."""
    one, other = self.one, self.other
    #  void QComboBox::mouseReleaseEvent(QMouseEvent *e)
    e = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseReleaseEvent(e)
    e = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseReleaseEvent(e)

  def test_key_press_event(self) -> None:
    """What 'keyPressEvent' answers."""
    one, other = self.one, self.other
    #  void QComboBox::keyPressEvent(QKeyEvent *e)
    e = QKeyEvent(
        QEvent.Type.KeyPress, 32, Qt.KeyboardModifier.NoModifier, ' ')
    one.keyPressEvent(e)
    e = QKeyEvent(
        QEvent.Type.KeyRelease, 65, Qt.KeyboardModifier.ShiftModifier, 'A')
    other.keyPressEvent(e)
    self.assertEqual(len(other.children()), 2)

  def test_key_release_event(self) -> None:
    """What 'keyReleaseEvent' answers."""
    one, other = self.one, self.other
    #  void QComboBox::keyReleaseEvent(QKeyEvent *e)
    e = QKeyEvent(
        QEvent.Type.KeyPress, 32, Qt.KeyboardModifier.NoModifier, ' ')
    one.keyReleaseEvent(e)
    e = QKeyEvent(
        QEvent.Type.KeyRelease, 65, Qt.KeyboardModifier.ShiftModifier, 'A')
    other.keyReleaseEvent(e)

  def test_wheel_event(self) -> None:
    """What 'wheelEvent' answers."""
    one, other = self.one, self.other
    #  void QComboBox::wheelEvent(QWheelEvent *e)
    e = QWheelEvent(
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        QPoint(0, 0),
        QPoint(0, 120),
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.NoModifier,
        Qt.ScrollPhase.NoScrollPhase,
        False)
    one.wheelEvent(e)
    self.assertEqual(len(one.children()), 2)
    e = QWheelEvent(
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        QPoint(0, 0),
        QPoint(0, -240),
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.NoModifier,
        Qt.ScrollPhase.NoScrollPhase,
        False)
    other.wheelEvent(e)
    self.assertEqual(len(other.children()), 2)

  def test_context_menu_event(self) -> None:
    """What 'contextMenuEvent' answers."""
    one, other = self.one, self.other
    #  void QComboBox::contextMenuEvent(QContextMenuEvent *e)
    e = QContextMenuEvent(
        QContextMenuEvent.Reason.Keyboard, QPoint(4, 3), QPoint(14, 13))
    one.contextMenuEvent(e)
    e = QContextMenuEvent(
        QContextMenuEvent.Reason.Keyboard, QPoint(4, 3), QPoint(14, 13))
    other.contextMenuEvent(e)

  def test_input_method_event(self) -> None:
    """What 'inputMethodEvent' answers."""
    one, other = self.one, self.other
    #  void QComboBox::inputMethodEvent(QInputMethodEvent *a0)
    a0 = QInputMethodEvent()
    one.inputMethodEvent(a0)
    a0 = QInputMethodEvent()
    other.inputMethodEvent(a0)

  def test_init_style_option(self) -> None:
    """What 'initStyleOption' answers."""
    one, other = self.one, self.other
    #  void QComboBox::initStyleOption(QStyleOptionComboBox *option) const
    option = QStyleOptionComboBox()
    one.initStyleOption(option)
    option = QStyleOptionComboBox()
    other.initStyleOption(option)

class TestQComboBoxOfQt(TestQComboBox):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
