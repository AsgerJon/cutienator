"""
TestViewAskedAsQtDoes hands events to a QQuickView, and to what Qt gives of
a scene, by their functions, the way it goes for an object Qt made itself.
By hand: a view wants something of QML in it, and an event a place.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import Any, List

from cutienator.QtCore import QByteArray, QCoreApplication, QEvent, QPointF
from cutienator.QtCore import QSize, QSizeF, QUrl, Qt
from cutienator.QtGui import QFocusEvent, QKeyEvent, QMouseEvent
from cutienator.QtGui import QResizeEvent, QRhiTexture, QWindow
from cutienator.QtQml import QQmlComponent
from cutienator.QtQuick import QNativeInterface, QQuickItem
from cutienator.QtQuick import QQuickItemGrabResult, QQuickRenderControl
from cutienator.QtQuick import QQuickRhiItem, QQuickRhiItemRenderer
from cutienator.QtQuick import QQuickView
from cutienator.QtQuick import QQuickWindow

from tests.called_by_name import asQts, written
from tests.quick_scene import QuickScene

KIND, FREE = QEvent.Type, Qt.KeyboardModifier.NoModifier
LEFT, NONE = Qt.MouseButton.LeftButton, Qt.MouseButton.NoButton
SCENE = b'''import QtQuick
Rectangle {
  width: 40; height: 30; focus: true
  property string said: ""
  Keys.onPressed: (event) => { said += "+" + event.text }
  Keys.onReleased: (event) => { said += "-" + event.text }
  MouseArea {
    anchors.fill: parent
    onPressed: (mouse) => { parent.said += "p" + mouse.x }
    onPositionChanged: (mouse) => { parent.said += "m" + mouse.x }
    onReleased: (mouse) => { parent.said += "r" + mouse.x }
  }
}
'''


class TestViewAskedAsQtDoes(QuickScene):
  """QQuickView, QQuickItemGrabResult, a point, a texture of another."""

  def view(self) -> Any:
    """Gives a view that is taken for Qt's, and what it shows."""
    one = QQuickView()
    component = QQmlComponent(one.engine())
    component.setData(QByteArray(SCENE), QUrl('file:///a.qml'))
    root = component.create()
    self.assertEqual(component.errorString(), '')
    one.setContent(QUrl('file:///a.qml'), component, root)
    self.held = [one, component, root]  # type: List[Any]
    ugly = one.uglySide
    ugly.__is_ours__ = False
    self.addCleanup(setattr, ugly, '__is_ours__', True)
    return one, root

  def test_mouse(self) -> None:
    """The button goes down, the mouse moves, and the button comes up."""
    one, root = self.view()

    def said(name: str, kind: Any, x: float, button: Any,
             buttons: Any) -> str:
      """Hands an event to a function, and gives what the scene says."""
      at = QPointF(x, 5.)
      getattr(one, name)(QMouseEvent(kind, at, at, button, buttons, FREE))
      return root.property('said').toString()

    self.assertEqual(said('mousePressEvent', KIND.MouseButtonPress, 3.,
                          LEFT, LEFT), 'p3')
    self.assertEqual(said('mouseMoveEvent', KIND.MouseMove, 8.,
                          NONE, LEFT), 'p3m8')
    self.assertEqual(said('mouseReleaseEvent', KIND.MouseButtonRelease, 9.,
                          LEFT, NONE), 'p3m8r9')

  def test_keys(self) -> None:
    """A key goes down and comes up, where the window has the keys."""
    one, root = self.view()
    QCoreApplication.sendEvent(one, QFocusEvent(
        KIND.FocusIn, Qt.FocusReason.OtherFocusReason))
    self.assertIs(one.activeFocusItem(), root)
    one.keyPressEvent(QKeyEvent(
        KIND.KeyPress, Qt.Key.Key_A.value, FREE, 'a'))
    self.assertEqual(root.property('said').toString(), '+a')
    one.keyReleaseEvent(QKeyEvent(
        KIND.KeyRelease, Qt.Key.Key_B.value, FREE, 'b'))
    self.assertEqual(root.property('said').toString(), '+a-b')

  def test_sizes(self) -> None:
    """The scene follows the window, or the window the scene."""
    one, root = self.view()
    one.resizeEvent(QResizeEvent(QSize(50, 60), QSize(40, 30)))
    self.assertEqual(one.contentItem().size(), QSizeF(50., 60.))
    modes = QQuickView.ResizeMode
    one.setResizeMode(modes.SizeViewToRootObject)
    root.setWidth(70.)
    root.setHeight(55.)
    self.assertEqual(one.size(), QSize(40, 30))
    #  A view waits for its timer, and takes no event for the same.
    one.timerEvent(None)
    self.assertEqual(one.size(), QSize(70, 55))

  def test_grabbed_picture(self) -> None:
    """The answer to 'grabToImage' says when the picture is there."""
    item = QQuickItem()
    item.setSize(QSizeF(4., 3.))
    real = QWindow()
    real.resize(64, 48)
    real.show()
    self.addCleanup(real.close)
    #  Qt grabs nothing of a window that nobody can see.
    control = written(QQuickRenderControl, renderWindow=real)()
    item.setParentItem(self.scene(control).contentItem())
    told = []  # type: List[int]
    result = item.grabToImage()
    self.assertIsInstance(result, QQuickItemGrabResult)
    self.assertFalse(result.uglySide.isOurs())
    result.ready.connect(lambda: told.append(1))
    self.assertIs(result.event(QEvent(KIND.Show)), False)
    self.assertEqual(told, [])
    #  Qt's own number for it, 'Event_Grab_Completed'.
    self.assertIs(result.event(QEvent(KIND(KIND.User.value + 1))), True)
    self.assertEqual(told, [1])

  def test_grabbed_point(self) -> None:
    """An item takes the point that touches it, by its number. The point of
    the mouse is one as well, and Qt knows it with no screen to touch."""
    seen = []  # type: List[Any]

    class Own(QQuickItem):
      """Grabs a point that is not there, and the one that is."""

      def mousePressEvent(self, event: QMouseEvent) -> None:
        """Notes who has the point."""
        point = event.points()[0]
        seen.append(event.exclusiveGrabber(point))
        for number in (point.id() + 5, point.id()):
          self.grabTouchPoints([number])
          seen.append(event.exclusiveGrabber(point))

    window, item, at = self.scene(), Own(), QPointF(5., 5.)
    item.setSize(QSizeF(20., 20.))
    item.setAcceptedMouseButtons(LEFT)
    item.setParentItem(window.contentItem())
    for kind, buttons in ((KIND.MouseButtonPress, LEFT),
                          (KIND.MouseButtonRelease, NONE)):
      QCoreApplication.sendEvent(
          window, QMouseEvent(kind, at, at, LEFT, buttons, FREE))
    self.assertEqual(seen, [None, None, item])

  def test_texture_of_another(self) -> None:
    """A texture a program has already, one of them of a video."""
    window = self.scene()
    base, flag = QNativeInterface.QSGOpenGLTexture, QRhiTexture.Flag
    for name, isVideo in (
        ('fromNative', False), ('fromNativeExternalOES', True)):
      with self.subTest(name=name):
        one = getattr(base, name)(5, window, QSize(6, 7))
        self.assertEqual(one.textureSize(), QSize(6, 7))
        self.assertIs(bool(
            one.rhiTexture().flags() & flag.ExternalOES), isVideo)

  def test_asked_while_drawing(self) -> None:
    """What Qt hands an item as it draws goes on to another one."""
    renderer = written(QQuickRhiItemRenderer)()
    heard = []  # type: List[Any]
    other = written(
        QQuickRhiItem, updatePaintNode=lambda node, given: heard.append(
            given.uglySide.getAddress()))

    class Own(QQuickRhiItem):
      """Hands what it is handed to another item."""

      def createRenderer(self) -> Any:
        """One that draws nothing."""
        return renderer

      def updatePaintNode(self, node: Any, data: Any) -> Any:
        """Asks the other one through C++."""
        made = super().updatePaintNode(node, data)
        heard.append(data.uglySide.getAddress())
        with asQts(other()) as one:
          QQuickRhiItem.updatePaintNode(one, None, data)
        return made

    item = Own()
    item.setSize(QSizeF(20., 10.))
    item.setParentItem(self.scene().contentItem())
    self.frame()
    self.assertEqual(len(heard), 2)
    self.assertEqual(heard[0], heard[1])
    self.assertIsInstance(self.window, QQuickWindow)
