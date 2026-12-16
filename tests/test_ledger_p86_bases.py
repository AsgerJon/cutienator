"""
TestLedgerP86Bases tests six cute classes that were built on no cute class
though Qt builds each on a class of another package (the ledger's P86,
mended by hand on 2026-12-16): QQmlWebChannel, QWaylandQuickItem,
QWaylandQtShellChrome, QCanvasPainterItem, QCanvasPainterItemRenderer and
QCanvasPainterWidget. A test of a package Qt does not have here is skipped.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import importlib
import json
import sys
import weakref
from typing import TYPE_CHECKING
from unittest import SkipTest

from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

from cutienator.occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Tuple

#  Package, class, and the package and the name of what Qt builds it on.
SIX = (
    ('QtWebChannelQuick', 'QQmlWebChannel', 'QtWebChannel', 'QWebChannel'),
    ('QtWaylandCompositor', 'QWaylandQuickItem', 'QtQuick', 'QQuickItem'),
    ('QtWaylandCompositorQtShell', 'QWaylandQtShellChrome', 'QtQuick',
     'QQuickItem'),
    ('QtCanvasPainter', 'QCanvasPainterItem', 'QtQuick', 'QQuickRhiItem'),
    ('QtCanvasPainter', 'QCanvasPainterItemRenderer', 'QtQuick',
     'QQuickRhiItemRenderer'),
    ('QtCanvasPainter', 'QCanvasPainterWidget', 'QtWidgets', 'QRhiWidget'),
)


class TestLedgerP86Bases(BaseTest):
  """Tests of six classes on the classes Qt builds them on."""

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  HELPERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    from cutienator.QtCore import QCoreApplication
    from cutienator.QtWidgets import QApplication
    cls.app = QCoreApplication.instance()
    if cls.app is None:
      cls.app = QApplication(sys.argv[:1])

  @staticmethod
  def _need(*partNames: str) -> None:
    """Skips the test where Qt lacks one of the packages here."""
    for partName in partNames:
      if partName not in Rituals.getInstalledParts():
        raise SkipTest('%s is not installed here' % partName)

  @staticmethod
  def _settle() -> None:
    """Has Qt remove what it was asked to."""
    from cutienator.QtCore import QCoreApplication, QEvent
    for _ in range(2):
      gc.collect()
      QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)

  @staticmethod
  def _wire() -> Tuple[Any, List[Any]]:
    """Gives a transport standing for a web page, and the list it writes
    each message it is sent into."""
    from cutienator.QtCore import QJsonDocument, QJsonObject
    from cutienator.QtWebChannel import QWebChannelAbstractTransport
    heard = []  # type: List[Any]

    class Wire(QWebChannelAbstractTransport):
      """A web page that writes down what it is sent."""

      def sendMessage(self, message: QJsonObject) -> None:
        """Writes down one message."""
        heard.append(json.loads(bytes(QJsonDocument(message).toJson(
            QJsonDocument.JsonFormat.Compact)).decode()))

    return Wire(), heard

  @staticmethod
  def _ask(wire: Any, heard: List[Any]) -> List[str]:
    """Gives the names a web page is told of as it begins."""
    from cutienator.QtCore import QJsonDocument
    del heard[:]
    begin = QJsonDocument.fromJson(b'{"type": 3, "id": 1}').object()
    wire.messageReceived.emit(begin, wire)
    answer, = heard
    return sorted(answer['data'])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE CLASSES  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_each_is_built_on_the_class_of_qt(self) -> None:
    """The next class of Qt in the order of each is the one Qt builds it
    on. No Qt is needed for that."""
    for partName, name, basePart, baseName in SIX:
      with self.subTest(name=name):
        cls = getattr(
            importlib.import_module('cutienator.%s' % partName), name)
        base = getattr(
            importlib.import_module('cutienator.%s' % basePart), baseName)
        order = [one for one in cls.__mro__ if '__qt_class__' in vars(one)]
        self.assertIs(order[0], cls)
        self.assertIs(order[1], base)
        self.assertEqual(
            cls.__watched_by_qt__, name != 'QCanvasPainterItemRenderer')

  def test_what_a_program_has_to_write(self) -> None:
    """The abstract methods of a base class that Qt writes itself in the
    class are none any more: 'createItemRenderer' alone is left."""
    from cutienator.QtCanvasPainter import QCanvasPainterItem
    from cutienator.QtCanvasPainter import QCanvasPainterItemRenderer
    from cutienator.QtCanvasPainter import QCanvasPainterWidget
    for cls, missing in (
        (QCanvasPainterItem, ('createItemRenderer',)),
        (QCanvasPainterItemRenderer, ()),
        (QCanvasPainterWidget, ())):
      with self.subTest(cls=cls.__name__):
        self.assertEqual(
            type.__getattribute__(cls, '__missing_implementations__'),
            missing)

  def test_a_class_run_leaves_them(self) -> None:
    """The heading of each file names no tool of 'dev_tooling': a hand
    keeps it whole."""
    for partName, name, _, __ in SIX:
      with self.subTest(name=name):
        package = importlib.import_module('cutienator.%s' % partName)
        module = importlib.import_module(
            '.%s' % package.__class_files__[name], package.__name__)
        with open(module.__file__, encoding='utf-8') as file:
          head = file.read().partition('from __future__')[0]
        said = ' '.join(head.replace('#', ' ').split())
        self.assertNotIn('Written by dev_tooling', said)
        self.assertIn('kept by hand, whole', said)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WEB CHANNEL  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_web_channel_of_qml(self) -> None:
    """A 'WebChannel' QML made is a QQmlWebChannel in Python, with the list
    of its objects: it came as a QWebChannel."""
    self._need('QtQml', 'QtWebChannel', 'QtWebChannelQuick')
    from cutienator.QtCore import QUrl
    from cutienator.QtQml import QQmlComponent, QQmlEngine
    from cutienator.QtWebChannel import QWebChannel
    from cutienator.QtWebChannelQuick import QQmlWebChannel
    engine = QQmlEngine()
    component = QQmlComponent(engine)
    component.setData(
        b'import QtQml\nimport QtWebChannel\nQtObject {\n'
        b'property var inner: QtObject { id: a; WebChannel.id: "a" }\n'
        b'property var channel: WebChannel { registeredObjects: [a] } }',
        QUrl())
    if component.isError():
      self.skipTest(component.errorString())
    made = component.create()
    channel = made.property('channel').value()
    self.assertIs(type(channel), QQmlWebChannel)
    self.assertIsInstance(channel, QWebChannel)
    listed, = channel.registeredObjects()
    self.assertIs(listed, made.property('inner').value())
    wire, heard = self._wire()
    channel.connectTo(wire)
    self.assertEqual(self._ask(wire, heard), ['a'])
    made.deleteLater()
    engine.deleteLater()
    self._settle()

  def test_what_a_web_channel_has(self) -> None:
    """The functions and the signal of QWebChannel and of QObject."""
    self._need('QtQml', 'QtWebChannel', 'QtWebChannelQuick')
    from cutienator.QtCore import QObject, QVariant
    from cutienator.QtWebChannel import QWebChannel
    from cutienator.QtWebChannelQuick import QQmlWebChannel
    channel, told = QQmlWebChannel(), []
    wire, heard = self._wire()
    channel.setObjectName('mine')
    self.assertEqual(channel.objectName(), 'mine')
    self.assertTrue(channel.inherits('QWebChannel'))
    channel.blockUpdatesChanged.connect(told.append)
    channel.setBlockUpdates(True)
    channel.setPropertyUpdateInterval(40)
    self.assertEqual(told, [True])
    self.assertEqual(channel.propertyUpdateInterval(), 40)
    page, other, third = QObject(), QObject(), QObject()
    channel.registerObject('page', page)
    channel.registerObjects({'other': other})
    channel.registerObjects({'third': QVariant(third)})
    channel.connectTo(wire)
    self.assertEqual(
        self._ask(wire, heard), ['other', 'page', 'third'])
    self.assertEqual(len(channel.transports()), 1)
    self.assertEqual(len(channel.registeredObjects()), 0)
    known = dict(QWebChannel.registeredObjects(channel))
    self.assertIs(known['page'], page)
    channel.deregisterObject(page)
    self.assertEqual(self._ask(wire, heard), ['other', 'third'])
    channel.disconnectFrom(wire)
    self.assertEqual(len(channel.transports()), 0)
    with self.assertRaises(DispatchException):
      channel.connectTo(3)

  def test_how_long_a_web_channel_lives(self) -> None:
    """One nothing holds is removed, as every QObject Python made; one with
    a parent stays, and so does one whose list is held."""
    self._need('QtQml', 'QtWebChannel', 'QtWebChannelQuick')
    from cutienator.QtCore import QObject
    from cutienator.QtWebChannelQuick import QQmlWebChannel
    told = []  # type: List[Any]
    channel = QQmlWebChannel()
    channel.destroyed.connect(lambda *_: told.append('destroyed'))
    seen = weakref.ref(channel)
    del channel
    self._settle()
    self.assertIsNone(seen())
    self.assertEqual(told, ['destroyed'])
    parent = QObject()
    seen = weakref.ref(QQmlWebChannel(parent))
    self._settle()
    kept, = parent.children()
    self.assertIs(kept, seen())
    listed = QQmlWebChannel().registeredObjects()
    self._settle()
    self.assertEqual(len(listed), 0)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CANVAS PAINTER # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _draw(self, makeRenderer: Any) -> Dict[str, Any]:
    """Draws three frames of a canvas item on the Null backend, and gives
    what made them."""
    from cutienator.QtCanvasPainter import QCanvasPainterItem
    from cutienator.QtQuick import QQuickRenderControl, QQuickRenderTarget
    from cutienator.QtQuick import QQuickWindow, QSGRendererInterface
    QQuickWindow.setSceneGraphBackend('rhi')
    QQuickWindow.setGraphicsApi(QSGRendererInterface.GraphicsApi.Null)
    kept = dict()  # type: Dict[str, Any]

    class Item(QCanvasPainterItem):
      """An item of the program."""

      def createItemRenderer(self) -> Any:
        """A new renderer, kept, as Qt owns it from here on."""
        kept['renderer'] = makeRenderer()
        return kept['renderer']

    control = kept['control'] = QQuickRenderControl()
    window = kept['window'] = QQuickWindow(control)
    window.resize(64, 48)
    item = kept['item'] = Item()
    item.setParentItem(window.contentItem())
    item.setWidth(64)
    item.setHeight(48)
    if not control.initialize():
      raise SkipTest('Qt Quick has no QRhi here')
    for turn in range(3):
      if turn == 1:
        #  The window draws into what the item has made for itself.
        window.setRenderTarget(QQuickRenderTarget.fromRhiRenderTarget(
            kept['renderer'].renderTarget()))
      item.update()
      control.polishItems()
      control.beginFrame()
      control.sync()
      control.render()
      control.endFrame()
    return kept

  def test_a_canvas_item_is_drawn(self) -> None:
    """An item of a program in a scene of Qt Quick: the functions of its
    base classes put it there and its renderer paints, with what the base
    class of that gives."""
    self._need('QtQuick', 'QtCanvasPainter')
    from cutienator.QtCanvasPainter import QCanvasPainterItemRenderer
    notes = []  # type: List[Tuple]

    class Renderer(QCanvasPainterItemRenderer):
      """Writes down what Qt calls."""

      def initializeResources(self, painter: Any) -> None:
        """Qt made the painter."""
        notes.append(('initializeResources', type(painter).__name__))

      def synchronizeData(self, item: Any) -> None:
        """Takes what it needs of the item."""
        notes.append(('synchronizeData', item.width()))

      def paint(self, painter: Any) -> None:
        """Paints."""
        notes.append((
            'paint', type(painter).__name__, type(self.rhi()).__name__,
            type(self.renderTarget()).__name__))

    kept = self._draw(Renderer)
    self.assertEqual(
        notes[0], ('initializeResources', 'QCanvasPainter'))
    self.assertIn(('synchronizeData', 64.0), notes)
    self.assertEqual(notes[-1][:3], ('paint', 'QCanvasPainter', 'QRhi'))
    self.assertNotEqual(notes[-1][3], 'NoneType')
    found, = kept['window'].contentItem().childItems()
    self.assertIs(found, kept['item'])
    self.assertEqual(kept['item'].sampleCount(), 1)

  def test_a_renderer_writing_all_anew(self) -> None:
    """'initialize', 'render' and 'synchronize' of a program around those of
    Qt: 'super()' runs the ones of QCanvasPainterItemRenderer."""
    self._need('QtQuick', 'QtCanvasPainter')
    from cutienator.QtCanvasPainter import QCanvasPainterItemRenderer
    notes = []  # type: List[str]

    class Renderer(QCanvasPainterItemRenderer):
      """Writes down what Qt calls."""

      def initialize(self, cb: Any) -> None:
        """Around Qt's own."""
        notes.append('initialize')
        super().initialize(cb)

      def synchronize(self, item: Any) -> None:
        """Around Qt's own."""
        notes.append('synchronize')
        super().synchronize(item)

      def render(self, cb: Any) -> None:
        """Around Qt's own."""
        notes.append('render')
        super().render(cb)
        notes.append('rendered')

      def paint(self, painter: Any) -> None:
        """Paints."""
        notes.append('paint')

    self._draw(Renderer)
    self.assertIn('initialize', notes)
    self.assertIn('synchronize', notes)
    place = notes.index('render')
    self.assertEqual(
        notes[place:place + 3], ['render', 'paint', 'rendered'])

  def test_a_renderer_by_itself(self) -> None:
    """It is made as it is, has no painter yet, and 'initialize' takes
    None, as Qt hands it."""
    self._need('QtQuick', 'QtCanvasPainter')
    from cutienator.QtCanvasPainter import QCanvasPainterItemRenderer
    made = QCanvasPainterItemRenderer()
    self.assertIsNone(made.painter())
    self.assertIsNone(made.rhi())
    made.initialize(None)
    with self.assertRaises(DispatchException):
      made.initialize(3)

  def test_a_canvas_item_by_itself(self) -> None:
    """'createRenderer', which Qt lets no class write, is refused."""
    self._need('QtQuick', 'QtCanvasPainter')
    from cutienator.QtCanvasPainter import QCanvasPainterItem

    class Own(QCanvasPainterItem):
      """An item of the program."""

      def createItemRenderer(self) -> None:
        """Nothing."""

    class Wrong(Own):
      """Writes 'createRenderer' as well."""

      def createRenderer(self) -> None:
        """Nothing."""

    parent = Own()
    child = Own(parent)
    self.assertIs(child.parentItem(), parent)
    with self.assertRaises(TypeError) as caught:
      Wrong()
    self.assertIn('createRenderer', str(caught.exception))

  def test_a_canvas_widget(self) -> None:
    """It is a widget: it has a size, a parent and goes with it, and is
    removed where nothing holds it."""
    self._need('QtWidgets', 'QtCanvasPainter')
    from cutienator.QtCanvasPainter import QCanvasPainterWidget
    from cutienator.QtCore import QSize
    from cutienator.QtWidgets import QRhiWidget, QWidget
    window, told = QWidget(), []

    class Own(QCanvasPainterWidget):
      """A widget of the program."""

      def resizeEvent(self, event: Any) -> None:
        """Hears of the size."""
        told.append(event.size().width())
        super().resizeEvent(event)

    own = Own(window)
    own.resize(120, 90)
    own.setColorBufferFormat(QRhiWidget.TextureFormat.RGBA8)
    own.setFixedColorBufferSize(QSize(30, 20))
    window.show()
    self._settle()
    self.assertEqual((own.width(), own.height()), (120, 90))
    self.assertIn(120, told)
    self.assertEqual(own.fixedColorBufferSize().width(), 30)
    self.assertIs(own.parentWidget(), window)
    with self.assertRaises(TypeError):
      QCanvasPainterWidget(None, own.windowFlags())
    window.deleteLater()
    self._settle()
    with self.assertRaises(RuntimeError):
      own.width()
    seen = weakref.ref(QCanvasPainterWidget())
    self._settle()
    self.assertIsNone(seen())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WAYLAND  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_wayland_item(self) -> None:
    """It is an item of Qt Quick: it has a place and goes into another."""
    self._need('QtQuick', 'QtWaylandCompositor')
    from cutienator.QtQuick import QQuickItem
    from cutienator.QtWaylandCompositor import QWaylandQuickItem
    outer, told = QQuickItem(), []
    one = QWaylandQuickItem(outer)
    one.widthChanged.connect(lambda: told.append(one.width()))
    one.setWidth(40.0)
    one.setPaintEnabled(False)
    self.assertEqual(told, [40.0])
    self.assertFalse(one.isPaintEnabled())
    self.assertIsNone(one.surface())
    found, = outer.childItems()
    self.assertIs(found, one)
    self.assertIs(one.parentItem(), outer)

  def test_a_wayland_chrome(self) -> None:
    """The frame of a window of the Qt shell is an item of Qt Quick."""
    self._need('QtQuick', 'QtWaylandCompositorQtShell')
    from cutienator.QtQuick import QQuickItem
    from cutienator.QtWaylandCompositorQtShell import QWaylandQtShellChrome
    outer = QQuickItem()
    one = QWaylandQtShellChrome(outer)
    one.setHeight(30.0)
    self.assertEqual(one.height(), 30.0)
    self.assertIs(one.parentItem(), outer)
    self.assertIsNone(one.shellSurfaceItem())
