"""
TestQSplitter asks each function of QSplitter what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QChildEvent, QEvent, QList, QObject
from cutienator.QtCore import QRect, QSize, Qt
from cutienator.QtGui import QRegion, QResizeEvent
from cutienator.QtWidgets import QApplication, QSizePolicy, QSplitter
from cutienator.QtWidgets import QSplitterHandle, QWidget

from tests.charon_test import CharonTest


class TestQSplitter(CharonTest):
  """The functions of QSplitter."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSplitter()
    self.other = QSplitter()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QSplitter::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QSplitter.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QSplitter.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QSplitter.tr('Hello World'), 'Hello World')
    self.assertAnswer(QSplitter.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QSplitter::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_orientation(self) -> None:
    """What 'orientation' answers."""
    one, other = self.one, self.other
    #  Qt::Orientation QSplitter::orientation() const
    self.assertAnswer(one.orientation(), Qt.Orientation.Horizontal)
    self.assertAnswer(other.orientation(), Qt.Orientation.Horizontal)

  def test_children_collapsible(self) -> None:
    """What 'childrenCollapsible' answers."""
    one, other = self.one, self.other
    #  bool QSplitter::childrenCollapsible() const
    self.assertAnswer(one.childrenCollapsible(), True)
    self.assertAnswer(other.childrenCollapsible(), True)

  def test_is_collapsible(self) -> None:
    """What 'isCollapsible' answers."""
    one, other = self.one, self.other
    #  bool QSplitter::isCollapsible(int index) const
    self.assertAnswer(one.isCollapsible(2), False)
    self.assertAnswer(other.isCollapsible(3), False)
    self.assertAnswer(one.isCollapsible(5), False)
    self.assertAnswer(other.isCollapsible(7), False)

  def test_opaque_resize(self) -> None:
    """What 'opaqueResize' answers."""
    one, other = self.one, self.other
    #  bool QSplitter::opaqueResize() const
    self.assertAnswer(one.opaqueResize(), True)
    self.assertAnswer(other.opaqueResize(), True)

  def test_size_hint(self) -> None:
    """What 'sizeHint' answers."""
    one, other = self.one, self.other
    #  QSize QSplitter::sizeHint() const
    self.assertAnswer(one.sizeHint(), QSize(0, 0))
    self.assertAnswer(other.sizeHint(), QSize(0, 0))

  def test_minimum_size_hint(self) -> None:
    """What 'minimumSizeHint' answers."""
    one, other = self.one, self.other
    #  QSize QSplitter::minimumSizeHint() const
    self.assertAnswer(one.minimumSizeHint(), QSize(0, 0))
    self.assertAnswer(other.minimumSizeHint(), QSize(0, 0))

  def test_sizes(self) -> None:
    """What 'sizes' answers."""
    one, other = self.one, self.other
    #  QList<int> QSplitter::sizes() const
    self.assertAnswer(one.sizes(), QList[int]([]))
    self.assertAnswer(other.sizes(), QList[int]([]))

  def test_save_state(self) -> None:
    """What 'saveState' answers."""
    one, other = self.one, self.other
    #  QByteArray QSplitter::saveState() const
    self.assertAnswer(
        one.saveState(),
        QByteArray(
            b'\x00\x00\x00\xff\x00\x00\x00\x01\x00\x00\x00\x00\x01\xff\xff'
            b'\xff\xff\x01\x00\x00\x00\x01\x00'))
    self.assertAnswer(
        other.saveState(),
        QByteArray(
            b'\x00\x00\x00\xff\x00\x00\x00\x01\x00\x00\x00\x00\x01\xff\xff'
            b'\xff\xff\x01\x00\x00\x00\x01\x00'))

  def test_handle_width(self) -> None:
    """What 'handleWidth' answers."""
    one, other = self.one, self.other
    #  int QSplitter::handleWidth() const
    self.assertAnswer(one.handleWidth(), 4)
    self.assertAnswer(other.handleWidth(), 4)

  def test_index_of(self) -> None:
    """What 'indexOf' answers."""
    one, other = self.one, self.other
    #  int QSplitter::indexOf(QWidget *w) const
    w = QWidget()
    self.assertAnswer(one.indexOf(w), -1)
    w2 = QWidget()
    self.assertAnswer(other.indexOf(w2), -1)

  def test_widget(self) -> None:
    """What 'widget' answers."""
    one, other = self.one, self.other
    #  QWidget *QSplitter::widget(int index) const
    self.assertIsNone(one.widget(2))
    self.assertIsNone(other.widget(3))

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  int QSplitter::count() const
    self.assertAnswer(one.count(), 0)
    self.assertAnswer(other.count(), 0)

  def test_handle(self) -> None:
    """What 'handle' answers."""
    one, other = self.one, self.other
    #  QSplitterHandle *QSplitter::handle(int index) const
    self.assertIsNone(one.handle(2))
    self.assertIsNone(other.handle(3))

  def test_set_orientation(self) -> None:
    """What 'setOrientation' answers."""
    one, other = self.one, self.other
    #  void QSplitter::setOrientation(Qt::Orientation a0)
    one.setOrientation(Qt.Orientation.Horizontal)
    other.setOrientation(Qt.Orientation.Vertical)
    self.assertAnswer(other.orientation(), Qt.Orientation.Vertical)
    self.assertAnswer(
        other.saveState(),
        QByteArray(
            b'\x00\x00\x00\xff\x00\x00\x00\x01\x00\x00\x00\x00\x01\xff\xff'
            b'\xff\xff\x01\x00\x00\x00\x02\x00'))
    self.assertAnswer(
        other.sizePolicy(),
        QSizePolicy(
            QSizePolicy.Policy(5),
            QSizePolicy.Policy(7),
            QSizePolicy.ControlType(1)))

  def test_set_children_collapsible(self) -> None:
    """What 'setChildrenCollapsible' answers."""
    one, other = self.one, self.other
    #  void QSplitter::setChildrenCollapsible(bool a0)
    one.setChildrenCollapsible(True)
    other.setChildrenCollapsible(False)
    self.assertAnswer(other.childrenCollapsible(), False)
    self.assertAnswer(
        other.saveState(),
        QByteArray(
            b'\x00\x00\x00\xff\x00\x00\x00\x01\x00\x00\x00\x00\x00\xff\xff'
            b'\xff\xff\x01\x00\x00\x00\x01\x00'))

  def test_set_collapsible(self) -> None:
    """What 'setCollapsible' answers."""
    one, other = self.one, self.other
    #  void QSplitter::setCollapsible(int index, bool a1)
    one.setCollapsible(2, True)
    other.setCollapsible(3, False)

  def test_set_opaque_resize(self) -> None:
    """What 'setOpaqueResize' answers."""
    one, other = self.one, self.other
    #  void QSplitter::setOpaqueResize(bool opaque)
    one.setOpaqueResize(True)
    self.assertAnswer(
        one.saveState(),
        QByteArray(
            b'\x00\x00\x00\xff\x00\x00\x00\x01\x00\x00\x00\x00\x01\xff\xff'
            b'\xff\xff\x01\x00\x00\x00\x01\x01'))
    other.setOpaqueResize(False)
    self.assertAnswer(other.opaqueResize(), False)
    self.assertAnswer(
        other.saveState(),
        QByteArray(
            b'\x00\x00\x00\xff\x00\x00\x00\x01\x00\x00\x00\x00\x01\xff\xff'
            b'\xff\xff\x00\x00\x00\x00\x01\x01'))
    one.setOpaqueResize()

  def test_set_sizes(self) -> None:
    """What 'setSizes' answers."""
    one, other = self.one, self.other
    #  void QSplitter::setSizes(const QList<int> &list)
    one.setSizes(QList[int]([2, 3, 5, 7, 2, 3, 5, 7]))
    other.setSizes(QList[int]([3, 5, 7, 2, 3, 5, 7, 2]))

  def test_set_handle_width(self) -> None:
    """What 'setHandleWidth' answers."""
    one, other = self.one, self.other
    #  void QSplitter::setHandleWidth(int a0)
    one.setHandleWidth(2)
    self.assertAnswer(
        one.saveState(),
        QByteArray(
            b'\x00\x00\x00\xff\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00'
            b'\x00\x02\x01\x00\x00\x00\x01\x00'))
    self.assertAnswer(one.handleWidth(), 2)
    other.setHandleWidth(3)
    self.assertAnswer(
        other.saveState(),
        QByteArray(
            b'\x00\x00\x00\xff\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00'
            b'\x00\x03\x01\x00\x00\x00\x01\x00'))
    self.assertAnswer(other.handleWidth(), 3)

  def test_set_stretch_factor(self) -> None:
    """What 'setStretchFactor' answers."""
    one, other = self.one, self.other
    #  void QSplitter::setStretchFactor(int index, int stretch)
    one.setStretchFactor(2, 3)
    other.setStretchFactor(3, 5)

  def test_set_rubber_band(self) -> None:
    """What 'setRubberBand' answers."""
    one, other = self.one, self.other
    #  void QSplitter::setRubberBand(int position)
    one.setRubberBand(2)
    self.assertAnswer(one.childrenRect(), QRect(1, 0, 6, 480))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(1, 0, 6, 480)))
    self.assertEqual(len(one.children()), 1)
    other.setRubberBand(3)
    self.assertAnswer(other.childrenRect(), QRect(2, 0, 6, 480))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(2, 0, 6, 480)))
    self.assertEqual(len(other.children()), 1)

  def test_made(self) -> None:
    """What a new QSplitter answers."""
    #  QSplitter::QSplitter(QWidget *parent)
    parent = QWidget()
    made = QSplitter(parent)
    self.assertAnswer(made.frameRect(), QRect(0, 0, 100, 30))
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
    made = QSplitter(parent2)
    self.assertAnswer(made.frameRect(), QRect(0, 0, 100, 30))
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
    made = QSplitter()
    #  QSplitter::QSplitter(Qt::Orientation a0, QWidget *parent)
    parent3 = QWidget()
    made = QSplitter(Qt.Orientation.Horizontal, parent3)
    self.assertAnswer(made.frameRect(), QRect(0, 0, 100, 30))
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
    parent4 = QWidget()
    made = QSplitter(Qt.Orientation.Vertical, parent4)
    self.assertAnswer(made.orientation(), Qt.Orientation.Vertical)
    self.assertAnswer(
        made.saveState(),
        QByteArray(
            b'\x00\x00\x00\xff\x00\x00\x00\x01\x00\x00\x00\x00\x01\xff\xff'
            b'\xff\xff\x01\x00\x00\x00\x02\x00'))
    self.assertAnswer(made.frameRect(), QRect(0, 0, 100, 30))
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
    self.assertAnswer(
        made.sizePolicy(),
        QSizePolicy(
            QSizePolicy.Policy(5),
            QSizePolicy.Policy(7),
            QSizePolicy.ControlType(1)))
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    made = QSplitter(Qt.Orientation.Horizontal)

  def test_add_widget(self) -> None:
    """What 'addWidget' answers."""
    one, other = self.one, self.other
    #  void QSplitter::addWidget(QWidget *widget)
    widget = QWidget()
    one.addWidget(widget)
    self.assertAnswer(one.sizes(), QList[int]([0]))
    self.assertAnswer(
        one.saveState(),
        QByteArray(
            b'\x00\x00\x00\xff\x00\x00\x00\x01\x00\x00\x00\x01\xff\xff\xff'
            b'\xff\x01\xff\xff\xff\xff\x01\x00\x00\x00\x01\x00'))
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    self.assertEqual(len(one.children()), 2)
    widget2 = QWidget()
    other.addWidget(widget2)
    self.assertAnswer(other.sizes(), QList[int]([0]))
    self.assertAnswer(
        other.saveState(),
        QByteArray(
            b'\x00\x00\x00\xff\x00\x00\x00\x01\x00\x00\x00\x01\xff\xff\xff'
            b'\xff\x01\xff\xff\xff\xff\x01\x00\x00\x00\x01\x00'))
    self.assertAnswer(other.count(), 1)
    self.assertAnswer(other.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    self.assertEqual(len(other.children()), 2)

  def test_insert_widget(self) -> None:
    """What 'insertWidget' answers."""
    one, other = self.one, self.other
    #  void QSplitter::insertWidget(int index, QWidget *widget)
    widget = QWidget()
    one.insertWidget(2, widget)
    self.assertAnswer(one.sizes(), QList[int]([0]))
    self.assertAnswer(
        one.saveState(),
        QByteArray(
            b'\x00\x00\x00\xff\x00\x00\x00\x01\x00\x00\x00\x01\xff\xff\xff'
            b'\xff\x01\xff\xff\xff\xff\x01\x00\x00\x00\x01\x00'))
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    self.assertEqual(len(one.children()), 2)
    widget2 = QWidget()
    other.insertWidget(3, widget2)
    self.assertAnswer(other.sizes(), QList[int]([0]))
    self.assertAnswer(
        other.saveState(),
        QByteArray(
            b'\x00\x00\x00\xff\x00\x00\x00\x01\x00\x00\x00\x01\xff\xff\xff'
            b'\xff\x01\xff\xff\xff\xff\x01\x00\x00\x00\x01\x00'))
    self.assertAnswer(other.count(), 1)
    self.assertAnswer(other.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    self.assertEqual(len(other.children()), 2)

  def test_replace_widget(self) -> None:
    """What 'replaceWidget' answers."""
    one, other = self.one, self.other
    #  QWidget *QSplitter::replaceWidget(int index, QWidget *widget)
    widget = QWidget()
    self.assertIsNone(one.replaceWidget(2, widget))
    widget2 = QWidget()
    self.assertIsNone(other.replaceWidget(3, widget2))

  def test_refresh(self) -> None:
    """What 'refresh' answers."""
    one, other = self.one, self.other
    #  void QSplitter::refresh()
    one.refresh()
    other.refresh()

  def test_restore_state(self) -> None:
    """What 'restoreState' answers."""
    one, other = self.one, self.other
    #  bool QSplitter::restoreState(const QByteArray &state)
    self.assertAnswer(one.restoreState(QByteArray(b'Hello World')), False)
    self.assertAnswer(other.restoreState(QByteArray(b'abcdefgh')), False)
    self.assertAnswer(one.restoreState(QByteArray(b'x=1; y=2')), False)
    self.assertAnswer(other.restoreState(QByteArray(b'Hello World')), False)

  def test_get_range(self) -> None:
    """What 'getRange' answers."""
    one, other = self.one, self.other
    #  void QSplitter::getRange(int index, int *a1, int *a2) const
    self.assertAnswer(one.getRange(2), (0, 0))
    self.assertAnswer(other.getRange(3), (0, 0))

  def test_splitter_moved(self) -> None:
    """What 'splitterMoved' answers."""
    one, other = self.one, self.other
    #  void QSplitter::splitterMoved(int pos, int index)
    self.assertEmits(one.splitterMoved, (2, 3), (2, 3))
    self.assertEmits(other.splitterMoved, (3, 5), (3, 5))

  def test_create_handle(self) -> None:
    """What 'createHandle' answers."""
    one, other = self.one, self.other
    #  QSplitterHandle *QSplitter::createHandle()
    self.assertIs(type(one.createHandle()), QSplitterHandle)
    self.assertAnswer(one.sizeHint(), QSize(4, 4))
    self.assertAnswer(one.sizes(), QList[int]([0]))
    self.assertAnswer(
        one.saveState(),
        QByteArray(
            b'\x00\x00\x00\xff\x00\x00\x00\x01\x00\x00\x00\x01\xff\xff\xff'
            b'\xff\x01\xff\xff\xff\xff\x01\x00\x00\x00\x01\x00'))
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 100, 30)))
    self.assertEqual(len(one.children()), 2)
    self.assertIs(type(other.createHandle()), QSplitterHandle)
    self.assertAnswer(other.sizeHint(), QSize(4, 4))
    self.assertAnswer(other.sizes(), QList[int]([0]))
    self.assertAnswer(
        other.saveState(),
        QByteArray(
            b'\x00\x00\x00\xff\x00\x00\x00\x01\x00\x00\x00\x01\xff\xff\xff'
            b'\xff\x01\xff\xff\xff\xff\x01\x00\x00\x00\x01\x00'))
    self.assertAnswer(other.count(), 1)
    self.assertAnswer(other.childrenRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(0, 0, 100, 30)))
    self.assertEqual(len(other.children()), 2)

  def test_child_event(self) -> None:
    """What 'childEvent' answers."""
    one, other = self.one, self.other
    #  void QSplitter::childEvent(QChildEvent *a0)
    a0 = QChildEvent(QEvent.Type.ChildAdded, QObject())
    one.childEvent(a0)
    a0 = QChildEvent(QEvent.Type.ChildAdded, QObject())
    other.childEvent(a0)

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QSplitter::event(QEvent *a0)
    a0 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(a0), True)
    a0 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(a0), True)
    a0 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(a0), True)
    a0 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(a0), True)

  def test_resize_event(self) -> None:
    """What 'resizeEvent' answers."""
    one, other = self.one, self.other
    #  void QSplitter::resizeEvent(QResizeEvent *a0)
    a0 = QResizeEvent(QSize(40, 30), QSize(20, 10))
    one.resizeEvent(a0)
    a0 = QResizeEvent(QSize(25, 15), QSize(40, 30))
    other.resizeEvent(a0)

  def test_change_event(self) -> None:
    """What 'changeEvent' answers."""
    one, other = self.one, self.other
    #  void QSplitter::changeEvent(QEvent *a0)
    a0 = QEvent(QEvent.Type.EnabledChange)
    one.changeEvent(a0)
    a0 = QEvent(QEvent.Type.Leave)
    other.changeEvent(a0)

  def test_closest_legal_position(self) -> None:
    """What 'closestLegalPosition' answers."""
    one, other = self.one, self.other
    #  int QSplitter::closestLegalPosition(int a0, int a1)
    self.assertAnswer(one.closestLegalPosition(2, 3), 0)
    self.assertAnswer(other.closestLegalPosition(3, 5), 0)

class TestQSplitterOfQt(TestQSplitter):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
