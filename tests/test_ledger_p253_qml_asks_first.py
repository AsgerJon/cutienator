"""
Ledger P253: QML reads every property of an object, and writes what its
animations give, by the function moc wrote, past the object itself. For the
properties a cute class looks at first it asks the object now; and so does a
QPropertyAnimation of an object Qt made itself.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import tempfile
import time
from typing import Any, Callable, List
from unittest import TestCase

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.QtCore import QByteArray, QCoreApplication, QEvent  # NOQA
from cutienator.QtCore import QObject, QPropertyAnimation, QTimer  # NOQA
from cutienator.QtCore import QUrl  # NOQA
from cutienator.QtWidgets import QApplication  # NOQA
from cutienator.cute import Property  # NOQA
from cutienator.occult import Rituals  # NOQA

SVG = b"""<svg xmlns="http://www.w3.org/2000/svg" width="9" height="9">
<rect width="5" height="5"/></svg>"""


def _part(name: str) -> Any:
  """A part of Qt, or None where it is not here."""
  if name not in Rituals.getInstalledParts():
    return None
  return __import__('cutienator.%s' % name, fromlist=['x'])


class _InQml(TestCase):
  """What the tests share."""

  __needed_parts__ = ('QtQml', 'QtQuick', 'Qt3DExtras', 'QtSvg')

  @classmethod
  def setUpClass(cls) -> None:
    """There is one application."""
    cls.app = QApplication.instance() or QApplication([])

  def setUp(self) -> None:
    """The parts have to be here."""
    for name in self.__needed_parts__:
      if _part(name) is None:
        self.skipTest('%s is not here' % name)
    self.engine = _part('QtQml').QQmlEngine()
    self.made = []  # type: List[QObject]

  def tearDown(self) -> None:
    """What QML made goes, and its animations with it."""
    for each in self.made:
      each.deleteLater()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)

  def _make(self, text: str, **held: Any) -> Any:
    """Makes the object of a text of QML that sees some objects by name."""
    for name, each in held.items():
      self.engine.rootContext().setContextProperty(name, each)
    component = _part('QtQml').QQmlComponent(self.engine)
    component.setData(('import QtQuick\n' + text).encode(), QUrl())
    self.assertFalse(component.isError(), component.errorString())
    made = component.beginCreate(self.engine.rootContext())
    self.made.append(made)
    component.completeCreate()
    return made

  def _run(self, isDone: Callable[[], bool] = lambda: False) -> None:
    """Runs the loop until something is so, or an exception ends it; for
    ten seconds at most, however busy the machine is."""
    asking = QTimer()
    ending = time.monotonic() + 10

    def ask() -> None:
      """Ends the loop."""
      if isDone() or time.monotonic() > ending:
        self.app.quit()

    asking.timeout.connect(ask)
    asking.start(5)
    try:
      self.app.exec()
    finally:
      asking.stop()


class TestObjectsOfTheProgram(_InQml):
  """The program made them and hands them to QML."""

  def test_reading(self) -> None:
    """A QSvgRenderer with nothing loaded has no frame to read."""
    svg = _part('QtSvg').QSvgRenderer()
    made = self._make('Item { property int got: svg.currentFrame + 1 }',
                      svg=svg)
    self.assertEqual(made.property('got'), 1)
    made = self._make('''Item { property int got
        Component.onCompleted: got = svg.currentFrame + 2 }''', svg=svg)
    self.assertEqual(made.property('got'), 2)

  def test_animations(self) -> None:
    """Each kind raises out of 'exec' what 'setRings' raises, and leaves a
    number that is good."""
    for text in (
        'NumberAnimation { %s; from: 9; to: 0; duration: 40 }',
        'SmoothedAnimation { %s; to: 0; duration: 40 }',
        'SpringAnimation { %s; to: 0; spring: 9; damping: 1 }',
        'SequentialAnimation { PropertyAction { %s; value: 0 } }'):
      with self.subTest(text):
        mesh = _part('Qt3DExtras').QSphereMesh()
        asked = 'target: mesh; property: "rings"'
        text = text % asked
        with self.assertRaises(ValueError):
          self._make('Item { %s }' % text.replace(
              '{', '{ running: true;', 1), mesh=mesh)
          self._run()
        self.assertGreater(mesh.rings(), 0)

  def test_a_good_animation(self) -> None:
    """It goes on to its end, and the binding hears of it."""
    mesh = _part('Qt3DExtras').QSphereMesh()
    made = self._make('''Item { property int got: mesh.rings
        NumberAnimation { running: true; target: mesh; property: "rings"
        from: 9; to: 5; duration: 40 } }''', mesh=mesh)
    self._run(lambda: mesh.rings() == 5)
    self.assertEqual(mesh.rings(), 5)
    self.assertEqual(made.property('got'), 5)

  def test_its_own_property_by_that_name(self) -> None:
    """A property 'rings' of a class of the program is its own."""

    class Mine(_part('Qt3DExtras').QSphereMesh):
      """Any number does."""

      __number__ = 5

      @Property(int)
      def rings(self) -> int:
        """The number."""
        return self.__number__

      @rings.setter
      def rings(self, number: int) -> None:
        self.__number__ = number

    mine = Mine()
    made = self._make('''Item { property int got: mine.rings
        NumberAnimation { running: true; target: mine; property: "rings"
        to: 0; duration: 40 } }''', mine=mine)
    self.assertEqual(made.property('got'), 5)
    self._run(lambda: mine.rings == 0)
    self.assertEqual(mine.rings, 0)

  def test_a_view_of_its_own(self) -> None:
    """QML that came with a QQuickView, before the object was made."""
    with tempfile.TemporaryDirectory() as folder:
      name = os.path.join(folder, 'a.qml')
      with open(name, 'w', encoding='utf-8') as file:
        file.write('''import QtQuick
        Item { property var svg: null
        property int got: svg ? svg.currentFrame + 1 : -1 }''')
      view = _part('QtQuick').QQuickView()
      view.setSource(QUrl.fromLocalFile(name))
      item = view.rootObject()
      self.assertEqual(item.property('got'), -1)
      svg = _part('QtSvg').QSvgRenderer()
      item.setProperty('svg', svg)
      self.assertEqual(item.property('got'), 1)
      view.deleteLater()
      QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)

  def test_no_type_of_qml(self) -> None:
    """QML makes no object of a class built on QSphereMesh, and says so."""

    class Ball(_part('Qt3DExtras').QSphereMesh):
      """A class of the program."""

    with self.assertRaises(NotImplementedError):
      _part('QtQml').qmlRegisterType(Ball, 'P253', 1, 0, 'Ball')


class TestObjectsOfQt(_InQml):
  """Qt made them, so they ask nobody themselves."""

  __needed_parts__ = ('QtQml', 'QtQuick', 'Qt3DExtras', 'QtSvgWidgets')

  def test_an_animation_of_one(self) -> None:
    """QML makes the sphere, and a QPropertyAnimation moves it."""
    if _part('Qt3DQuickExtras') is None:
      self.skipTest('Qt3DQuickExtras is not here')
    base = _part('Qt3DExtras').QSphereMesh

    class Moving(QPropertyAnimation):
      """Writes its step anew, and hands it on."""

      def updateCurrentValue(self, value: Any) -> None:
        """Hands it on."""
        super().updateCurrentValue(value)

    component = _part('QtQml').QQmlComponent(self.engine)
    component.setData(b'''import Qt3D.Extras
        SphereMesh { rings: 9; slices: 9 }''', QUrl())
    if component.isError():
      self.skipTest('Qt3D.Extras is not here for QML')
    ball = component.create()
    self.assertIsInstance(ball, base)
    self.assertFalse(ball.__asks_itself__)
    for kind, name in ((QPropertyAnimation, b'rings'),
                       (Moving, b'slices')):
      with self.subTest(kind.__name__):
        moving = kind()
        moving.setPropertyName(name)
        moving.setTargetObject(ball)
        moving.setDuration(40)
        moving.setStartValue(9)
        moving.setEndValue(0)
        moving.start()
        with self.assertRaises(ValueError):
          self._run()
        moving.stop()
    self.assertGreater(ball.rings(), 0)
    self.assertGreater(ball.slices(), 0)

  def test_one_that_cannot_be_read_yet(self) -> None:
    """Qt reads the property as an animation is told of it."""
    widget = _part('QtSvgWidgets').QSvgWidget()
    svg = widget.renderer()
    with self.assertRaises(RuntimeError):
      QPropertyAnimation(svg, b'currentFrame')
    moving = QPropertyAnimation()
    moving.setTargetObject(svg)
    with self.assertRaises(RuntimeError):
      moving.setPropertyName(b'currentFrame')
    widget.load(QByteArray(SVG))
    moving.setPropertyName(b'currentFrame')
    self.assertEqual(moving.propertyName(), b'currentFrame')
    self.assertIs(moving.targetObject(), svg)
    other = QPropertyAnimation(QObject(), b'nothing')
    self.assertEqual(other.propertyName(), b'nothing')
