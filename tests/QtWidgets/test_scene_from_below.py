"""
TestSceneFromBelow puts items, layouts and an effect of a program into a
scene, each built on the class of Qt that leaves it to be written, and asks
the ones Qt makes by the functions of those classes. By hand: Charon can make
none of them, and has no event of a scene.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import unittest
from typing import Any, List, Tuple

from cutienator.QtCore import QEvent, QPoint, QPointF, QRectF, QSizeF, Qt
from cutienator.QtCore import QVariant
from cutienator.QtGui import QColor, QImage, QInputMethodEvent, QMatrix4x4
from cutienator.QtGui import QMouseEvent, QPainter, QPainterPath, QPen
from cutienator.QtWidgets import QAbstractGraphicsShapeItem
from cutienator.QtWidgets import QGraphicsAnchorLayout, QGraphicsEffect
from cutienator.QtWidgets import QGraphicsItem, QGraphicsItemGroup
from cutienator.QtWidgets import QGraphicsLayout, QGraphicsLayoutItem
from cutienator.QtWidgets import QGraphicsLinearLayout, QGraphicsScene
from cutienator.QtWidgets import QGraphicsRectItem, QGraphicsTextItem
from cutienator.QtWidgets import QGraphicsTransform, QGraphicsView
from cutienator.QtWidgets import QGraphicsWidget, QLineEdit, QSizePolicy
from cutienator.QtWidgets import QStyleOptionGraphicsItem, QVBoxLayout
from cutienator.QtWidgets import QWidget
from cutienator.occult import Rituals

from tests.called_by_name import CalledByName, asQts, written

BOX, HINT = QRectF(0.0, 0.0, 10.0, 10.0), Qt.SizeHint
ITEM, SHAPE = QGraphicsItem, QAbstractGraphicsShapeItem


class Tile(QGraphicsItem):
  """A square of a program. What Qt has for the rest is noted."""

  def __init__(self, color: str = 'red', isOpaque: bool = False) -> None:
    """It has noted nothing."""
    super().__init__()
    self.color, self.isOpaque = color, isOpaque
    self.notes = set()  # type: Any

  def boundingRect(self) -> QRectF:
    """How large it is."""
    return BOX

  def paint(self, painter: QPainter, option: Any, widget: Any = None
            ) -> None:
    """Fills it."""
    painter.fillRect(BOX, QColor(self.color))

  def shape(self) -> QPainterPath:
    """The square Qt makes of it."""
    self.notes.add('shape')
    return super().shape()

  def contains(self, place: QPointF) -> bool:
    """As Qt says."""
    self.notes.add('contains')
    return super().contains(place)

  def isObscuredBy(self, other: Any) -> bool:
    """As Qt says."""
    self.notes.add('isObscuredBy')
    return super().isObscuredBy(other)

  def opaqueArea(self) -> QPainterPath:
    """All of it, or what Qt says: nothing."""
    self.notes.add('opaqueArea')
    return self.shape() if self.isOpaque else super().opaqueArea()

  def extended(self) -> Tuple[Any, ...]:
    """Asks for what Qt keeps for later."""
    kind = QGraphicsItem.Extension.UserExtension
    super().setExtension(kind, QVariant(5))
    return super().supportsExtension(kind), super().extension(QVariant(5))


class Drop(QAbstractGraphicsShapeItem):
  """A round of a program, with the pen and the brush Qt keeps for it."""

  def boundingRect(self) -> QRectF:
    """How large it is."""
    return BOX

  def paint(self, painter: QPainter, option: Any, widget: Any = None
            ) -> None:
    """Draws it."""
    painter.setPen(self.pen())
    painter.setBrush(self.brush())
    painter.drawEllipse(BOX)

  def isObscuredBy(self, other: Any) -> bool:
    """As Qt says."""
    return super().isObscuredBy(other)

  def opaqueArea(self) -> QPainterPath:
    """As Qt says."""
    return super().opaqueArea()


class Piece(QGraphicsLayoutItem):
  """A thing in a layout that is nothing but room."""

  def __init__(self, wide: float) -> None:
    """It wants to be so wide."""
    self.wide, self.edge = wide, 0.0
    self.boxes = []  # type: List[QRectF]
    super().__init__()

  def sizeHint(self, which: Any, wanted: Any = None) -> QSizeF:
    """As wide as it wants to be."""
    return QSizeF(1.0 if which == HINT.MinimumSize else self.wide, 10.0)

  def setGeometry(self, box: QRectF) -> None:
    """Notes it, and hands it on."""
    self.boxes.append(QRectF(box))
    super().setGeometry(box)

  def getContentsMargins(self) -> Tuple[float, ...]:
    """What Qt says, and an edge on the left."""
    left, top, right, bottom = super().getContentsMargins()
    return left + self.edge, top, right, bottom

  def updateGeometry(self) -> None:
    """Hands it on."""
    super().updateGeometry()


class Wider(QGraphicsEffect):
  """An effect of a program that needs more room than the item has."""

  def boundingRectFor(self, box: QRectF) -> QRectF:
    """Five more on each side of what Qt says."""
    return super().boundingRectFor(box).adjusted(-5.0, -5.0, 5.0, 5.0)

  def draw(self, painter: QPainter) -> None:
    """Fills all of it, and draws the item over that."""
    painter.fillRect(self.boundingRect(), QColor('blue'))
    self.drawSource(painter)


class Between(QGraphicsItem):
  """Takes what comes to another item, and calls its functions by name."""

  def __init__(self, isByName: bool) -> None:
    """It has taken nothing."""
    super().__init__()
    self.isByName, self.taken = isByName, []  # type: Any

  def boundingRect(self) -> QRectF:
    """It is nowhere."""
    return QRectF()

  def paint(self, painter: QPainter, option: Any, widget: Any = None
            ) -> None:
    """It shows nothing."""

  def sceneEventFilter(self, watched: Any, event: QEvent) -> bool:
    """Calls the function itself, and keeps Qt from doing it."""
    names = {QEvent.Type.GraphicsSceneMousePress: 'mousePressEvent',
             QEvent.Type.GraphicsSceneMouseDoubleClick:
                 'mouseDoubleClickEvent'}
    name = names.get(event.type())
    if name is None or not self.isByName:
      return False
    self.taken.append(name)
    getattr(watched, name)(event)
    return True


class TestSceneFromBelow(CalledByName):
  """QGraphicsItem, QGraphicsLayoutItem, QGraphicsAnchor and more."""

  @staticmethod
  def picture(scene: QGraphicsScene) -> QImage:
    """Gives what a scene shows between (0, 0) and (40, 40)."""
    out = QImage(40, 40, QImage.Format.Format_RGB32)
    out.fill(QColor('white'))
    painter = QPainter(out)
    box = QRectF(0.0, 0.0, 40.0, 40.0)
    scene.render(painter, box, box)
    painter.end()
    return out

  def test_tile(self) -> None:
    """An item of a program is found, and covered by one over it."""
    scene, one = QGraphicsScene(), Tile()
    scene.addItem(one)
    one.setPos(20.0, 0.0)
    self.assertIs(scene.items(QPointF(25.0, 5.0))[0], one)
    self.assertEqual(len(scene.items(QPointF(35.0, 5.0))), 0)
    self.assertLessEqual({'shape', 'contains'}, one.notes)
    self.assertEqual(one.shape().boundingRect(), BOX)
    self.assertTrue(one.contains(QPointF(5.0, 5.0)))
    self.assertFalse(one.contains(QPointF(15.0, 5.0)))
    look = self.picture(scene)
    self.assertEqual(look.pixelColor(25, 5), QColor('red'))
    self.assertEqual(look.pixelColor(5, 5), QColor('white'))
    for isOpaque in (False, True):
      over = Tile('blue', isOpaque)
      over.setPos(10.0, -10.0)
      over.setScale(3.0)
      scene.addItem(over)
      self.assertEqual(one.isObscuredBy(over), isOpaque)
      self.assertEqual(one.isObscured(), isOpaque)
      self.assertFalse(over.isObscuredBy(one))
      self.assertIn('opaqueArea', over.notes)
      scene.removeItem(over)
    can, more = one.extended()
    self.assertFalse(can)
    self.assertFalse(more.isValid())

  def test_drop(self) -> None:
    """One with a pen and a brush covers others as its brush does."""
    scene, one, under = QGraphicsScene(), Drop(), Tile()
    scene.addItem(under)
    scene.addItem(one)
    one.setPen(QPen(Qt.PenStyle.NoPen))
    self.assertTrue(one.opaqueArea().isEmpty())
    one.setBrush(QColor('blue'))
    self.assertEqual(one.opaqueArea().boundingRect(), BOX)
    look = self.picture(scene)
    self.assertEqual(look.pixelColor(5, 5), QColor('blue'))
    self.assertEqual(look.pixelColor(0, 0), QColor('red'))
    over = Tile('green', True)
    over.setPos(-10.0, -10.0)
    over.setScale(3.0)
    self.assertFalse(one.isObscuredBy(over))
    scene.addItem(over)
    self.assertTrue(one.isObscuredBy(over))
    self.assertFalse(one.isObscuredBy(under))
    child = Drop(over)
    self.assertIs(child.parentItem(), over)

  def test_items_of_qt(self) -> None:
    """The ground of a chart and what holds a widget, both made by Qt, asked
    by the classes below them."""
    if 'QtCharts' not in Rituals.getInstalledParts():
      raise unittest.SkipTest('QtCharts is not installed')
    from cutienator.QtCharts import QChart
    scene, chart, red = QGraphicsScene(), QChart(), QColor('red')
    scene.addItem(chart)
    ground = [one for one in chart.childItems()
              if isinstance(one, QGraphicsRectItem)][0]
    held, over = scene.addWidget(QWidget()), Tile('blue', True)
    scene.addItem(over)
    over.setPos(-10.0, -10.0)
    over.setScale(6.0)
    for one in (ground, held):
      self.assertFalse(one.uglySide.isOurs())
    ground.setPen(QPen(Qt.PenStyle.NoPen))
    ground.setBrush(red)
    for wide in (10.0, 20.0):
      box = QRectF(0.0, 0.0, wide, 30.0)
      ground.setRect(box)
      held.setGeometry(box)
      for one in (ground, held):
        self.assertEqual(ITEM.boundingRect(one), box)
        self.assertEqual(ITEM.shape(one).boundingRect(), box)
        self.assertEqual(
            [ITEM.contains(one, QPointF(at, 5.0)) for at in (5.0, 15.0)],
            [True, wide == 20.0])
        self.assertTrue(ITEM.isObscuredBy(one, over))
    for base in (ITEM, SHAPE):
      ground.setBrush(red)
      self.assertEqual(base.opaqueArea(ground).boundingRect(), box)
      ground.setBrush(QColor(255, 0, 0, 100))
      self.assertTrue(base.opaqueArea(ground).isEmpty())
      self.assertTrue(base.isObscuredBy(ground, over))
      over.isOpaque = False
      self.assertFalse(base.isObscuredBy(ground, over))
      over.isOpaque = True
    ground.setBrush(red)
    out = QImage(30, 30, QImage.Format.Format_RGB32)
    out.fill(QColor('white'))
    painter = QPainter(out)
    ITEM.paint(ground, painter, QStyleOptionGraphicsItem(), None)
    painter.end()
    self.assertEqual(out.pixelColor(5, 5), red)
    self.assertEqual(out.pixelColor(25, 5), QColor('white'))
    kind = ITEM.Extension.UserExtension
    ITEM.setExtension(ground, kind, QVariant(5))
    self.assertFalse(ITEM.supportsExtension(ground, kind))
    self.assertFalse(ITEM.extension(ground, QVariant(5)).isValid())
    self.assertIsNone(ground.toGraphicsObject())
    self.assertIs(ITEM.toGraphicsObject(held), held)
    self.assertIs(scene.addText('hay').toGraphicsObject(), scene.items(
        Qt.SortOrder.DescendingOrder)[0])

  def test_in_a_group(self) -> None:
    """An item goes into a group, and out of it."""
    scene, group = QGraphicsScene(), QGraphicsItemGroup()
    scene.addItem(group)
    one = scene.addRect(BOX)
    one.setGroup(group)
    self.assertIs(one.group(), group)
    self.assertEqual([*group.childItems()], [one])
    one.setGroup(None)
    self.assertIsNone(one.group())
    self.assertEqual(len(group.childItems()), 0)

  def test_drawn_all_at_once(self) -> None:
    """A view and a scene draw the items they are given, no others."""
    scenes = []  # type: List[Any]
    if 'QtCharts' in Rituals.getInstalledParts():
      from cutienator.QtCharts import QChartView
      chart = QChartView()
      scenes.append(chart.scene())
      self.assertFalse(scenes[0].uglySide.isOurs())
    view = self.made('QGraphicsView')
    view.setScene(QGraphicsScene())
    for one in [view, *scenes]:
      scene = one.scene() if one is view else one
      with self.subTest(kind=type(one).__name__):
        items = [scene.addRect(QRectF(at, 0.0, 10.0, 10.0), QPen(
            Qt.PenStyle.NoPen), QColor(color)) for at, color in (
                (0.0, 'red'), (15.0, 'green'), (30.0, 'blue'))]
        out = QImage(40, 10, QImage.Format.Format_RGB32)
        out.fill(QColor('white'))
        painter = QPainter(out)
        options = [QStyleOptionGraphicsItem() for _ in range(2)]
        one.drawItems(painter, 2, [items[0], items[2]], options)
        painter.end()
        self.assertEqual(
            [out.pixelColor(at, 5) for at in (5, 20, 35)],
            [QColor('red'), QColor('white'), QColor('blue')])

  def test_layout_of_pieces(self) -> None:
    """A thing of a program has its room beside another."""
    window, one, two = QGraphicsWidget(), Piece(30.0), Piece(50.0)
    layout = QGraphicsLinearLayout(Qt.Orientation.Horizontal, window)
    layout.setContentsMargins(0.0, 0.0, 0.0, 0.0)
    layout.setSpacing(0.0)
    layout.addItem(one)
    layout.addItem(two)
    self.assertEqual(
        layout.effectiveSizeHint(HINT.PreferredSize).width(), 80.0)
    layout.setGeometry(QRectF(0.0, 0.0, 80.0, 10.0))
    self.assertEqual(one.boxes[-1], QRectF(0.0, 0.0, 30.0, 10.0))
    self.assertEqual(one.geometry(), QRectF(0.0, 0.0, 30.0, 10.0))
    self.assertEqual(two.geometry(), QRectF(30.0, 0.0, 50.0, 10.0))
    self.assertEqual(two.contentsRect(), QRectF(0.0, 0.0, 50.0, 10.0))
    two.edge = 7.0
    self.assertEqual(two.contentsRect(), QRectF(7.0, 0.0, 43.0, 10.0))
    #  Qt keeps what a thing wanted until it is told.
    one.wide = 40.0
    self.assertEqual(
        one.effectiveSizeHint(HINT.PreferredSize).width(), 30.0)
    one.updateGeometry()
    self.assertEqual(
        one.effectiveSizeHint(HINT.PreferredSize).width(), 40.0)
    self.work()

  def test_widgets_in_a_scene(self) -> None:
    """What holds a widget there is a thing of a layout too, and takes the
    words that are written."""
    scene, window, line = QGraphicsScene(), QWidget(), QLineEdit()
    layout = QVBoxLayout(window)
    layout.setContentsMargins(0, 0, 0, 0)
    layout.addWidget(line)
    line.setFixedHeight(10)
    line.setFocus()
    one, base = scene.addWidget(window), QGraphicsLayoutItem
    self.assertFalse(one.uglySide.isOurs())
    base.setGeometry(one, QRectF(5.0, 6.0, 70.0, 30.0))
    self.assertEqual(one.geometry(), QRectF(5.0, 6.0, 70.0, 30.0))
    self.assertEqual((window.width(), window.height()), (70, 30))
    one.setContentsMargins(1.0, 2.0, 3.0, 4.0)
    self.assertEqual(base.getContentsMargins(one), (1.0, 2.0, 3.0, 4.0))
    for high in (10, 25):
      line.setFixedHeight(high)
      self.assertEqual(base.sizeHint(one, HINT.PreferredSize).height(), high)
      if high == 25:
        #  What it wanted before is kept until it is told.
        self.assertEqual(
            one.effectiveSizeHint(HINT.PreferredSize).height(), 10.0)
      base.updateGeometry(one)
      self.assertEqual(
          one.effectiveSizeHint(HINT.PreferredSize).height(), high)
    event = QInputMethodEvent()
    event.setCommitString('needle')
    one.inputMethodEvent(event)
    self.assertEqual(line.text(), 'needle')

  def test_anchors(self) -> None:
    """How far one end is from another."""
    window, one, two = QGraphicsWidget(), Piece(20.0), Piece(20.0)
    layout, end = QGraphicsAnchorLayout(window), Qt.AnchorPoint
    layout.setContentsMargins(0.0, 0.0, 0.0, 0.0)
    layout.setSpacing(3.0)
    for a, b, c, d in ((one, end.AnchorLeft, layout, end.AnchorLeft),
                       (two, end.AnchorRight, layout, end.AnchorRight),
                       (one, end.AnchorTop, layout, end.AnchorTop),
                       (two, end.AnchorTop, layout, end.AnchorTop),
                       (one, end.AnchorBottom, layout, end.AnchorBottom),
                       (two, end.AnchorBottom, layout, end.AnchorBottom)):
      layout.addAnchor(a, b, c, d)
    anchor = layout.addAnchor(one, end.AnchorRight, two, end.AnchorLeft)

    def wide() -> float:
      """How wide all of it wants to be."""
      return layout.effectiveSizeHint(HINT.PreferredSize).width()

    self.assertEqual(wide(), 43.0)
    anchor.setSpacing(17.0)
    self.assertEqual(anchor.spacing(), 17.0)
    self.assertEqual(wide(), 57.0)
    anchor.unsetSpacing()
    self.assertEqual(wide(), 43.0)
    fixed, wider = QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Expanding
    self.assertEqual(anchor.sizePolicy(), fixed)
    anchor.setSizePolicy(wider)
    self.assertEqual(anchor.sizePolicy(), wider)
    layout.setGeometry(QRectF(0.0, 0.0, 200.0, 10.0))
    self.assertGreater(
        two.geometry().left() - one.geometry().right(), 50.0)
    self.work()

  def test_layout_of_a_chart(self) -> None:
    """One whose class is private in C++, with nothing in it."""
    before = QGraphicsLayout.instantInvalidatePropagation()
    self.addCleanup(
        QGraphicsLayout.setInstantInvalidatePropagation, before)
    for wanted in (True, False):
      QGraphicsLayout.setInstantInvalidatePropagation(wanted)
      self.assertEqual(
          QGraphicsLayout.instantInvalidatePropagation(), wanted)
    if 'QtCharts' not in Rituals.getInstalledParts():
      raise unittest.SkipTest('QtCharts is not installed')
    from cutienator.QtCharts import QChart
    chart = QChart()
    one = chart.layout()
    self.assertIs(type(one), QGraphicsLayout)
    self.assertEqual(one.count(), 0)
    self.assertIsNone(one.itemAt(0))
    one.removeAt(0)
    one.activate()
    self.assertTrue(one.isActivated())
    one.invalidate()
    self.assertFalse(one.isActivated())

  def test_effect(self) -> None:
    """An effect that is wider than its item is drawn as wide."""
    scene = QGraphicsScene()
    one, effect = scene.addRect(QRectF(15.0, 15.0, 10.0, 10.0), QPen(
        Qt.PenStyle.NoPen), QColor('red')), Wider()
    one.setGraphicsEffect(effect)
    self.assertEqual(
        effect.boundingRect(), QRectF(10.0, 10.0, 20.0, 20.0))
    look = self.picture(scene)
    self.assertEqual([look.pixelColor(at, 20) for at in (5, 12, 20, 27)],
                     [QColor(name) for name in (
                         'white', 'blue', 'red', 'blue')])

  def test_effect_in_cpp(self) -> None:
    """C++ asks an effect what room it needs, and has it draw."""
    base, seen = QGraphicsEffect, []
    one = written(base, draw=lambda painter: seen.append(
        painter.opacity()))()
    out = QImage(9, 9, QImage.Format.Format_RGB32)
    painter = QPainter(out)
    painter.setOpacity(.5)
    with asQts(one):
      self.assertEqual(base.boundingRectFor(one, BOX), BOX)
      base.draw(one, painter)
    painter.end()
    self.assertEqual(seen, [.5])

  def test_transform_in_cpp(self) -> None:
    """C++ has a change of a program write itself into a matrix."""
    base, matrix = QGraphicsTransform, QMatrix4x4()
    one = written(base, applyTo=lambda which: which.translate(3.0, 4.0))()
    with asQts(one):
      base.applyTo(one, matrix)
    self.assertEqual(matrix.map(QPointF(1.0, 1.0)), QPointF(4.0, 5.0))

  def test_words(self) -> None:
    """A press puts the mark into a text, a second one takes the word; and
    a link tells that it is pressed."""
    stood = []
    for isByName in (False, True):
      scene, between = QGraphicsScene(), Between(isByName)
      text = scene.addText('hay needle straw')
      scene.addItem(between)
      text.setTextInteractionFlags(
          Qt.TextInteractionFlag.TextEditorInteraction)
      text.installSceneEventFilter(between)
      view = QGraphicsView(scene)
      view.resize(300, 100)
      view.show()
      self.app.processEvents()
      middle = view.mapFromScene(text.sceneBoundingRect().center())
      notes = []
      for kind in (QEvent.Type.MouseButtonPress,
                   QEvent.Type.MouseButtonRelease,
                   QEvent.Type.MouseButtonDblClick,
                   QEvent.Type.MouseButtonRelease):
        self.press(view, kind, middle)
        notes.append((text.textCursor().position(),
                      text.textCursor().selectedText()))
      stood.append(notes)
      if isByName:
        self.assertEqual(between.taken, [
            'mousePressEvent', 'mouseDoubleClickEvent'])
      view.close()
    self.assertEqual(stood[1], stood[0])
    self.assertGreater(stood[0][0][0], 0)
    self.assertEqual(stood[0][-1][1], 'needle')

  def press(self, view: QGraphicsView, kind: QEvent.Type, at: QPoint
            ) -> None:
    """Sends an event of the left button to a view."""
    left, none = Qt.MouseButton.LeftButton, Qt.MouseButton.NoButton
    isMove = kind == QEvent.Type.MouseMove
    held = none if kind == QEvent.Type.MouseButtonRelease or isMove else left
    self.app.sendEvent(view.viewport(), QMouseEvent(
        kind, QPointF(at), QPointF(view.viewport().mapToGlobal(at)),
        none if isMove else left, held, Qt.KeyboardModifier.NoModifier))

  def test_links(self) -> None:
    """Both signals of a text with a link in it."""
    scene, text = QGraphicsScene(), QGraphicsTextItem()
    text.setHtml('<a href="far:away">needle needle</a>')
    text.setTextInteractionFlags(
        Qt.TextInteractionFlag.TextBrowserInteraction)
    scene.addItem(text)
    over, pressed = [], []
    text.linkHovered.connect(over.append)
    text.linkActivated.connect(pressed.append)
    view = QGraphicsView(scene)
    view.resize(300, 100)
    view.show()
    self.app.processEvents()
    middle = view.mapFromScene(text.sceneBoundingRect().center())
    kinds = QEvent.Type
    self.press(view, kinds.MouseMove, middle)
    self.assertEqual(over, ['far:away'])
    self.press(view, kinds.MouseMove, QPoint(290, 90))
    self.press(view, kinds.MouseButtonPress, middle)
    self.press(view, kinds.MouseButtonRelease, middle)
    self.assertEqual(pressed, ['far:away'])
    text.linkHovered.emit('one')
    text.linkActivated.emit('two')
    self.assertEqual((over[-1], pressed[-1]), ('one', 'two'))
    view.close()

  def test_from_one_to_the_next(self) -> None:
    """The order the tab key goes in."""
    scene, focus = QGraphicsScene(), Qt.FocusPolicy.StrongFocus
    parts = [QGraphicsWidget() for _ in range(3)]
    for one in parts:
      one.setFocusPolicy(focus)
      scene.addItem(one)
    QGraphicsWidget.setTabOrder(parts[0], parts[2])
    QGraphicsWidget.setTabOrder(parts[2], parts[1])
    self.app.sendEvent(scene, QEvent(QEvent.Type.WindowActivate))
    parts[0].setFocus()
    order = []
    for _ in range(3):
      order.append(parts.index(scene.focusItem()))
      scene.focusNextPrevChild(True)
    self.assertEqual(order, [0, 2, 1])
