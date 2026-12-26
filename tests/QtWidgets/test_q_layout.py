"""
TestQLayout asks each function of QLayout what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QChildEvent, QEvent, QMargins, QObject, QRect
from cutienator.QtCore import QSize, Qt
from cutienator.QtWidgets import QApplication, QHBoxLayout, QLayout
from cutienator.QtWidgets import QSizePolicy, QSpacerItem, QWidget

from tests.charon_test import CharonTest


class TestQLayout(CharonTest):
  """The functions of QLayout."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QHBoxLayout()
    self.other = QHBoxLayout()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QLayout::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QLayout.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QLayout.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QLayout.tr('Hello World'), 'Hello World')
    self.assertAnswer(QLayout.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_closest_acceptable_size(self) -> None:
    """What 'closestAcceptableSize' answers."""
    #  QSize QLayout::closestAcceptableSize(const QWidget *w, const QSize &s)
    w = QWidget()
    self.assertAnswer(
        QLayout.closestAcceptableSize(w, QSize(30, 20)), QSize(30, 20))
    w2 = QWidget()
    self.assertAnswer(
        QLayout.closestAcceptableSize(w2, QSize(7, 45)), QSize(7, 45))

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QLayout::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_spacing(self) -> None:
    """What 'spacing' answers."""
    one, other = self.one, self.other
    #  int QLayout::spacing() const
    self.assertAnswer(one.spacing(), -1)
    self.assertAnswer(other.spacing(), -1)

  def test_contents_margins(self) -> None:
    """What 'contentsMargins' answers."""
    one, other = self.one, self.other
    #  QMargins QLayout::contentsMargins() const
    self.assertAnswer(one.contentsMargins(), QMargins(0, 0, 0, 0))
    self.assertAnswer(other.contentsMargins(), QMargins(0, 0, 0, 0))

  def test_contents_rect(self) -> None:
    """What 'contentsRect' answers."""
    one, other = self.one, self.other
    #  QRect QLayout::contentsRect() const
    self.assertAnswer(one.contentsRect(), QRect(0, 0, 0, 0))
    self.assertAnswer(other.contentsRect(), QRect(0, 0, 0, 0))

  def test_size_constraint(self) -> None:
    """What 'sizeConstraint' answers."""
    one, other = self.one, self.other
    #  SizeConstraint QLayout::sizeConstraint() const
    self.assertAnswer(
        one.sizeConstraint(), QLayout.SizeConstraint.SetDefaultConstraint)
    self.assertAnswer(
        other.sizeConstraint(), QLayout.SizeConstraint.SetDefaultConstraint)

  def test_horizontal_size_constraint(self) -> None:
    """What 'horizontalSizeConstraint' answers."""
    one, other = self.one, self.other
    #  SizeConstraint QLayout::horizontalSizeConstraint() const
    self.assertAnswer(
        one.horizontalSizeConstraint(),
        QLayout.SizeConstraint.SetDefaultConstraint)
    self.assertAnswer(
        other.horizontalSizeConstraint(),
        QLayout.SizeConstraint.SetDefaultConstraint)

  def test_vertical_size_constraint(self) -> None:
    """What 'verticalSizeConstraint' answers."""
    one, other = self.one, self.other
    #  SizeConstraint QLayout::verticalSizeConstraint() const
    self.assertAnswer(
        one.verticalSizeConstraint(),
        QLayout.SizeConstraint.SetDefaultConstraint)
    self.assertAnswer(
        other.verticalSizeConstraint(),
        QLayout.SizeConstraint.SetDefaultConstraint)

  def test_menu_bar(self) -> None:
    """What 'menuBar' answers."""
    one, other = self.one, self.other
    #  QWidget *QLayout::menuBar() const
    self.assertIsNone(one.menuBar())
    self.assertIsNone(other.menuBar())

  def test_parent_widget(self) -> None:
    """What 'parentWidget' answers."""
    one, other = self.one, self.other
    #  QWidget *QLayout::parentWidget() const
    self.assertIsNone(one.parentWidget())
    self.assertIsNone(other.parentWidget())

  def test_geometry(self) -> None:
    """What 'geometry' answers."""
    one, other = self.one, self.other
    #  QRect QLayout::geometry() const
    self.assertAnswer(one.geometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(other.geometry(), QRect(0, 0, 0, 0))

  def test_expanding_directions(self) -> None:
    """What 'expandingDirections' answers."""
    one, other = self.one, self.other
    #  Qt::Orientations QLayout::expandingDirections() const
    self.assertAnswer(one.expandingDirections(), Qt.Orientations(0))
    self.assertAnswer(other.expandingDirections(), Qt.Orientations(0))

  def test_minimum_size(self) -> None:
    """What 'minimumSize' answers."""
    one, other = self.one, self.other
    #  QSize QLayout::minimumSize() const
    self.assertAnswer(one.minimumSize(), QSize(0, 0))
    self.assertAnswer(other.minimumSize(), QSize(0, 0))

  def test_maximum_size(self) -> None:
    """What 'maximumSize' answers."""
    one, other = self.one, self.other
    #  QSize QLayout::maximumSize() const
    self.assertAnswer(one.maximumSize(), QSize(0, 524287))
    self.assertAnswer(other.maximumSize(), QSize(0, 524287))

  def test_item_at(self) -> None:
    """What 'itemAt' answers."""
    one, other = self.one, self.other
    #  QLayoutItem *QLayout::itemAt(int index) const
    self.assertIsNone(one.itemAt(2))
    self.assertIsNone(other.itemAt(3))

  def test_index_of(self) -> None:
    """What 'indexOf' answers."""
    one, other = self.one, self.other
    #  int QLayout::indexOf(const QWidget *a0) const
    a0 = QWidget()
    self.assertAnswer(one.indexOf(a0), -1)
    a02 = QWidget()
    self.assertAnswer(other.indexOf(a02), -1)
    #  int QLayout::indexOf(const QLayoutItem *a0) const
    a03 = QSpacerItem(40, 30)
    self.assertAnswer(one.indexOf(a03), -1)
    a04 = QSpacerItem(25, 15)
    self.assertAnswer(other.indexOf(a04), -1)

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  int QLayout::count() const
    self.assertAnswer(one.count(), 0)
    self.assertAnswer(other.count(), 0)

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other = self.one, self.other
    #  bool QLayout::isEmpty() const
    self.assertAnswer(one.isEmpty(), True)
    self.assertAnswer(other.isEmpty(), True)

  def test_control_types(self) -> None:
    """What 'controlTypes' answers."""
    one, other = self.one, self.other
    #  QSizePolicy::ControlTypes QLayout::controlTypes() const
    self.assertAnswer(
        one.controlTypes(), QSizePolicy.ControlTypes.DefaultType)
    self.assertAnswer(
        other.controlTypes(), QSizePolicy.ControlTypes.DefaultType)

  def test_total_minimum_height_for_width(self) -> None:
    """What 'totalMinimumHeightForWidth' answers."""
    one, other = self.one, self.other
    #  int QLayout::totalMinimumHeightForWidth(int w) const
    self.assertAnswer(one.totalMinimumHeightForWidth(2), -1)
    self.assertAnswer(other.totalMinimumHeightForWidth(3), -1)

  def test_total_height_for_width(self) -> None:
    """What 'totalHeightForWidth' answers."""
    one, other = self.one, self.other
    #  int QLayout::totalHeightForWidth(int w) const
    self.assertAnswer(one.totalHeightForWidth(2), -1)
    self.assertAnswer(other.totalHeightForWidth(3), -1)

  def test_total_minimum_size(self) -> None:
    """What 'totalMinimumSize' answers."""
    one, other = self.one, self.other
    #  QSize QLayout::totalMinimumSize() const
    self.assertAnswer(one.totalMinimumSize(), QSize(0, 0))
    self.assertAnswer(other.totalMinimumSize(), QSize(0, 0))

  def test_total_maximum_size(self) -> None:
    """What 'totalMaximumSize' answers."""
    one, other = self.one, self.other
    #  QSize QLayout::totalMaximumSize() const
    self.assertAnswer(one.totalMaximumSize(), QSize(0, 524287))
    self.assertAnswer(other.totalMaximumSize(), QSize(0, 524287))

  def test_total_size_hint(self) -> None:
    """What 'totalSizeHint' answers."""
    one, other = self.one, self.other
    #  QSize QLayout::totalSizeHint() const
    self.assertAnswer(one.totalSizeHint(), QSize(0, 0))
    self.assertAnswer(other.totalSizeHint(), QSize(0, 0))

  def test_is_enabled(self) -> None:
    """What 'isEnabled' answers."""
    one, other = self.one, self.other
    #  bool QLayout::isEnabled() const
    self.assertAnswer(one.isEnabled(), True)
    self.assertAnswer(other.isEnabled(), True)

  def test_alignment_rect(self) -> None:
    """What 'alignmentRect' answers."""
    one, other = self.one, self.other
    #  QRect QLayout::alignmentRect(const QRect &a0) const
    self.assertAnswer(
        one.alignmentRect(QRect(2, 3, 40, 30)), QRect(2, 3, 0, 30))
    self.assertAnswer(
        other.alignmentRect(QRect(-5, 10, 25, 15)), QRect(-5, 10, 0, 15))

  def test_set_spacing(self) -> None:
    """What 'setSpacing' answers."""
    one, other = self.one, self.other
    #  void QLayout::setSpacing(int a0)
    one.setSpacing(2)
    self.assertAnswer(one.spacing(), 2)
    other.setSpacing(3)
    self.assertAnswer(other.spacing(), 3)

  def test_set_contents_margins(self) -> None:
    """What 'setContentsMargins' answers."""
    one, other = self.one, self.other
    #  void QLayout::setContentsMargins(int left, int top, int right, int
    #      bottom)
    one.setContentsMargins(2, 3, 5, 7)
    self.assertAnswer(one.contentsMargins(), QMargins(2, 3, 5, 7))
    self.assertAnswer(one.contentsRect(), QRect(2, 3, -7, -10))
    self.assertAnswer(one.minimumSize(), QSize(7, 10))
    self.assertAnswer(one.maximumSize(), QSize(7, 524287))
    self.assertAnswer(one.totalMinimumSize(), QSize(7, 10))
    self.assertAnswer(one.totalMaximumSize(), QSize(7, 524287))
    self.assertAnswer(one.totalSizeHint(), QSize(7, 10))
    self.assertAnswer(one.sizeHint(), QSize(7, 10))
    other.setContentsMargins(3, 5, 7, 2)
    self.assertAnswer(other.contentsMargins(), QMargins(3, 5, 7, 2))
    self.assertAnswer(other.contentsRect(), QRect(3, 5, -10, -7))
    self.assertAnswer(other.minimumSize(), QSize(10, 7))
    self.assertAnswer(other.maximumSize(), QSize(10, 524287))
    self.assertAnswer(other.totalMinimumSize(), QSize(10, 7))
    self.assertAnswer(other.totalMaximumSize(), QSize(10, 524287))
    self.assertAnswer(other.totalSizeHint(), QSize(10, 7))
    self.assertAnswer(other.sizeHint(), QSize(10, 7))
    #  void QLayout::setContentsMargins(const QMargins &margins)
    one.setContentsMargins(QMargins(1, 2, 3, 4))
    self.assertAnswer(one.contentsMargins(), QMargins(1, 2, 3, 4))
    self.assertAnswer(one.contentsRect(), QRect(1, 2, -4, -6))
    self.assertAnswer(one.minimumSize(), QSize(4, 6))
    self.assertAnswer(one.maximumSize(), QSize(4, 524287))
    self.assertAnswer(one.totalMinimumSize(), QSize(4, 6))
    self.assertAnswer(one.totalMaximumSize(), QSize(4, 524287))
    self.assertAnswer(one.totalSizeHint(), QSize(4, 6))
    self.assertAnswer(one.sizeHint(), QSize(4, 6))
    other.setContentsMargins(QMargins(9, 7, 5, 6))
    self.assertAnswer(other.contentsMargins(), QMargins(9, 7, 5, 6))
    self.assertAnswer(other.contentsRect(), QRect(9, 7, -14, -13))
    self.assertAnswer(other.minimumSize(), QSize(14, 13))
    self.assertAnswer(other.maximumSize(), QSize(14, 524287))
    self.assertAnswer(other.totalMinimumSize(), QSize(14, 13))
    self.assertAnswer(other.totalMaximumSize(), QSize(14, 524287))
    self.assertAnswer(other.totalSizeHint(), QSize(14, 13))
    self.assertAnswer(other.sizeHint(), QSize(14, 13))

  def test_set_alignment(self) -> None:
    """What 'setAlignment' answers."""
    one, other = self.one, self.other
    #  bool QLayout::setAlignment(QWidget *w, Qt::Alignment alignment)
    w = QWidget()
    self.assertAnswer(one.setAlignment(w, Qt.Alignment.AlignLeft), False)
    w2 = QWidget()
    self.assertAnswer(
        other.setAlignment(w2, Qt.Alignment.AlignCenter), False)
    w3 = QWidget()
    self.assertAnswer(one.setAlignment(w3, Qt.Alignment.AlignTop), False)
    w4 = QWidget()
    self.assertAnswer(
        other.setAlignment(w4, Qt.Alignment.AlignAbsolute), False)
    #  bool QLayout::setAlignment(QLayout *l, Qt::Alignment alignment)
    l = QHBoxLayout()
    self.assertAnswer(one.setAlignment(l, Qt.Alignment.AlignLeft), False)
    l2 = QHBoxLayout()
    self.assertAnswer(
        other.setAlignment(l2, Qt.Alignment.AlignCenter), False)
    l3 = QHBoxLayout()
    self.assertAnswer(one.setAlignment(l3, Qt.Alignment.AlignTop), False)
    l4 = QHBoxLayout()
    self.assertAnswer(
        other.setAlignment(l4, Qt.Alignment.AlignAbsolute), False)

  def test_set_size_constraint(self) -> None:
    """What 'setSizeConstraint' answers."""
    one, other = self.one, self.other
    #  void QLayout::setSizeConstraint(SizeConstraint constraint)
    one.setSizeConstraint(QLayout.SizeConstraint.SetNoConstraint)
    self.assertAnswer(
        one.sizeConstraint(), QLayout.SizeConstraint.SetNoConstraint)
    self.assertAnswer(
        one.horizontalSizeConstraint(),
        QLayout.SizeConstraint.SetNoConstraint)
    self.assertAnswer(
        one.verticalSizeConstraint(), QLayout.SizeConstraint.SetNoConstraint)
    other.setSizeConstraint(QLayout.SizeConstraint.SetMinAndMaxSize)
    self.assertAnswer(
        other.sizeConstraint(), QLayout.SizeConstraint.SetMinAndMaxSize)
    self.assertAnswer(
        other.horizontalSizeConstraint(),
        QLayout.SizeConstraint.SetMinAndMaxSize)
    self.assertAnswer(
        other.verticalSizeConstraint(),
        QLayout.SizeConstraint.SetMinAndMaxSize)

  def test_set_size_constraints(self) -> None:
    """What 'setSizeConstraints' answers."""
    one, other = self.one, self.other
    #  void QLayout::setSizeConstraints(SizeConstraint horizontal,
    #      SizeConstraint vertical)
    one.setSizeConstraints(
        QLayout.SizeConstraint.SetNoConstraint,
        QLayout.SizeConstraint.SetMinAndMaxSize)
    self.assertAnswer(
        one.sizeConstraint(), QLayout.SizeConstraint.SetNoConstraint)
    self.assertAnswer(
        one.horizontalSizeConstraint(),
        QLayout.SizeConstraint.SetNoConstraint)
    self.assertAnswer(
        one.verticalSizeConstraint(),
        QLayout.SizeConstraint.SetMinAndMaxSize)
    other.setSizeConstraints(
        QLayout.SizeConstraint.SetMinAndMaxSize,
        QLayout.SizeConstraint.SetFixedSize)
    self.assertAnswer(
        other.sizeConstraint(), QLayout.SizeConstraint.SetMinAndMaxSize)
    self.assertAnswer(
        other.horizontalSizeConstraint(),
        QLayout.SizeConstraint.SetMinAndMaxSize)
    self.assertAnswer(
        other.verticalSizeConstraint(), QLayout.SizeConstraint.SetFixedSize)

  def test_set_horizontal_size_constraint(self) -> None:
    """What 'setHorizontalSizeConstraint' answers."""
    one, other = self.one, self.other
    #  void QLayout::setHorizontalSizeConstraint(SizeConstraint constraint)
    one.setHorizontalSizeConstraint(QLayout.SizeConstraint.SetNoConstraint)
    self.assertAnswer(
        one.sizeConstraint(), QLayout.SizeConstraint.SetNoConstraint)
    self.assertAnswer(
        one.horizontalSizeConstraint(),
        QLayout.SizeConstraint.SetNoConstraint)
    other.setHorizontalSizeConstraint(
        QLayout.SizeConstraint.SetMinAndMaxSize)
    self.assertAnswer(
        other.sizeConstraint(), QLayout.SizeConstraint.SetMinAndMaxSize)
    self.assertAnswer(
        other.horizontalSizeConstraint(),
        QLayout.SizeConstraint.SetMinAndMaxSize)

  def test_set_vertical_size_constraint(self) -> None:
    """What 'setVerticalSizeConstraint' answers."""
    one, other = self.one, self.other
    #  void QLayout::setVerticalSizeConstraint(SizeConstraint constraint)
    one.setVerticalSizeConstraint(QLayout.SizeConstraint.SetNoConstraint)
    self.assertAnswer(
        one.verticalSizeConstraint(), QLayout.SizeConstraint.SetNoConstraint)
    other.setVerticalSizeConstraint(QLayout.SizeConstraint.SetMinAndMaxSize)
    self.assertAnswer(
        other.verticalSizeConstraint(),
        QLayout.SizeConstraint.SetMinAndMaxSize)

  def test_set_menu_bar(self) -> None:
    """What 'setMenuBar' answers."""
    one, other = self.one, self.other
    #  void QLayout::setMenuBar(QWidget *w)
    w = QWidget()
    one.setMenuBar(w)
    w2 = QWidget()
    other.setMenuBar(w2)

  def test_set_geometry(self) -> None:
    """What 'setGeometry' answers."""
    one, other = self.one, self.other
    #  void QLayout::setGeometry(const QRect &a0)
    one.setGeometry(QRect(2, 3, 40, 30))
    self.assertAnswer(one.contentsRect(), QRect(2, 3, 40, 30))
    self.assertAnswer(one.geometry(), QRect(2, 3, 40, 30))
    other.setGeometry(QRect(-5, 10, 25, 15))
    self.assertAnswer(other.contentsRect(), QRect(-5, 10, 25, 15))
    self.assertAnswer(other.geometry(), QRect(-5, 10, 25, 15))

  def test_set_enabled(self) -> None:
    """What 'setEnabled' answers."""
    one, other = self.one, self.other
    #  void QLayout::setEnabled(bool a0)
    one.setEnabled(True)
    other.setEnabled(False)
    self.assertAnswer(other.isEnabled(), False)

  def test_unset_contents_margins(self) -> None:
    """What 'unsetContentsMargins' answers."""
    one, other = self.one, self.other
    #  void QLayout::unsetContentsMargins()
    one.unsetContentsMargins()
    other.unsetContentsMargins()

  def test_get_contents_margins(self) -> None:
    """What 'getContentsMargins' answers."""
    one, other = self.one, self.other
    #  void QLayout::getContentsMargins(int *left, int *top, int *right, int
    #      *bottom) const
    self.assertAnswer(one.getContentsMargins(), (0, 0, 0, 0))
    self.assertAnswer(other.getContentsMargins(), (0, 0, 0, 0))

  def test_invalidate(self) -> None:
    """What 'invalidate' answers."""
    one, other = self.one, self.other
    #  void QLayout::invalidate()
    one.invalidate()
    other.invalidate()

  def test_activate(self) -> None:
    """What 'activate' answers."""
    one, other = self.one, self.other
    #  bool QLayout::activate()
    self.assertAnswer(one.activate(), False)
    self.assertAnswer(other.activate(), False)

  def test_update(self) -> None:
    """What 'update' answers."""
    one, other = self.one, self.other
    #  void QLayout::update()
    one.update()
    other.update()

  def test_add_widget(self) -> None:
    """What 'addWidget' answers."""
    one, other = self.one, self.other
    #  void QLayout::addWidget(QWidget *w)
    w = QWidget()
    one.addWidget(w)
    self.assertAnswer(one.count(), 1)
    w2 = QWidget()
    other.addWidget(w2)
    self.assertAnswer(other.count(), 1)

  def test_add_item(self) -> None:
    """What 'addItem' answers."""
    one, other = self.one, self.other
    #  void QLayout::addItem(QLayoutItem *a0)
    a0 = QSpacerItem(40, 30)
    one.addItem(a0)
    self.assertAnswer(one.minimumSize(), QSize(40, 30))
    self.assertAnswer(one.maximumSize(), QSize(524287, 524287))
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(one.totalMinimumSize(), QSize(40, 30))
    self.assertAnswer(one.totalMaximumSize(), QSize(524287, 524287))
    self.assertAnswer(one.totalSizeHint(), QSize(40, 30))
    self.assertAnswer(one.sizeHint(), QSize(40, 30))
    a02 = QSpacerItem(25, 15)
    other.addItem(a02)
    self.assertAnswer(other.minimumSize(), QSize(25, 15))
    self.assertAnswer(other.maximumSize(), QSize(524287, 524287))
    self.assertAnswer(other.count(), 1)
    self.assertAnswer(other.totalMinimumSize(), QSize(25, 15))
    self.assertAnswer(other.totalMaximumSize(), QSize(524287, 524287))
    self.assertAnswer(other.totalSizeHint(), QSize(25, 15))
    self.assertAnswer(other.sizeHint(), QSize(25, 15))

  def test_remove_widget(self) -> None:
    """What 'removeWidget' answers."""
    one, other = self.one, self.other
    #  void QLayout::removeWidget(QWidget *w)
    w = QWidget()
    one.removeWidget(w)
    w2 = QWidget()
    other.removeWidget(w2)

  def test_remove_item(self) -> None:
    """What 'removeItem' answers."""
    one, other = self.one, self.other
    #  void QLayout::removeItem(QLayoutItem *a0)
    a0 = QSpacerItem(40, 30)
    one.removeItem(a0)
    a02 = QSpacerItem(25, 15)
    other.removeItem(a02)

  def test_take_at(self) -> None:
    """What 'takeAt' answers."""
    one, other = self.one, self.other
    #  QLayoutItem *QLayout::takeAt(int index)
    self.assertIsNone(one.takeAt(2))
    self.assertIsNone(other.takeAt(3))

  def test_replace_widget(self) -> None:
    """What 'replaceWidget' answers."""
    one, other = self.one, self.other
    #  QLayoutItem *QLayout::replaceWidget(QWidget *from, QWidget *to,
    #      Qt::FindChildOptions options)
    handed = QWidget()
    to = QWidget()
    self.assertIsNone(
        one.replaceWidget(
            handed, to, Qt.FindChildOptions.FindChildrenRecursively))
    handed2 = QWidget()
    to2 = QWidget()
    self.assertIsNone(
        other.replaceWidget(
            handed2, to2, Qt.FindChildOptions.FindChildrenRecursively))
    handed3 = QWidget()
    to3 = QWidget()
    self.assertIsNone(one.replaceWidget(handed3, to3))

  def test_layout(self) -> None:
    """What 'layout' answers."""
    one, other = self.one, self.other
    #  QLayout *QLayout::layout()
    self.assertIs(type(one.layout()), QHBoxLayout)
    self.assertIs(type(other.layout()), QHBoxLayout)

  def test_widget_event(self) -> None:
    """What 'widgetEvent' answers."""
    one, other = self.one, self.other
    #  void QLayout::widgetEvent(QEvent *a0)
    a0 = QEvent(QEvent.Type.EnabledChange)
    one.widgetEvent(a0)
    a0 = QEvent(QEvent.Type.Leave)
    other.widgetEvent(a0)

  def test_child_event(self) -> None:
    """What 'childEvent' answers."""
    one, other = self.one, self.other
    #  void QLayout::childEvent(QChildEvent *e)
    e = QChildEvent(QEvent.Type.ChildAdded, QObject())
    one.childEvent(e)
    e = QChildEvent(QEvent.Type.ChildAdded, QObject())
    other.childEvent(e)

  def test_add_child_layout(self) -> None:
    """What 'addChildLayout' answers."""
    one, other = self.one, self.other
    #  void QLayout::addChildLayout(QLayout *l)
    l = QHBoxLayout()
    one.addChildLayout(l)
    self.assertEqual(len(one.children()), 1)
    l2 = QHBoxLayout()
    other.addChildLayout(l2)
    self.assertEqual(len(other.children()), 1)

  def test_add_child_widget(self) -> None:
    """What 'addChildWidget' answers."""
    one, other = self.one, self.other
    #  void QLayout::addChildWidget(QWidget *w)
    w = QWidget()
    one.addChildWidget(w)
    w2 = QWidget()
    other.addChildWidget(w2)

  def test_adopt_layout(self) -> None:
    """What 'adoptLayout' answers."""
    one, other = self.one, self.other
    #  bool QLayout::adoptLayout(QLayout *layout)
    layout = QHBoxLayout()
    self.assertAnswer(one.adoptLayout(layout), True)
    self.assertEqual(len(one.children()), 1)
    layout2 = QHBoxLayout()
    self.assertAnswer(other.adoptLayout(layout2), True)
    self.assertEqual(len(other.children()), 1)
    layout3 = QHBoxLayout()
    self.assertAnswer(one.adoptLayout(layout3), True)
    self.assertEqual(len(one.children()), 2)
    layout4 = QHBoxLayout()
    self.assertAnswer(other.adoptLayout(layout4), True)
    self.assertEqual(len(other.children()), 2)

class TestQLayoutOfQt(TestQLayout):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
