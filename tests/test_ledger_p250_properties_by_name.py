"""
Ledger P250: a property has other ways to it than the function that sets it:
'setProperty', a QMetaProperty, a QPropertyAnimation and QML. What the
function of the cute class looks at, or mends, holds for each of them now.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import subprocess
import sys
from typing import Any, List
from unittest import TestCase

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.QtCore import QCoreApplication, QEvent, QObject  # NOQA
from cutienator.QtCore import QMetaProperty, QPropertyAnimation  # NOQA
from cutienator.QtCore import QSize, QTimer, QVariant  # NOQA
from cutienator.QtGui import QFontDatabase, QTextDocument  # NOQA
from cutienator.QtWidgets import QApplication, QCalendarWidget  # NOQA
from cutienator.QtWidgets import QColumnView, QDockWidget  # NOQA
from cutienator.QtWidgets import QFontComboBox, QGraphicsScene  # NOQA
from cutienator.QtWidgets import QTableWidget, QTextEdit  # NOQA
from cutienator.cute import CheckedProperties, Property  # NOQA
from cutienator.occult import Rituals  # NOQA


def _part(name: str) -> Any:
  """A part of Qt, or None where it is not here."""
  if name not in Rituals.getInstalledParts():
    return None
  return __import__('cutienator.%s' % name, fromlist=['x'])


def _property(held: QObject, name: str) -> QMetaProperty:
  """The property of an object as its meta-object has it."""
  meta = QObject.metaObject(held)
  return meta.property(meta.indexOfProperty(name))


def _shape(name: str) -> Any:
  """A shape of Qt3DExtras."""
  return getattr(_part('Qt3DExtras'), name)()


class _Named(TestCase):
  """What the tests share."""

  @classmethod
  def setUpClass(cls) -> None:
    """There is one application."""
    cls.app = QApplication.instance() or QApplication([])

  def _remove(self, *objects: Any) -> None:
    """Has Qt remove some objects."""
    for each in objects:
      each.deleteLater()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)


class TestShapes(_Named):
  """A sphere of 0 rings had Qt write past the end of its memory."""

  def setUp(self) -> None:
    """The part has to be here."""
    if _part('Qt3DExtras') is None:
      self.skipTest('Qt3DExtras is not here')

  def test_every_way_refuses_it(self) -> None:
    """The error of 'setRings' comes out of each, and nothing is set."""
    for name in ('QSphereMesh', 'QConeMesh', 'QCylinderMesh', 'QTorusMesh',
                 'QSphereGeometry', 'QConeGeometryView'):
      with self.subTest(name):
        mesh = _shape(name)
        mesh.setRings(9)
        with self.assertRaises(ValueError):
          mesh.setProperty('rings', 0)
        with self.assertRaises(ValueError):
          mesh.setProperty('rings', QVariant())
        with self.assertRaises(ValueError):
          _property(mesh, 'rings').write(mesh, 0)
        moving = QPropertyAnimation(mesh, b'rings')
        moving.setDuration(50)
        moving.setStartValue(6)
        moving.setEndValue(0)
        with self.assertRaises(ValueError):
          moving.start()
          moving.setCurrentTime(50)
        moving.stop()
        self.assertGreater(mesh.rings(), 0)

  def test_what_is_good_goes_on(self) -> None:
    """A good value is set, a text of one as well, as Qt converts it, and a
    word of the program is no property of Qt."""
    mesh = _shape('QSphereMesh')
    self.assertTrue(mesh.setProperty('rings', 9))
    self.assertEqual(mesh.rings(), 9)
    self.assertEqual(mesh.property('rings'), 9)
    self.assertTrue(mesh.setProperty('rings', '7'))
    self.assertEqual(_property(mesh, 'rings').read(mesh), 7)
    self.assertFalse(mesh.setProperty('rings', 'x'))
    self.assertEqual(mesh.rings(), 7)
    self.assertFalse(mesh.setProperty('mine', 3))
    self.assertEqual(mesh.property('mine'), 3)
    cube = _shape('QCuboidMesh')
    self.assertTrue(cube.setProperty('yzMeshResolution', QSize(3, 4)))
    self.assertEqual(cube.yzMeshResolution(), QSize(3, 4))
    with self.assertRaises(ValueError):
      cube.setProperty('yzMeshResolution', QSize(0, 0))

  def test_the_loop_raises_it(self) -> None:
    """An animation raises it out of 'exec', as a slot does."""
    mesh = _shape('QSphereMesh')
    moving = QPropertyAnimation(mesh, b'rings')
    moving.setDuration(30)
    moving.setStartValue(6)
    moving.setEndValue(0)
    moving.start()
    ending = QTimer.singleShot(3000, self.app.quit)
    with self.assertRaises(ValueError):
      self.app.exec()
    moving.stop()
    self.assertIsNone(ending)

  def test_a_program_of_its_own(self) -> None:
    """What a class of a program writes anew is not asked, as Qt does not
    ask it, and its own property by the name of one of Qt is its own."""
    base = _part('Qt3DExtras').QSphereMesh
    asked = []  # type: List[int]

    class Ball(base):
      """Has 'setRings' written anew."""

      def setRings(self, rings: int) -> None:
        """Notes the number."""
        asked.append(rings)

    class Mine(base):
      """Has a property 'rings' of its own."""

      __number__ = 5

      @Property(int)
      def rings(self) -> int:
        """Any number."""
        return self.__number__

      @rings.setter
      def rings(self, number: int) -> None:
        self.__number__ = number

    ball = Ball()
    ball.setProperty('rings', 8)
    self.assertEqual((asked, base.rings(ball)), ([], 8))
    with self.assertRaises(ValueError):
      ball.setProperty('rings', 0)
    mine = Mine()
    self.assertTrue(mine.setProperty('rings', 0))
    self.assertEqual(mine.rings, 0)
    self.assertGreater(base.rings(mine), 0)

  def test_one_qt_made(self) -> None:
    """The geometry inside of a mesh is Qt's own object, and is looked at
    here."""
    geometry = _shape('QConeMesh').view().geometry()
    with self.assertRaises(ValueError):
      geometry.setProperty('rings', 0)
    with self.assertRaises(ValueError):
      _property(geometry, 'rings').write(geometry, 0)
    self.assertTrue(geometry.setProperty('rings', 4))
    self.assertEqual(geometry.rings(), 4)

  def test_no_parts(self) -> None:
    """Nothing is read from a mesh that has lost its view."""
    mesh = _shape('QSphereMesh')
    mesh.setView(None)
    for work in (lambda: mesh.property('rings'),
                 lambda: mesh.setProperty('rings', 8),
                 lambda: _property(mesh, 'radius').read(mesh)):
      with self.assertRaises(RuntimeError):
        work()

  def test_in_qml(self) -> None:
    """QML that writes into an object of the program meets it too."""
    qml = _part('QtQml')
    if qml is None:
      self.skipTest('QtQml is not here')
    engine, mesh = qml.QQmlEngine(), _shape('QSphereMesh')
    engine.rootContext().setContextProperty('mesh', mesh)
    good = qml.QQmlExpression(engine.rootContext(), None, 'mesh.rings = 8')
    good.evaluate()
    self.assertEqual(mesh.rings(), 8)
    bad = qml.QQmlExpression(engine.rootContext(), None, 'mesh.rings = 0')
    with self.assertRaises(ValueError):
      bad.evaluate()
    self.assertEqual(mesh.rings(), 8)


class TestOthers(_Named):
  """What else ended the program by its name."""

  def test_graph_without_a_widget(self) -> None:
    """There is no graph before 'setWidget'."""
    widgets = _part('QtGraphsWidgets')
    if widgets is None:
      self.skipTest('QtGraphsWidgets is not here')
    for name in ('Q3DBarsWidgetItem', 'Q3DScatterWidgetItem',
                 'Q3DSurfaceWidgetItem'):
      item = getattr(widgets, name)()
      with self.subTest(name):
        with self.assertRaises(RuntimeError):
          item.property('margin')
        with self.assertRaises(RuntimeError):
          item.setProperty('margin', 0.5)
        with self.assertRaises(RuntimeError):
          _property(item, 'selectedElement').read(item)
        self.assertTrue(item.setProperty('objectName', 'mine'))

  def test_svg_and_camera(self) -> None:
    """A list of what an object has, as an inspector makes one."""
    for part, name in (('QtSvg', 'QSvgRenderer'), ('QtMultimedia', 'QCamera')):
      module = _part(part)
      if module is None:
        continue
      held = getattr(module, name)()
      meta = held.metaObject()
      found = {}
      for index in range(meta.propertyCount()):
        prop = meta.property(index)
        found[prop.name()] = prop.read(held)
      self.assertGreater(len(found), 3)
      if name == 'QSvgRenderer':
        self.assertEqual(held.property('currentFrame'), 0)
        held.setProperty('currentFrame', 5)
      else:
        held.setProperty('focusDistance', 0.5)
        self.assertEqual(held.property('exposureTime'), -1.0)

  def test_none_and_numbers(self) -> None:
    """None where Qt needs an object, and a number no member has."""
    for part in ('QtGraphs', 'QtDataVisualization'):
      module = _part(part)
      if module is None:
        continue
      for name, word in (('QBar3DSeries', 'dataProxy'),
                         ('QScatter3DSeries', 'dataProxy'),
                         ('QSurface3DSeries', 'dataProxy'),
                         ('QValue3DAxis', 'formatter')):
        held = getattr(module, name)()
        with self.subTest('%s.%s' % (part, name)):
          with self.assertRaises(TypeError):
            held.setProperty(word, None)
          self.assertIsNotNone(held.property(word).value())
    for kind, word in ((QFontComboBox, 'writingSystem'),
                       (QCalendarWidget, 'firstDayOfWeek')):
      held = kind()
      with self.assertRaises(ValueError):
        held.setProperty(word, 300)
      self.assertTrue(held.setProperty(word, 1))
    self.assertTrue(QFontComboBox().setProperty(
        'writingSystem', QFontDatabase.WritingSystem.Greek))

  def test_widgets(self) -> None:
    """A scene of a tree too deep, a table too large, a dock widget in no
    window, and a QColumnView with no model."""
    scene = QGraphicsScene()
    with self.assertRaises(OverflowError):
      scene.setProperty('bspTreeDepth', 30)
    table = QTableWidget()
    self.assertTrue(table.setProperty('rowCount', 3))
    self.assertEqual(table.rowCount(), 3)
    with self.assertRaises(RuntimeError):
      QDockWidget().setProperty('dockLocation', 1)
    self.assertEqual(QDockWidget().property('dockLocation').value().value, 0)
    view = QColumnView()
    self.assertTrue(view.setProperty('previewColumnVisible', False))
    self.assertFalse(view.property('previewColumnVisible').value())

  def test_document(self) -> None:
    """A document set by its name goes, and the editor gets another, as
    with 'setDocument'."""
    edit, page = QTextEdit(), QTextDocument('words')
    self.assertTrue(edit.setProperty('document', page))
    self.assertIs(edit.document(), page)
    self._remove(page)
    self.assertIsNot(edit.document(), page)
    edit.setPlainText('more')
    self.assertEqual(edit.toPlainText(), 'more')

  def test_output_of_a_compositor(self) -> None:
    """An output is given its compositor first, and goes from its list as it
    is removed."""
    if _part('QtWaylandCompositor') is None:
      self.skipTest('QtWaylandCompositor is not here')
    program = """if True:
      from cutienator.QtCore import QCoreApplication, QEvent
      from cutienator.QtGui import QGuiApplication
      from cutienator import QtWaylandCompositor as W
      app = QGuiApplication([])
      for name in ('setDefaultOutput', None):
        one, output = W.QWaylandCompositor(), W.QWaylandOutput()
        if name:
          one.setDefaultOutput(output)
        else:
          one.setProperty('defaultOutput', output)
        print(output.compositor() is one, len(one.outputs()))
        output.deleteLater()
        QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
        print(len(one.outputs()), one.defaultOutput())
        one.deleteLater()
        QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
    """
    ran = subprocess.run([sys.executable, '-c', program],
                         capture_output=True, text=True)
    self.assertEqual(ran.returncode, 0, ran.stderr[-600:])
    self.assertEqual(ran.stdout.split('\n')[:4],
                     ['True 1', '0 None'] * 2)


class TestTheTable(_Named):
  """The classes that name such properties."""

  def test_each_asks_by_itself(self) -> None:
    """The Cute++ class of each takes the list, and Qt knows each name."""
    count = 0
    for part, names in (
        ('Qt3DAnimation', 'QKeyframeAnimation QMorphingAnimation '
                          'QVertexBlendAnimation QAnimationController'),
        ('QtGraphs', 'QValueAxis QLogValueAxis QDateTimeAxis '
                     'QBarCategoryAxis QLineSeries QScatterSeries '
                     'QSplineSeries QBarSeries QPieSeries QAreaSeries '
                     'QCustomSeries QBarModelMapper QPieModelMapper '
                     'QXYModelMapper QValue3DAxis QBar3DSeries'),
        ('QtPdf', 'QPdfLinkModel QPdfBookmarkModel QPdfSearchModel '
                  'QPdfPageRenderer'),
        ('QtStateMachine', 'QState QStateMachine QSignalTransition '
                           'QKeyEventTransition QMouseEventTransition'),
        ('QtWidgets', 'QTextEdit QTextBrowser QTableWidget QTreeWidget '
                      'QDockWidget QColumnView QCalendarWidget '
                      'QFontComboBox QGraphicsScene'),
        ('QtScxml', 'QScxmlStateMachine'), ('QtSvg', 'QSvgRenderer'),
        ('QtPdfWidgets', 'QPdfView'),
        ('QtMultimedia', 'QCamera QMediaPlayer QScreenCapture '
                         'QWindowCapture')):
      module = _part(part)
      if module is None:
        continue
      for name in names.split():
        try:
          held = getattr(module, name)()
        except TypeError:
          continue
        with self.subTest(name):
          held.uglySide.getAddress()
          self.assertTrue(held.__asks_itself__)
          self.assertIn(held._mainClass(), CheckedProperties.__checked_lists__)
          count += 1
    self.assertGreater(count, 20)

  def test_a_node_is_no_circle(self) -> None:
    """The nodes of Qt3D have the parent of QNode looked at in Python."""
    core = _part('Qt3DCore')
    if core is None:
      self.skipTest('Qt3DCore is not here')
    outer, inner = core.QEntity(), core.QEntity()
    self.assertTrue(inner.setProperty('parent', outer))
    self.assertIs(inner.parentNode(), outer)
    with self.assertRaises(ValueError):
      outer.setProperty('parent', inner)
