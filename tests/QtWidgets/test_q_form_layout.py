"""
TestQFormLayout asks each function of QFormLayout what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMargins, QRect, QSize, Qt
from cutienator.QtWidgets import QApplication, QFormLayout, QHBoxLayout
from cutienator.QtWidgets import QSizePolicy, QSpacerItem, QWidget

from tests.charon_test import CharonTest


class TestQFormLayout(CharonTest):
  """The functions of QFormLayout."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QFormLayout()
    self.other = QFormLayout()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QFormLayout::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QFormLayout.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QFormLayout.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QFormLayout.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QFormLayout.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QFormLayout::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_field_growth_policy(self) -> None:
    """What 'fieldGrowthPolicy' answers."""
    one, other = self.one, self.other
    #  FieldGrowthPolicy QFormLayout::fieldGrowthPolicy() const
    self.assertAnswer(
        one.fieldGrowthPolicy(),
        QFormLayout.FieldGrowthPolicy.AllNonFixedFieldsGrow)
    self.assertAnswer(
        other.fieldGrowthPolicy(),
        QFormLayout.FieldGrowthPolicy.AllNonFixedFieldsGrow)

  def test_row_wrap_policy(self) -> None:
    """What 'rowWrapPolicy' answers."""
    one, other = self.one, self.other
    #  RowWrapPolicy QFormLayout::rowWrapPolicy() const
    self.assertAnswer(
        one.rowWrapPolicy(), QFormLayout.RowWrapPolicy.DontWrapRows)
    self.assertAnswer(
        other.rowWrapPolicy(), QFormLayout.RowWrapPolicy.DontWrapRows)

  def test_label_alignment(self) -> None:
    """What 'labelAlignment' answers."""
    one, other = self.one, self.other
    #  Qt::Alignment QFormLayout::labelAlignment() const
    self.assertAnswer(one.labelAlignment(), Qt.Alignment.AlignLeft)
    self.assertAnswer(other.labelAlignment(), Qt.Alignment.AlignLeft)

  def test_form_alignment(self) -> None:
    """What 'formAlignment' answers."""
    one, other = self.one, self.other
    #  Qt::Alignment QFormLayout::formAlignment() const
    self.assertAnswer(
        one.formAlignment(), Qt.Alignment.AlignLeft | Qt.Alignment.AlignTop)
    self.assertAnswer(
        other.formAlignment(),
        Qt.Alignment.AlignLeft | Qt.Alignment.AlignTop)

  def test_horizontal_spacing(self) -> None:
    """What 'horizontalSpacing' answers."""
    one, other = self.one, self.other
    #  int QFormLayout::horizontalSpacing() const
    self.assertAnswer(one.horizontalSpacing(), -1)
    self.assertAnswer(other.horizontalSpacing(), -1)

  def test_vertical_spacing(self) -> None:
    """What 'verticalSpacing' answers."""
    one, other = self.one, self.other
    #  int QFormLayout::verticalSpacing() const
    self.assertAnswer(one.verticalSpacing(), -1)
    self.assertAnswer(other.verticalSpacing(), -1)

  def test_spacing(self) -> None:
    """What 'spacing' answers."""
    one, other = self.one, self.other
    #  int QFormLayout::spacing() const
    self.assertAnswer(one.spacing(), -1)
    self.assertAnswer(other.spacing(), -1)

  def test_is_row_visible(self) -> None:
    """What 'isRowVisible' answers."""
    one, other = self.one, self.other
    #  bool QFormLayout::isRowVisible(QWidget *widget) const
    widget = QWidget()
    self.assertAnswer(one.isRowVisible(widget), False)
    widget2 = QWidget()
    self.assertAnswer(other.isRowVisible(widget2), False)
    widget3 = QWidget()
    self.assertAnswer(one.isRowVisible(widget3), False)
    widget4 = QWidget()
    self.assertAnswer(other.isRowVisible(widget4), False)
    #  bool QFormLayout::isRowVisible(QLayout *layout) const
    layout = QHBoxLayout()
    self.assertAnswer(one.isRowVisible(layout), False)
    layout2 = QHBoxLayout()
    self.assertAnswer(other.isRowVisible(layout2), False)
    layout3 = QHBoxLayout()
    self.assertAnswer(one.isRowVisible(layout3), False)
    layout4 = QHBoxLayout()
    self.assertAnswer(other.isRowVisible(layout4), False)

  def test_item_at(self) -> None:
    """What 'itemAt' answers."""
    one, other = self.one, self.other
    #  QLayoutItem *QFormLayout::itemAt(int row, ItemRole role) const
    self.assertIsNone(one.itemAt(2, QFormLayout.ItemRole.FieldRole))
    self.assertIsNone(other.itemAt(3, QFormLayout.ItemRole.SpanningRole))
    #  QLayoutItem *QFormLayout::itemAt(int index) const
    self.assertIsNone(one.itemAt(2))
    self.assertIsNone(other.itemAt(3))

  def test_label_for_field(self) -> None:
    """What 'labelForField' answers."""
    one, other = self.one, self.other
    #  QWidget *QFormLayout::labelForField(QWidget *field) const
    field = QWidget()
    self.assertIsNone(one.labelForField(field))
    field2 = QWidget()
    self.assertIsNone(other.labelForField(field2))
    #  QWidget *QFormLayout::labelForField(QLayout *field) const
    field3 = QHBoxLayout()
    self.assertIsNone(one.labelForField(field3))
    field4 = QHBoxLayout()
    self.assertIsNone(other.labelForField(field4))

  def test_minimum_size(self) -> None:
    """What 'minimumSize' answers."""
    one, other = self.one, self.other
    #  QSize QFormLayout::minimumSize() const
    self.assertAnswer(one.minimumSize(), QSize(0, 0))
    self.assertAnswer(other.minimumSize(), QSize(0, 0))

  def test_size_hint(self) -> None:
    """What 'sizeHint' answers."""
    one, other = self.one, self.other
    #  QSize QFormLayout::sizeHint() const
    self.assertAnswer(one.sizeHint(), QSize(0, 0))
    self.assertAnswer(other.sizeHint(), QSize(0, 0))

  def test_has_height_for_width(self) -> None:
    """What 'hasHeightForWidth' answers."""
    one, other = self.one, self.other
    #  bool QFormLayout::hasHeightForWidth() const
    self.assertAnswer(one.hasHeightForWidth(), False)
    self.assertAnswer(other.hasHeightForWidth(), False)

  def test_height_for_width(self) -> None:
    """What 'heightForWidth' answers."""
    one, other = self.one, self.other
    #  int QFormLayout::heightForWidth(int width) const
    self.assertAnswer(one.heightForWidth(2), -1)
    self.assertAnswer(other.heightForWidth(3), -1)

  def test_expanding_directions(self) -> None:
    """What 'expandingDirections' answers."""
    one, other = self.one, self.other
    #  Qt::Orientations QFormLayout::expandingDirections() const
    self.assertAnswer(one.expandingDirections(), Qt.Orientations(0))
    self.assertAnswer(other.expandingDirections(), Qt.Orientations(0))

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  int QFormLayout::count() const
    self.assertAnswer(one.count(), 0)
    self.assertAnswer(other.count(), 0)

  def test_row_count(self) -> None:
    """What 'rowCount' answers."""
    one, other = self.one, self.other
    #  int QFormLayout::rowCount() const
    self.assertAnswer(one.rowCount(), 0)
    self.assertAnswer(other.rowCount(), 0)

  def test_set_field_growth_policy(self) -> None:
    """What 'setFieldGrowthPolicy' answers."""
    one, other = self.one, self.other
    #  void QFormLayout::setFieldGrowthPolicy(FieldGrowthPolicy policy)
    one.setFieldGrowthPolicy(
        QFormLayout.FieldGrowthPolicy.ExpandingFieldsGrow)
    self.assertAnswer(
        one.fieldGrowthPolicy(),
        QFormLayout.FieldGrowthPolicy.ExpandingFieldsGrow)
    other.setFieldGrowthPolicy(
        QFormLayout.FieldGrowthPolicy.AllNonFixedFieldsGrow)

  def test_set_row_wrap_policy(self) -> None:
    """What 'setRowWrapPolicy' answers."""
    one, other = self.one, self.other
    #  void QFormLayout::setRowWrapPolicy(RowWrapPolicy policy)
    one.setRowWrapPolicy(QFormLayout.RowWrapPolicy.WrapLongRows)
    self.assertAnswer(
        one.rowWrapPolicy(), QFormLayout.RowWrapPolicy.WrapLongRows)
    self.assertAnswer(one.hasHeightForWidth(), True)
    self.assertAnswer(one.totalSizeHint(), QSize(0, -1))
    other.setRowWrapPolicy(QFormLayout.RowWrapPolicy.WrapAllRows)
    self.assertAnswer(
        other.rowWrapPolicy(), QFormLayout.RowWrapPolicy.WrapAllRows)

  def test_set_label_alignment(self) -> None:
    """What 'setLabelAlignment' answers."""
    one, other = self.one, self.other
    #  void QFormLayout::setLabelAlignment(Qt::Alignment alignment)
    one.setLabelAlignment(Qt.Alignment.AlignLeft)
    other.setLabelAlignment(Qt.Alignment.AlignCenter)
    self.assertAnswer(other.labelAlignment(), Qt.Alignment.AlignCenter)

  def test_set_form_alignment(self) -> None:
    """What 'setFormAlignment' answers."""
    one, other = self.one, self.other
    #  void QFormLayout::setFormAlignment(Qt::Alignment alignment)
    one.setFormAlignment(Qt.Alignment.AlignLeft)
    self.assertAnswer(one.formAlignment(), Qt.Alignment.AlignLeft)
    other.setFormAlignment(Qt.Alignment.AlignCenter)
    self.assertAnswer(other.formAlignment(), Qt.Alignment.AlignCenter)

  def test_set_horizontal_spacing(self) -> None:
    """What 'setHorizontalSpacing' answers."""
    one, other = self.one, self.other
    #  void QFormLayout::setHorizontalSpacing(int spacing)
    one.setHorizontalSpacing(2)
    self.assertAnswer(one.horizontalSpacing(), 2)
    other.setHorizontalSpacing(3)
    self.assertAnswer(other.horizontalSpacing(), 3)

  def test_set_vertical_spacing(self) -> None:
    """What 'setVerticalSpacing' answers."""
    one, other = self.one, self.other
    #  void QFormLayout::setVerticalSpacing(int spacing)
    one.setVerticalSpacing(2)
    self.assertAnswer(one.verticalSpacing(), 2)
    other.setVerticalSpacing(3)
    self.assertAnswer(other.verticalSpacing(), 3)

  def test_set_spacing(self) -> None:
    """What 'setSpacing' answers."""
    one, other = self.one, self.other
    #  void QFormLayout::setSpacing(int a0)
    one.setSpacing(2)
    self.assertAnswer(one.horizontalSpacing(), 2)
    self.assertAnswer(one.verticalSpacing(), 2)
    self.assertAnswer(one.spacing(), 2)
    other.setSpacing(3)
    self.assertAnswer(other.horizontalSpacing(), 3)
    self.assertAnswer(other.verticalSpacing(), 3)
    self.assertAnswer(other.spacing(), 3)

  def test_set_item(self) -> None:
    """What 'setItem' answers."""
    one, other = self.one, self.other
    #  void QFormLayout::setItem(int row, ItemRole role, QLayoutItem *item)
    item = QSpacerItem(40, 30)
    one.setItem(2, QFormLayout.ItemRole.FieldRole, item)
    self.assertAnswer(one.minimumSize(), QSize(39, 30))
    self.assertAnswer(one.sizeHint(), QSize(39, 30))
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(one.rowCount(), 3)
    self.assertAnswer(one.totalMinimumSize(), QSize(39, 30))
    self.assertAnswer(one.totalSizeHint(), QSize(39, 30))
    item2 = QSpacerItem(25, 15)
    other.setItem(3, QFormLayout.ItemRole.SpanningRole, item2)
    self.assertAnswer(other.minimumSize(), QSize(25, 15))
    self.assertAnswer(other.sizeHint(), QSize(25, 15))
    self.assertAnswer(other.count(), 1)
    self.assertAnswer(other.rowCount(), 4)
    self.assertAnswer(other.totalMinimumSize(), QSize(25, 15))
    self.assertAnswer(other.totalSizeHint(), QSize(25, 15))

  def test_set_widget(self) -> None:
    """What 'setWidget' answers."""
    one, other = self.one, self.other
    #  void QFormLayout::setWidget(int row, ItemRole role, QWidget *widget)
    widget = QWidget()
    one.setWidget(2, QFormLayout.ItemRole.FieldRole, widget)
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(one.rowCount(), 3)
    widget2 = QWidget()
    other.setWidget(3, QFormLayout.ItemRole.SpanningRole, widget2)
    self.assertAnswer(other.count(), 1)
    self.assertAnswer(other.rowCount(), 4)

  def test_set_layout(self) -> None:
    """What 'setLayout' answers."""
    one, other = self.one, self.other
    #  void QFormLayout::setLayout(int row, ItemRole role, QLayout *layout)
    layout = QHBoxLayout()
    one.setLayout(2, QFormLayout.ItemRole.FieldRole, layout)
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(one.rowCount(), 3)
    self.assertEqual(len(one.children()), 1)
    layout2 = QHBoxLayout()
    other.setLayout(3, QFormLayout.ItemRole.SpanningRole, layout2)
    self.assertAnswer(other.count(), 1)
    self.assertAnswer(other.rowCount(), 4)
    self.assertEqual(len(other.children()), 1)

  def test_set_row_visible(self) -> None:
    """What 'setRowVisible' answers."""
    one, other = self.one, self.other
    #  void QFormLayout::setRowVisible(QWidget *widget, bool on)
    widget = QWidget()
    one.setRowVisible(widget, True)
    widget2 = QWidget()
    other.setRowVisible(widget2, False)
    #  void QFormLayout::setRowVisible(QLayout *layout, bool on)
    layout = QHBoxLayout()
    one.setRowVisible(layout, True)
    layout2 = QHBoxLayout()
    other.setRowVisible(layout2, False)

  def test_set_geometry(self) -> None:
    """What 'setGeometry' answers."""
    one, other = self.one, self.other
    #  void QFormLayout::setGeometry(const QRect &rect)
    one.setGeometry(QRect(2, 3, 40, 30))
    self.assertAnswer(one.contentsRect(), QRect(2, 3, 40, 30))
    self.assertAnswer(one.geometry(), QRect(2, 3, 40, 30))
    other.setGeometry(QRect(-5, 10, 25, 15))
    self.assertAnswer(other.contentsRect(), QRect(-5, 10, 25, 15))
    self.assertAnswer(other.geometry(), QRect(-5, 10, 25, 15))

  def test_made(self) -> None:
    """What a new QFormLayout answers."""
    #  QFormLayout::QFormLayout(QWidget *parent)
    parent = QWidget()
    made = QFormLayout(parent)
    self.assertAnswer(made.horizontalSpacing(), 6)
    self.assertAnswer(made.verticalSpacing(), 6)
    self.assertAnswer(made.spacing(), 6)
    self.assertAnswer(made.minimumSize(), QSize(22, 22))
    self.assertAnswer(made.sizeHint(), QSize(22, 22))
    self.assertAnswer(made.contentsMargins(), QMargins(11, 11, 11, 11))
    self.assertAnswer(made.contentsRect(), QRect(11, 11, -22, -22))
    self.assertAnswer(made.totalMinimumSize(), QSize(22, 22))
    self.assertAnswer(made.totalSizeHint(), QSize(22, 22))
    parent2 = QWidget()
    made = QFormLayout(parent2)
    self.assertAnswer(made.horizontalSpacing(), 6)
    self.assertAnswer(made.verticalSpacing(), 6)
    self.assertAnswer(made.spacing(), 6)
    self.assertAnswer(made.minimumSize(), QSize(22, 22))
    self.assertAnswer(made.sizeHint(), QSize(22, 22))
    self.assertAnswer(made.contentsMargins(), QMargins(11, 11, 11, 11))
    self.assertAnswer(made.contentsRect(), QRect(11, 11, -22, -22))
    self.assertAnswer(made.totalMinimumSize(), QSize(22, 22))
    self.assertAnswer(made.totalSizeHint(), QSize(22, 22))
    made = QFormLayout()

  def test_add_row(self) -> None:
    """What 'addRow' answers."""
    one, other = self.one, self.other
    #  void QFormLayout::addRow(QWidget *label, QWidget *field)
    label = QWidget()
    field = QWidget()
    one.addRow(label, field)
    self.assertAnswer(one.count(), 2)
    self.assertAnswer(one.rowCount(), 1)
    label2 = QWidget()
    field2 = QWidget()
    other.addRow(label2, field2)
    self.assertAnswer(other.count(), 2)
    self.assertAnswer(other.rowCount(), 1)
    #  void QFormLayout::addRow(QWidget *label, QLayout *field)
    label3 = QWidget()
    field3 = QHBoxLayout()
    one.addRow(label3, field3)
    self.assertAnswer(one.count(), 4)
    self.assertAnswer(one.rowCount(), 2)
    self.assertEqual(len(one.children()), 1)
    label4 = QWidget()
    field4 = QHBoxLayout()
    other.addRow(label4, field4)
    self.assertAnswer(other.count(), 4)
    self.assertAnswer(other.rowCount(), 2)
    self.assertEqual(len(other.children()), 1)
    #  void QFormLayout::addRow(const QString &labelText, QWidget *field)
    field5 = QWidget()
    one.addRow('Hello World', field5)
    self.assertAnswer(one.count(), 6)
    self.assertAnswer(one.rowCount(), 3)
    self.assertAnswer(
        one.controlTypes(),
        QSizePolicy.ControlTypes.DefaultType |
        QSizePolicy.ControlTypes.Label)
    field6 = QWidget()
    other.addRow('abcdefgh', field6)
    self.assertAnswer(other.count(), 6)
    self.assertAnswer(other.rowCount(), 3)
    self.assertAnswer(
        other.controlTypes(),
        QSizePolicy.ControlTypes.DefaultType |
        QSizePolicy.ControlTypes.Label)
    #  void QFormLayout::addRow(const QString &labelText, QLayout *field)
    field7 = QHBoxLayout()
    one.addRow('Hello World', field7)
    self.assertAnswer(one.count(), 8)
    self.assertAnswer(one.rowCount(), 4)
    self.assertEqual(len(one.children()), 2)
    field8 = QHBoxLayout()
    other.addRow('abcdefgh', field8)
    self.assertAnswer(other.count(), 8)
    self.assertAnswer(other.rowCount(), 4)
    self.assertEqual(len(other.children()), 2)
    #  void QFormLayout::addRow(QWidget *widget)
    widget = QWidget()
    one.addRow(widget)
    self.assertAnswer(one.count(), 9)
    self.assertAnswer(one.rowCount(), 5)
    widget2 = QWidget()
    other.addRow(widget2)
    self.assertAnswer(other.count(), 9)
    self.assertAnswer(other.rowCount(), 5)
    #  void QFormLayout::addRow(QLayout *layout)
    layout = QHBoxLayout()
    one.addRow(layout)
    self.assertAnswer(one.count(), 10)
    self.assertAnswer(one.rowCount(), 6)
    self.assertEqual(len(one.children()), 3)
    layout2 = QHBoxLayout()
    other.addRow(layout2)
    self.assertAnswer(other.count(), 10)
    self.assertAnswer(other.rowCount(), 6)
    self.assertEqual(len(other.children()), 3)

  def test_insert_row(self) -> None:
    """What 'insertRow' answers."""
    one, other = self.one, self.other
    #  void QFormLayout::insertRow(int row, QWidget *label, QWidget *field)
    label = QWidget()
    field = QWidget()
    one.insertRow(2, label, field)
    self.assertAnswer(one.count(), 2)
    self.assertAnswer(one.rowCount(), 1)
    label2 = QWidget()
    field2 = QWidget()
    other.insertRow(3, label2, field2)
    self.assertAnswer(other.count(), 2)
    self.assertAnswer(other.rowCount(), 1)
    #  void QFormLayout::insertRow(int row, QWidget *label, QLayout *field)
    label3 = QWidget()
    field3 = QHBoxLayout()
    one.insertRow(2, label3, field3)
    self.assertAnswer(one.count(), 4)
    self.assertAnswer(one.rowCount(), 2)
    self.assertEqual(len(one.children()), 1)
    label4 = QWidget()
    field4 = QHBoxLayout()
    other.insertRow(3, label4, field4)
    self.assertAnswer(other.count(), 4)
    self.assertAnswer(other.rowCount(), 2)
    self.assertEqual(len(other.children()), 1)
    #  void QFormLayout::insertRow(int row, const QString &labelText, QWidget
    #      *field)
    field5 = QWidget()
    one.insertRow(2, 'Hello World', field5)
    self.assertAnswer(one.count(), 6)
    self.assertAnswer(one.rowCount(), 3)
    self.assertAnswer(
        one.controlTypes(),
        QSizePolicy.ControlTypes.DefaultType |
        QSizePolicy.ControlTypes.Label)
    field6 = QWidget()
    other.insertRow(3, 'abcdefgh', field6)
    self.assertAnswer(other.count(), 6)
    self.assertAnswer(other.rowCount(), 3)
    self.assertAnswer(
        other.controlTypes(),
        QSizePolicy.ControlTypes.DefaultType |
        QSizePolicy.ControlTypes.Label)
    #  void QFormLayout::insertRow(int row, const QString &labelText, QLayout
    #      *field)
    field7 = QHBoxLayout()
    one.insertRow(2, 'Hello World', field7)
    self.assertAnswer(one.count(), 8)
    self.assertAnswer(one.rowCount(), 4)
    self.assertEqual(len(one.children()), 2)
    field8 = QHBoxLayout()
    other.insertRow(3, 'abcdefgh', field8)
    self.assertAnswer(other.count(), 8)
    self.assertAnswer(other.rowCount(), 4)
    self.assertEqual(len(other.children()), 2)
    #  void QFormLayout::insertRow(int row, QWidget *widget)
    widget = QWidget()
    one.insertRow(2, widget)
    self.assertAnswer(one.count(), 9)
    self.assertAnswer(one.rowCount(), 5)
    widget2 = QWidget()
    other.insertRow(3, widget2)
    self.assertAnswer(other.count(), 9)
    self.assertAnswer(other.rowCount(), 5)
    #  void QFormLayout::insertRow(int row, QLayout *layout)
    layout = QHBoxLayout()
    one.insertRow(2, layout)
    self.assertAnswer(one.count(), 10)
    self.assertAnswer(one.rowCount(), 6)
    self.assertEqual(len(one.children()), 3)
    layout2 = QHBoxLayout()
    other.insertRow(3, layout2)
    self.assertAnswer(other.count(), 10)
    self.assertAnswer(other.rowCount(), 6)
    self.assertEqual(len(other.children()), 3)

  def test_remove_row(self) -> None:
    """What 'removeRow' answers."""
    one, other = self.one, self.other
    #  void QFormLayout::removeRow(int row)
    one.removeRow(2)
    other.removeRow(3)
    #  void QFormLayout::removeRow(QWidget *widget)
    widget = QWidget()
    one.removeRow(widget)
    widget2 = QWidget()
    other.removeRow(widget2)
    #  void QFormLayout::removeRow(QLayout *layout)
    layout = QHBoxLayout()
    one.removeRow(layout)
    layout2 = QHBoxLayout()
    other.removeRow(layout2)

  def test_take_row(self) -> None:
    """What 'takeRow' answers."""
    one, other = self.one, self.other
    #  TakeRowResult QFormLayout::takeRow(int row)
    one.takeRow(2)
    other.takeRow(3)
    #  TakeRowResult QFormLayout::takeRow(QWidget *widget)
    widget = QWidget()
    one.takeRow(widget)
    widget2 = QWidget()
    other.takeRow(widget2)
    #  TakeRowResult QFormLayout::takeRow(QLayout *layout)
    layout = QHBoxLayout()
    one.takeRow(layout)
    layout2 = QHBoxLayout()
    other.takeRow(layout2)

  def test_add_item(self) -> None:
    """What 'addItem' answers."""
    one, other = self.one, self.other
    #  void QFormLayout::addItem(QLayoutItem *item)
    item = QSpacerItem(40, 30)
    one.addItem(item)
    self.assertAnswer(one.minimumSize(), QSize(39, 30))
    self.assertAnswer(one.sizeHint(), QSize(39, 30))
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(one.rowCount(), 1)
    self.assertAnswer(one.totalMinimumSize(), QSize(39, 30))
    self.assertAnswer(one.totalSizeHint(), QSize(39, 30))
    item2 = QSpacerItem(25, 15)
    other.addItem(item2)
    self.assertAnswer(other.minimumSize(), QSize(24, 15))
    self.assertAnswer(other.sizeHint(), QSize(24, 15))
    self.assertAnswer(other.count(), 1)
    self.assertAnswer(other.rowCount(), 1)
    self.assertAnswer(other.totalMinimumSize(), QSize(24, 15))
    self.assertAnswer(other.totalSizeHint(), QSize(24, 15))

  def test_take_at(self) -> None:
    """What 'takeAt' answers."""
    one, other = self.one, self.other
    #  QLayoutItem *QFormLayout::takeAt(int index)
    self.assertIsNone(one.takeAt(2))
    self.assertIsNone(other.takeAt(3))

  def test_invalidate(self) -> None:
    """What 'invalidate' answers."""
    one, other = self.one, self.other
    #  void QFormLayout::invalidate()
    one.invalidate()
    other.invalidate()

class TestQFormLayoutOfQt(TestQFormLayout):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
