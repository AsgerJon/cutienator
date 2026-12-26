"""
TestQAbstractAxis asks each function of QAbstractAxis what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import Qt
from cutienator.QtGraphs import QAbstractAxis, QBarCategoryAxis
from cutienator.QtGui import QColor, QFont, QGuiApplication

from tests.charon_test import CharonTest


class TestQAbstractAxis(CharonTest):
  """The functions of QAbstractAxis."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QBarCategoryAxis()
    self.other = QBarCategoryAxis()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QAbstractAxis::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QAbstractAxis.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QAbstractAxis.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAbstractAxis.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAbstractAxis.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QAbstractAxis::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  AxisType QAbstractAxis::type() const
    self.assertAnswer(one.type(), QAbstractAxis.AxisType.BarCategory)
    self.assertAnswer(other.type(), QAbstractAxis.AxisType.BarCategory)

  def test_is_visible(self) -> None:
    """What 'isVisible' answers."""
    one, other = self.one, self.other
    #  bool QAbstractAxis::isVisible() const
    self.assertAnswer(one.isVisible(), True)
    self.assertAnswer(other.isVisible(), True)

  def test_is_line_visible(self) -> None:
    """What 'isLineVisible' answers."""
    one, other = self.one, self.other
    #  bool QAbstractAxis::isLineVisible() const
    self.assertAnswer(one.isLineVisible(), True)
    self.assertAnswer(other.isLineVisible(), True)

  def test_is_grid_visible(self) -> None:
    """What 'isGridVisible' answers."""
    one, other = self.one, self.other
    #  bool QAbstractAxis::isGridVisible() const
    self.assertAnswer(one.isGridVisible(), True)
    self.assertAnswer(other.isGridVisible(), True)

  def test_is_sub_grid_visible(self) -> None:
    """What 'isSubGridVisible' answers."""
    one, other = self.one, self.other
    #  bool QAbstractAxis::isSubGridVisible() const
    self.assertAnswer(one.isSubGridVisible(), True)
    self.assertAnswer(other.isSubGridVisible(), True)

  def test_labels_visible(self) -> None:
    """What 'labelsVisible' answers."""
    one, other = self.one, self.other
    #  bool QAbstractAxis::labelsVisible() const
    self.assertAnswer(one.labelsVisible(), True)
    self.assertAnswer(other.labelsVisible(), True)

  def test_labels_angle(self) -> None:
    """What 'labelsAngle' answers."""
    one, other = self.one, self.other
    #  qreal QAbstractAxis::labelsAngle() const
    self.assertAnswer(one.labelsAngle(), 0.0)
    self.assertAnswer(other.labelsAngle(), 0.0)

  def test_label_delegate(self) -> None:
    """What 'labelDelegate' answers."""
    one, other = self.one, self.other
    #  QQmlComponent *QAbstractAxis::labelDelegate() const
    self.assertIsNone(one.labelDelegate())
    self.assertIsNone(other.labelDelegate())

  def test_is_title_visible(self) -> None:
    """What 'isTitleVisible' answers."""
    one, other = self.one, self.other
    #  bool QAbstractAxis::isTitleVisible() const
    self.assertAnswer(one.isTitleVisible(), True)
    self.assertAnswer(other.isTitleVisible(), True)

  def test_title_color(self) -> None:
    """What 'titleColor' answers."""
    one, other = self.one, self.other
    #  QColor QAbstractAxis::titleColor() const
    self.assertAnswer(one.titleColor(), QColor())
    self.assertAnswer(other.titleColor(), QColor())

  def test_title_text(self) -> None:
    """What 'titleText' answers."""
    one, other = self.one, self.other
    #  QString QAbstractAxis::titleText() const
    self.assertAnswer(one.titleText(), '')
    self.assertAnswer(other.titleText(), '')

  def test_alignment(self) -> None:
    """What 'alignment' answers."""
    one, other = self.one, self.other
    #  Qt::Alignment QAbstractAxis::alignment() const
    self.assertAnswer(one.alignment(), Qt.Alignment.AlignAbsolute)
    self.assertAnswer(other.alignment(), Qt.Alignment.AlignAbsolute)

  def test_text_elide_mode(self) -> None:
    """What 'textElideMode' answers."""
    one, other = self.one, self.other
    #  Qt::TextElideMode QAbstractAxis::textElideMode() const
    self.assertAnswer(one.textElideMode(), Qt.TextElideMode.ElideNone)
    self.assertAnswer(other.textElideMode(), Qt.TextElideMode.ElideNone)

  def test_sub_color(self) -> None:
    """What 'subColor' answers."""
    one, other = self.one, self.other
    #  QColor QAbstractAxis::subColor() const
    self.assertAnswer(one.subColor(), QColor())
    self.assertAnswer(other.subColor(), QColor())

  def test_color(self) -> None:
    """What 'color' answers."""
    one, other = self.one, self.other
    #  QColor QAbstractAxis::color() const
    self.assertAnswer(one.color(), QColor())
    self.assertAnswer(other.color(), QColor())

  def test_set_visible(self) -> None:
    """What 'setVisible' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::setVisible(bool visible)
    one.setVisible(True)
    other.setVisible(False)
    self.assertAnswer(other.isVisible(), False)
    one.setVisible()

  def test_set_line_visible(self) -> None:
    """What 'setLineVisible' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::setLineVisible(bool visible)
    one.setLineVisible(True)
    other.setLineVisible(False)
    self.assertAnswer(other.isLineVisible(), False)
    one.setLineVisible()

  def test_set_grid_visible(self) -> None:
    """What 'setGridVisible' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::setGridVisible(bool visible)
    one.setGridVisible(True)
    other.setGridVisible(False)
    self.assertAnswer(other.isGridVisible(), False)
    one.setGridVisible()

  def test_set_sub_grid_visible(self) -> None:
    """What 'setSubGridVisible' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::setSubGridVisible(bool visible)
    one.setSubGridVisible(True)
    other.setSubGridVisible(False)
    self.assertAnswer(other.isSubGridVisible(), False)
    one.setSubGridVisible()

  def test_set_labels_visible(self) -> None:
    """What 'setLabelsVisible' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::setLabelsVisible(bool visible)
    one.setLabelsVisible(True)
    other.setLabelsVisible(False)
    self.assertAnswer(other.labelsVisible(), False)
    one.setLabelsVisible()

  def test_set_labels_angle(self) -> None:
    """What 'setLabelsAngle' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::setLabelsAngle(qreal angle)
    one.setLabelsAngle(1.5)
    self.assertAnswer(one.labelsAngle(), 1.5)
    other.setLabelsAngle(0.25)
    self.assertAnswer(other.labelsAngle(), 0.25)

  def test_set_title_visible(self) -> None:
    """What 'setTitleVisible' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::setTitleVisible(bool visible)
    one.setTitleVisible(True)
    other.setTitleVisible(False)
    self.assertAnswer(other.isTitleVisible(), False)
    one.setTitleVisible()

  def test_set_title_color(self) -> None:
    """What 'setTitleColor' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::setTitleColor(QColor color)
    one.setTitleColor(QColor(12, 34, 56))
    self.assertAnswer(one.titleColor(), QColor(12, 34, 56, 255))
    other.setTitleColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.titleColor(), QColor(200, 100, 50, 128))

  def test_set_title_font(self) -> None:
    """What 'setTitleFont' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::setTitleFont(const QFont &font)
    one.setTitleFont(QFont('Hello World', 12))
    self.assertAnswer(one.titleFont(), QFont('Hello World', 12, 400, False))
    other.setTitleFont(QFont('abcdefgh', 9, 75))
    self.assertAnswer(other.titleFont(), QFont('abcdefgh', 9, 75, False))

  def test_set_title_text(self) -> None:
    """What 'setTitleText' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::setTitleText(const QString &title)
    one.setTitleText('Hello World')
    self.assertAnswer(one.titleText(), 'Hello World')
    other.setTitleText('abcdefgh')
    self.assertAnswer(other.titleText(), 'abcdefgh')

  def test_set_alignment(self) -> None:
    """What 'setAlignment' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::setAlignment(Qt::Alignment alignment)
    one.setAlignment(Qt.Alignment.AlignLeft)
    self.assertAnswer(one.alignment(), Qt.Alignment.AlignLeft)
    other.setAlignment(Qt.Alignment.AlignCenter)

  def test_set_text_elide_mode(self) -> None:
    """What 'setTextElideMode' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::setTextElideMode(Qt::TextElideMode elideMode)
    one.setTextElideMode(Qt.TextElideMode.ElideRight)
    self.assertAnswer(one.textElideMode(), Qt.TextElideMode.ElideRight)
    other.setTextElideMode(Qt.TextElideMode.ElideNone)

  def test_set_sub_color(self) -> None:
    """What 'setSubColor' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::setSubColor(QColor color)
    one.setSubColor(QColor(12, 34, 56))
    self.assertAnswer(one.subColor(), QColor(12, 34, 56, 255))
    other.setSubColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.subColor(), QColor(200, 100, 50, 128))

  def test_set_color(self) -> None:
    """What 'setColor' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::setColor(QColor color)
    one.setColor(QColor(12, 34, 56))
    self.assertAnswer(one.color(), QColor(12, 34, 56, 255))
    other.setColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.color(), QColor(200, 100, 50, 128))

  def test_show(self) -> None:
    """What 'show' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::show()
    one.show()
    other.show()

  def test_hide(self) -> None:
    """What 'hide' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::hide()
    one.hide()
    self.assertAnswer(one.isVisible(), False)
    other.hide()
    self.assertAnswer(other.isVisible(), False)

  def test_visible_changed(self) -> None:
    """What 'visibleChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::visibleChanged(bool visible)
    self.assertEmits(one.visibleChanged, (True,), (True,))
    self.assertEmits(other.visibleChanged, (False,), (False,))

  def test_line_visible_changed(self) -> None:
    """What 'lineVisibleChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::lineVisibleChanged(bool visible)
    self.assertEmits(one.lineVisibleChanged, (True,), (True,))
    self.assertEmits(other.lineVisibleChanged, (False,), (False,))

  def test_labels_visible_changed(self) -> None:
    """What 'labelsVisibleChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::labelsVisibleChanged(bool visible)
    self.assertEmits(one.labelsVisibleChanged, (True,), (True,))
    self.assertEmits(other.labelsVisibleChanged, (False,), (False,))

  def test_labels_angle_changed(self) -> None:
    """What 'labelsAngleChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::labelsAngleChanged(qreal angle)
    self.assertEmits(one.labelsAngleChanged, (1.5,), (1.5,))
    self.assertEmits(other.labelsAngleChanged, (0.25,), (0.25,))

  def test_label_delegate_changed(self) -> None:
    """What 'labelDelegateChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::labelDelegateChanged()
    self.assertEmits(one.labelDelegateChanged, (), ())
    self.assertEmits(other.labelDelegateChanged, (), ())

  def test_grid_visible_changed(self) -> None:
    """What 'gridVisibleChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::gridVisibleChanged(bool visible)
    self.assertEmits(one.gridVisibleChanged, (True,), (True,))
    self.assertEmits(other.gridVisibleChanged, (False,), (False,))

  def test_sub_grid_visible_changed(self) -> None:
    """What 'subGridVisibleChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::subGridVisibleChanged(bool visible)
    self.assertEmits(one.subGridVisibleChanged, (True,), (True,))
    self.assertEmits(other.subGridVisibleChanged, (False,), (False,))

  def test_title_text_changed(self) -> None:
    """What 'titleTextChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::titleTextChanged(const QString &title)
    self.assertEmits(
        one.titleTextChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.titleTextChanged, ('abcdefgh',), ('abcdefgh',))

  def test_title_color_changed(self) -> None:
    """What 'titleColorChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::titleColorChanged(QColor color)
    self.assertEmits(
        one.titleColorChanged,
        (QColor(12, 34, 56),),
        (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.titleColorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_title_visible_changed(self) -> None:
    """What 'titleVisibleChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::titleVisibleChanged(bool visible)
    self.assertEmits(one.titleVisibleChanged, (True,), (True,))
    self.assertEmits(other.titleVisibleChanged, (False,), (False,))

  def test_title_font_changed(self) -> None:
    """What 'titleFontChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::titleFontChanged(const QFont &font)
    self.assertEmits(
        one.titleFontChanged,
        (QFont('Hello World', 12),),
        (QFont('Hello World', 12, 400, False),))
    self.assertEmits(
        other.titleFontChanged,
        (QFont('abcdefgh', 9, 75),),
        (QFont('abcdefgh', 9, 75, False),))

  def test_alignment_changed(self) -> None:
    """What 'alignmentChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::alignmentChanged(Qt::Alignment alignment)
    self.assertEmits(
        one.alignmentChanged,
        (Qt.Alignment.AlignLeft,),
        (Qt.Alignment.AlignLeft,))
    self.assertEmits(
        other.alignmentChanged,
        (Qt.Alignment.AlignCenter,),
        (Qt.Alignment.AlignCenter,))

  def test_text_elide_mode_changed(self) -> None:
    """What 'textElideModeChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::textElideModeChanged(Qt::TextElideMode elideMode)
    self.assertEmits(
        one.textElideModeChanged,
        (Qt.TextElideMode.ElideRight,),
        (Qt.TextElideMode.ElideRight,))
    self.assertEmits(
        other.textElideModeChanged,
        (Qt.TextElideMode.ElideNone,),
        (Qt.TextElideMode.ElideNone,))

  def test_sub_color_changed(self) -> None:
    """What 'subColorChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::subColorChanged(QColor newColor)
    self.assertEmits(
        one.subColorChanged,
        (QColor(12, 34, 56),),
        (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.subColorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_color_changed(self) -> None:
    """What 'colorChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::colorChanged(QColor newColor)
    self.assertEmits(
        one.colorChanged, (QColor(12, 34, 56),), (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.colorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_update(self) -> None:
    """What 'update' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::update()
    self.assertEmits(one.update, (), ())
    self.assertEmits(other.update, (), ())

  def test_range_changed(self) -> None:
    """What 'rangeChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::rangeChanged(qreal min, qreal max)
    self.assertEmits(one.rangeChanged, (1.5, 0.25), (1.5, 0.25))
    self.assertEmits(other.rangeChanged, (0.25, 3.0), (0.25, 3.0))

class TestQAbstractAxisOfQt(TestQAbstractAxis):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
