"""
TestDrawnHandedOn has classes of a program take all that Qt asks of an item
of a scene, of a style and of a delegate, and hand it on to Qt: what is drawn
has to look as Qt's own classes draw it. By hand.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any, Callable, List, Set

from worktoy.work_test import BaseTest

from cutienator.QtCore import QEvent, QPointF, QRectF, QStringList, Qt
from cutienator.QtGui import QColor, QImage, QMouseEvent, QPainter
from cutienator.QtGui import QPainterPath, QPen, QPixmap, QPolygonF
from cutienator.QtGui import QStandardItem, QStandardItemModel
from cutienator.QtWidgets import QApplication, QCheckBox, QComboBox
from cutienator.QtWidgets import QGraphicsEllipseItem, QGraphicsLineItem
from cutienator.QtWidgets import QGraphicsPathItem, QGraphicsPixmapItem
from cutienator.QtWidgets import QGraphicsPolygonItem, QGraphicsRectItem
from cutienator.QtWidgets import QGraphicsScene, QGraphicsSimpleTextItem
from cutienator.QtWidgets import QGraphicsTextItem, QGraphicsView
from cutienator.QtWidgets import QItemDelegate, QLineEdit, QProgressBar
from cutienator.QtWidgets import QProxyStyle, QPushButton, QSlider, QSpinBox
from cutienator.QtWidgets import QStyledItemDelegate, QTableView, QVBoxLayout
from cutienator.QtWidgets import QWidget

OF_ITEMS = (
    'boundingRect', 'shape', 'contains', 'collidesWithItem',
    'collidesWithPath', 'isObscuredBy', 'opaqueArea', 'paint', 'advance',
    'sceneEvent', 'sceneEventFilter', 'mousePressEvent', 'mouseMoveEvent',
    'mouseReleaseEvent', 'mouseDoubleClickEvent', 'hoverEnterEvent',
    'hoverMoveEvent', 'hoverLeaveEvent', 'keyPressEvent', 'keyReleaseEvent',
    'focusInEvent', 'focusOutEvent', 'contextMenuEvent', 'wheelEvent',
    'inputMethodEvent', 'inputMethodQuery', 'itemChange')
OF_STYLES = (
    'drawPrimitive', 'drawControl', 'drawComplexControl', 'drawItemText',
    'drawItemPixmap', 'sizeFromContents', 'subElementRect',
    'subControlRect', 'itemTextRect', 'itemPixmapRect',
    'hitTestComplexControl', 'styleHint', 'pixelMetric', 'layoutSpacing',
    'standardIcon', 'standardPixmap', 'generatedIconPixmap',
    'standardPalette', 'polish', 'unpolish', 'event')
OF_DELEGATES = (
    'paint', 'sizeHint', 'createEditor', 'setEditorData', 'setModelData',
    'updateEditorGeometry', 'displayText', 'initStyleOption', 'drawDisplay',
    'drawDecoration', 'drawFocus', 'drawCheck', 'eventFilter', 'editorEvent',
    'destroyEditor')


def handingOn(base: type, names: tuple) -> type:
  """Gives a class built on one of Qt's that takes some functions, notes the
  name and hands them on."""

  def write(name: str) -> Callable:
    """Gives the function for a name."""

    def own(self, *args: Any) -> Any:
      """Notes the call, and hands it on."""
      made.taken.add(name)
      return getattr(super(made, self), name)(*args)

    own.__name__ = name
    return own

  taken = set()  # type: Set[str]
  space = {name: write(name) for name in names if hasattr(base, name)}
  space.update({'__module__': __name__, 'taken': taken,
                '__qualname__': 'Own%s' % base.__name__})
  made = type(base)('Own%s' % base.__name__, (base,), space)
  return made


def bow() -> QPainterPath:
  """Gives a path with a curve in it."""
  path = QPainterPath(QPointF(0., 40.))
  path.quadTo(QPointF(30., -20.), QPointF(60., 40.))
  path.closeSubpath()
  return path


def picture() -> QPixmap:
  """Gives a small green picture."""
  out = QPixmap(40, 30)
  out.fill(QColor(0, 200, 0))
  return out


ITEMS = (
    (QGraphicsRectItem, lambda one: one.setRect(0., 0., 50., 40.)),
    (QGraphicsEllipseItem, lambda one: one.setRect(0., 0., 50., 40.)),
    (QGraphicsLineItem, lambda one: one.setLine(0., 0., 50., 40.)),
    (QGraphicsPathItem, lambda one: one.setPath(bow())),
    (QGraphicsPolygonItem, lambda one: one.setPolygon(QPolygonF(
        [QPointF(0., 0.), QPointF(50., 10.), QPointF(20., 40.)]))),
    (QGraphicsPixmapItem, lambda one: one.setPixmap(picture())),
    (QGraphicsSimpleTextItem, lambda one: one.setText('words')),
    (QGraphicsTextItem, lambda one: one.setPlainText('words of it')))
LEFT, NONE = Qt.MouseButton.LeftButton, Qt.MouseButton.NoButton
PLAIN = Qt.KeyboardModifier.NoModifier


class TestDrawnHandedOn(BaseTest):
  """Items, styles and delegates of Python, drawn by Qt."""

  @classmethod
  def setUpClass(cls) -> None:
    """Widgets need an application."""
    super().setUpClass()
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  def mouse(self, target: QWidget, kind: QEvent.Type, x: float, y: float,
            held: Qt.MouseButton) -> None:
    """Hands an event of the mouse to a widget."""
    place = QPointF(x, y)
    self.app.sendEvent(target, QMouseEvent(
        kind, place, target.mapToGlobal(place),
        NONE if kind == QEvent.Type.MouseMove else LEFT, held, PLAIN))

  def onScene(self, make: type, ready: Callable) -> List[Any]:
    """Puts an item on a scene, pulls at it, and says what is so after
    each step."""
    scene, one, other = QGraphicsScene(0., 0., 200., 150.), make(), (
        QGraphicsRectItem(100., 100., 20., 20.))
    ready(one)
    flag = one.GraphicsItemFlag
    one.setFlag(flag.ItemIsMovable)
    one.setFlag(flag.ItemIsSelectable)
    one.setFlag(flag.ItemSendsGeometryChanges)
    one.setAcceptHoverEvents(True)
    scene.addItem(one)
    scene.addItem(other)
    view = QGraphicsView(scene)
    view.resize(260, 210)
    view.show()
    self.app.processEvents()
    out, target = [], view.viewport()

    def note() -> None:
      """Notes where it is and how the scene looks."""
      self.app.processEvents()
      image = QImage(200, 150, QImage.Format.Format_RGB32)
      image.fill(QColor(255, 255, 255))
      painter = QPainter(image)
      scene.render(painter)
      painter.end()
      out.append(([
          one.pos(), one.isSelected(), one.boundingRect(),
          one.shape().boundingRect(), one.sceneBoundingRect(),
          one.collidesWithItem(other), one.contains(QPointF(25., 20.)),
          one.opaqueArea().boundingRect()], image, view.grab().toImage()))

    note()
    inner = one.shape().pointAtPercent(0.) + QPointF(1., 1.)
    place = QPointF(view.mapFromScene(one.mapToScene(inner)))
    kind = QEvent.Type
    self.mouse(target, kind.MouseMove, place.x(), place.y(), NONE)
    self.mouse(target, kind.MouseButtonPress, place.x(), place.y(), LEFT)
    self.mouse(target, kind.MouseMove, place.x() + 30., place.y() + 40.,
               LEFT)
    note()
    self.mouse(target, kind.MouseButtonRelease, place.x() + 30.,
               place.y() + 40., NONE)
    note()
    self.mouse(target, kind.MouseButtonDblClick, place.x() + 30.,
               place.y() + 40., LEFT)
    note()
    one.setRotation(30.)
    scene.advance()
    one.setPos(QPointF(70., 70.))
    note()
    out.append(([[each is one for each in scene.items(
        QRectF(60., 60., 40., 40.))]], None, None))
    view.close()
    return out

  def compare(self, wanted: List[Any], given: List[Any]) -> None:
    """Compares what was said, and the pictures."""
    self.assertEqual([each[0] for each in given], [
        each[0] for each in wanted])
    for at, (one, other) in enumerate(zip(wanted, given)):
      for image, seen in zip(one[1:], other[1:]):
        self.assertTrue(image == seen, 'it looks otherwise: %d' % at)

  def test_items(self) -> None:
    """Each class of item, pulled about."""
    for base, ready in ITEMS:
      with self.subTest(base=base.__name__):
        made = handingOn(base, OF_ITEMS)
        self.compare(self.onScene(base, ready), self.onScene(made, ready))
        self.assertLessEqual({
            'paint', 'boundingRect', 'shape', 'itemChange',
            'advance'}, made.taken)

  def test_one_answer_within_another(self) -> None:
    """Qt asks for the shape as it works out the rectangle, and both are the
    program's: the first answer was read after the second had taken its
    place (the ledger's P334)."""
    for base, ready in ITEMS:
      with self.subTest(base=base.__name__):
        plain, one = base(), handingOn(base, ('boundingRect', 'shape'))()
        scene = QGraphicsScene(0., 0., 200., 150.)
        for each in (plain, one):
          ready(each)
          scene.addItem(each)
        for _ in range(20):
          ready(one)
          self.assertEqual(
              one.sceneBoundingRect(), plain.sceneBoundingRect())

  def window(self, style: Any) -> List[Any]:
    """Draws some widgets by a style."""
    one, box = QWidget(), QVBoxLayout()
    push, check, number = QPushButton('push'), QCheckBox('check'), QSpinBox()
    words, bar, slide = QLineEdit('words'), QProgressBar(), QSlider(
        Qt.Orientation.Horizontal)
    chosen = QComboBox()
    chosen.addItems(QStringList(['one', 'two']))
    bar.setValue(40)
    check.setChecked(True)
    push.setDown(True)
    parts = [push, check, number, words, bar, slide, chosen]
    for each in (one, *parts):
      each.setStyle(style)
    for each in parts:
      box.addWidget(each)
    one.setLayout(box)
    one.resize(200, 260)
    one.show()
    self.app.processEvents()
    out = [([each.sizeHint() for each in parts] + [
        each.geometry() for each in parts], one.grab().toImage())]
    one.close()
    return out

  def test_style(self) -> None:
    """A QProxyStyle that hands all on draws as one that writes nothing."""
    made = handingOn(QProxyStyle, OF_STYLES)
    plain, own = QProxyStyle('Fusion'), made('Fusion')
    self.compare(self.window(plain), self.window(own))
    self.assertLessEqual({
        'drawPrimitive', 'drawControl', 'drawComplexControl', 'pixelMetric',
        'sizeFromContents', 'subElementRect', 'subControlRect', 'styleHint',
        'polish'}, made.taken)

  def onTable(self, delegate: Any) -> List[Any]:
    """Shows a table by a delegate, and writes into one of its places."""
    model, view = QStandardItemModel(), QTableView()
    for word in ('one', 'two', 'three'):
      item = QStandardItem(word)
      item.setCheckable(True)
      item.setCheckState(Qt.CheckState.Checked)
      model.appendRow([item, QStandardItem('%s more' % word)])
    view.setModel(model)
    view.setItemDelegate(delegate)
    view.resize(260, 180)
    view.show()
    self.app.processEvents()
    index = model.index(1, 1)
    out = [([view.sizeHintForRow(0), view.sizeHintForColumn(1)],
            view.grab().toImage())]
    view.setCurrentIndex(index)
    view.edit(index)
    editor = view.indexWidget(index) or view.findChild(QLineEdit)
    self.assertIsInstance(editor, QLineEdit)
    out.append(([editor.text(), editor.geometry()], None))
    editor.setText('written')
    delegate.commitData.emit(editor)
    delegate.closeEditor.emit(editor, delegate.EndEditHint.NoHint)
    self.app.processEvents()
    out.append(([index.data().toString()], view.grab().toImage()))
    view.close()
    return out

  def test_delegates(self) -> None:
    """What draws and changes the places of a table."""
    for base in (QStyledItemDelegate, QItemDelegate):
      with self.subTest(base=base.__name__):
        made = handingOn(base, OF_DELEGATES)
        plain, own = base(), made()
        wanted, given = self.onTable(plain), self.onTable(own)
        self.assertEqual(wanted[-1][0], ['written'])
        self.compare(wanted, given)
        self.assertLessEqual({
            'paint', 'sizeHint', 'createEditor', 'setEditorData',
            'setModelData', 'updateEditorGeometry'}, made.taken)

  def test_pen(self) -> None:
    """An item of a class of the program draws with its pen."""
    one = handingOn(QGraphicsRectItem, OF_ITEMS)()
    one.setRect(0., 0., 10., 10.)
    one.setPen(QPen(QColor(255, 0, 0), 4.))
    self.assertEqual(one.boundingRect(), QRectF(-2., -2., 14., 14.))
