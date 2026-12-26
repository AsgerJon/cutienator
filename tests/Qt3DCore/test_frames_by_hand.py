"""
TestFramesByHand has an engine of Qt3D go on one frame at a time, with no
picture: which aspects it has, which nodes, what a job of Qt does, and what
the mouse says to a handler. By hand: Charon starts no engine, as one has
threads.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import struct
import sys
from typing import Any, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QByteArray, QCoreApplication, QEvent, QList
from cutienator.QtCore import QMetaObject, QPoint, QPointF, Qt
from cutienator.QtGui import QGuiApplication, QMouseEvent, QWheelEvent
from cutienator.QtGui import QWindow

from tests.cute.own_program import runProgram
from tests.handed_on import HandedOn
from tests.heard_test import HeardTest

BUTTON, KIND = Qt.MouseButton, QEvent.Type

#  A program that names aspects and uses no class of their packages.
NOT_USED = """
from cutienator.QtGui import QGuiApplication
from cutienator.Qt3DCore import QAspectEngine
app, one = QGuiApplication([]), QAspectEngine()
one.setRunMode(QAspectEngine.RunMode.Manual)
for name in ('input', 'logic', 'no such aspect'):
  one.registerAspect(name)
print([type(each).__name__ for each in one.aspects()])
"""


class TestFramesByHand(HeardTest):
  """QAspectEngine, its aspects and jobs, and Qt3DInput."""

  @classmethod
  def setUpClass(cls) -> None:
    """Windows and signals need an application."""
    super().setUpClass()
    here = Rituals.getInstalledParts()
    for part in ('Qt3DCore', 'Qt3DInput', 'Qt3DLogic', 'Qt3DRender'):
      if part not in here:
        raise SkipTest('%s is not installed here' % part)
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])

  @staticmethod
  def engine() -> Any:
    """Gives an engine that goes on when it is told to."""
    from cutienator.Qt3DCore import QAspectEngine
    one = QAspectEngine()
    one.setRunMode(QAspectEngine.RunMode.Manual)
    return one

  def test_aspects_by_name(self) -> None:
    """Qt's aspects are made by their names, found, and taken away."""
    from cutienator.Qt3DCore import QCoreAspect
    from cutienator.Qt3DInput import QInputAspect
    from cutienator.Qt3DLogic import QLogicAspect
    one = self.engine()
    self.assertEqual(
        one.executeCommand('list aspects').toString(), 'No loaded aspect')
    self.assertIsNone(one.aspect('input'))
    for name in ('core', 'input', 'logic'):
      one.registerAspect(name)
    one.registerAspect('no such aspect')
    self.assertEqual(len(one.aspects()), 3)
    self.assertIsInstance(one.aspect('core'), QCoreAspect)
    self.assertIsInstance(one.aspect('input'), QInputAspect)
    self.assertIsInstance(one.aspect('logic'), QLogicAspect)
    self.assertIsNone(one.aspect('render'))
    self.assertEqual([*one.aspect('logic').dependencies()], [])
    self.assertEqual(
        sorted(one.executeCommand('list aspects').toString().split('\n')),
        ['core', 'input', 'logic'])
    self.assertFalse(one.executeCommand('nobody hears').isValid())
    one.unregisterAspect('logic')
    self.assertIsNone(one.aspect('logic'))
    self.assertEqual(len(one.aspects()), 2)

  def test_aspect_of_a_package_not_used_yet(self) -> None:
    """An aspect is found by its name as soon as its package is there, in a
    program that has used no class of it."""
    #  Until 2026-12-26 Qt knew the name only after one was used (P358).
    self.assertEqual(runProgram(NOT_USED).split('\n')[0],
                     "['QInputAspect', 'QLogicAspect']")

  def test_nodes_by_number(self) -> None:
    """The nodes of a scene by their numbers."""
    from cutienator.Qt3DCore import QEntity, QNodeId, QTransform
    one, root = self.engine(), QEntity()
    child, place, stranger = QEntity(root), QTransform(), QEntity()
    child.addComponent(place)
    self.assertIsNone(one.lookupNode(child.id()))
    one.registerAspect('core')
    one.setRootEntity(root)
    self.assertIs(one.lookupNode(child.id()), child)
    self.assertIs(one.lookupNode(root.id()), root)
    self.assertIsNone(one.lookupNode(stranger.id()))
    found = one.lookupNodes(QList[QNodeId]([child.id(), place.id()]))
    self.assertEqual([*found], [child, place])
    self.assertEqual(len(one.lookupNodes(QList[QNodeId]())), 0)

  def test_aspect_of_a_program(self) -> None:
    """An aspect of a program says which others it needs, and knows the
    number of the scene."""
    from cutienator.Qt3DCore import QAbstractAspect, QEntity
    from cutienator.Qt3DRender import QRenderAspect
    own = HandedOn.handingOn(QAbstractAspect, 'dependencies')
    engine, one, root = self.engine(), own(), QEntity()
    self.assertEqual([*one.dependencies()], [])
    engine.registerAspect(one)
    self.assertTrue(one.rootEntityId().isNull())
    engine.setRootEntity(root)
    self.assertEqual(one.rootEntityId(), root.id())
    #  Qt itself asks as well, to put the aspects into their order.
    self.assertIn('dependencies', own.taken)
    self.assertEqual([*QRenderAspect().dependencies()], ['core'])

  def test_job_of_qt(self) -> None:
    """Qt's job that measures how large things are is needed only while
    somebody wants it, and does so when it is run: it measures, and at the
    end of the frame says what it found."""
    from cutienator.Qt3DCore import QAttribute, QBoundingVolume, QBuffer
    from cutienator.Qt3DCore import QCoreAspect, QCoreSettings, QEntity
    from cutienator.Qt3DCore import QGeometry, QGeometryView
    from cutienator.QtGui import QVector3D
    engine, root, one = self.engine(), QEntity(), QCoreAspect()
    settings, volume = QCoreSettings(), QBoundingVolume()
    view, form = QGeometryView(), QGeometry()
    points, place = QBuffer(), QAttribute()
    points.setData(QByteArray(struct.pack(
        '<9f', -1., -2., -3., 4., 5., 6., 0., 7., 1.)))
    place.setName(QAttribute.defaultPositionAttributeName())
    place.setBuffer(points)
    place.setVertexBaseType(QAttribute.VertexBaseType.Float)
    place.setVertexSize(3)
    place.setCount(3)
    form.addAttribute(place)
    view.setGeometry(form)
    volume.setView(view)
    settings.setBoundingVolumesEnabled(False)
    root.addComponent(settings)
    root.addComponent(volume)
    engine.registerAspect(one)
    engine.setRootEntity(root)
    job = one.calculateBoundingVolumeJob()
    self.assertIsNotNone(job)
    engine.processFrame()
    self.assertFalse(job.isRequired())
    #  Nobody wants it, so whatever is measured the program has measured.
    self.assertFalse(volume.areImplicitPointsValid())
    job.postFrame(engine)
    self.assertFalse(volume.areImplicitPointsValid())
    job.run()
    self.assertFalse(volume.areImplicitPointsValid())
    job.postFrame(engine)
    self.assertTrue(volume.areImplicitPointsValid())
    self.assertEqual(
        (volume.implicitMinPoint(), volume.implicitMaxPoint()),
        (QVector3D(-1., -2., -3.), QVector3D(4., 7., 6.)))
    settings.setBoundingVolumesEnabled(True)
    engine.processFrame()
    self.assertTrue(job.isRequired())

  def test_job_of_a_program(self) -> None:
    """A job of a program is run, and hears of the end of the frame."""
    from cutienator.Qt3DCore import QAbstractAspect, QAspectJob, QEntity

    class Job(QAspectJob):
      """Is needed as Qt's own class says, and never on a Sunday."""

      notes, sunday = (), False  # type: Any

      def run(self) -> None:
        """Runs."""
        self.notes += ('run',)

      def isRequired(self) -> bool:
        """Asks Qt's own class, which says yes."""
        self.notes += ('asked',)
        return super().isRequired() and not self.sunday

      def postFrame(self, engine: Any) -> None:
        """The frame is done."""
        super().postFrame(engine)
        self.notes += (engine,)

    class Aspect(QAbstractAspect):
      """Has nothing of its own."""

    engine, aspect, job = self.engine(), Aspect(), Job()
    self.assertTrue(job.isRequired())
    job.sunday = True
    self.assertFalse(job.isRequired())
    self.assertEqual(job.notes, ('asked', 'asked'))
    engine.registerAspect(aspect)
    engine.setRootEntity(QEntity())
    aspect.scheduleSingleShotJob(job)
    engine.processFrame()
    #  Qt runs it all the same: it asks a part of its own that no program
    #  sees, not this function.
    self.assertEqual(job.notes, ('asked', 'asked', 'run', engine))

  def test_mouse(self) -> None:
    """The mouse of a window comes to the handler of a thing: where it is,
    which buttons, and how long it was held."""
    from cutienator.Qt3DCore import QCoreAspect, QEntity
    from cutienator.Qt3DInput import QInputAspect, QInputSettings
    from cutienator.Qt3DInput import QMouseDevice, QMouseHandler
    engine, window, root = self.engine(), QWindow(), QEntity()
    aspects = QCoreAspect(), QInputAspect()
    settings, device = QInputSettings(), QMouseDevice(root)
    settings.setEventSource(window)
    root.addComponent(settings)
    thing, one = QEntity(root), QMouseHandler()
    one.setSourceDevice(device)
    thing.addComponent(one)
    for each in aspects:
      engine.registerAspect(each)
    engine.setRootEntity(root)
    for _ in range(3):
      engine.processFrame()
      self.app.processEvents()
    told = []  # type: List[Any]

    def note(name: str) -> Any:
      """Gives what notes an event of the mouse."""
      return lambda event: told.append((
          name, event.x(), event.y(), event.buttons(), event.wasHeld(),
          event.type()))

    for name in ('pressed', 'released', 'clicked', 'doubleClicked',
                 'positionChanged', 'pressAndHold'):
      getattr(one, name).connect(note(name))
    turned = []  # type: List[Any]
    one.wheel.connect(lambda event: turned.append((
        event.x(), event.angleDelta(), event.buttons(),
        event.modifiers())))
    left, right = BUTTON.LeftButton, BUTTON.RightButton
    both, free = left | right, Qt.KeyboardModifier.NoModifier
    at = QPointF(30., 40.)

    def send(kind: QEvent.Type, button: Any, held: Any) -> List[str]:
      """Sends an event, goes on, and gives which signals came."""
      del told[:]
      QCoreApplication.sendEvent(
          window, QMouseEvent(kind, at, at, button, held, free))
      for _ in range(2):
        self.app.processEvents()
        engine.processFrame()
      return [each[0] for each in told]

    self.assertEqual(
        send(KIND.MouseButtonPress, left, both)[:1], ['pressed'])
    self.assertEqual(
        told[0][1:], (30, 40, both.value, True, KIND.MouseButtonPress))
    self.until(lambda: len(told) > 1)
    self.assertEqual(told[1][0], 'pressAndHold')
    self.assertEqual(send(KIND.MouseMove, BUTTON.NoButton, left),
                     ['positionChanged'])
    self.assertEqual(told[0][3], left.value)
    self.assertEqual(send(KIND.MouseButtonRelease, left, BUTTON.NoButton),
                     ['released', 'clicked'])
    self.assertEqual(told[0][3], 0)
    self.assertEqual(send(KIND.MouseButtonDblClick, left, left),
                     ['doubleClicked'])
    QCoreApplication.sendEvent(window, QWheelEvent(
        at, at, QPoint(), QPoint(0, 120), right,
        Qt.KeyboardModifier.ShiftModifier, Qt.ScrollPhase.NoScrollPhase,
        False))
    self.app.processEvents()
    engine.processFrame()
    self.assertEqual(turned[0][:3], (30, QPoint(0, 120), right.value))

  def test_events(self) -> None:
    """The events of a handler, made by a program: taken or not, and what
    each says."""
    from cutienator.Qt3DInput import QMouseEvent as Mouse
    from cutienator.Qt3DInput import QMouseHandler
    from cutienator.Qt3DInput import QWheelEvent as Wheel
    left, right = BUTTON.LeftButton, BUTTON.RightButton
    both, at = left | right, QPointF(3., 4.)
    shift = Qt.KeyboardModifier.ShiftModifier
    mouse = Mouse(QMouseEvent(
        KIND.MouseButtonPress, at, at, left, both, shift))
    wheel = Wheel(QWheelEvent(
        at, at, QPoint(), QPoint(0, 120), both, shift,
        Qt.ScrollPhase.NoScrollPhase, False))
    #  Qt compares the type of the event with the number of a gesture that
    #  is held, and a button that is pressed has the same number, 2.
    self.assertTrue(mouse.wasHeld())
    self.assertFalse(Mouse(QMouseEvent(
        KIND.MouseMove, at, at, left, both, shift)).wasHeld())
    for one in (mouse, wheel):
      with self.subTest(one=type(one).__name__):
        self.assertEqual(one.buttons(), both.value)
        self.assertEqual(one.modifiers(), one.Modifiers.ShiftModifier)
        for value in (False, True):
          one.setAccepted(value)
          self.assertIs(one.isAccepted(), value)
    handler, heard = QMouseHandler(), []  # type: Any, List[Any]
    for name, event in (
        ('clicked', mouse), ('doubleClicked', mouse), ('pressed', mouse),
        ('released', mouse), ('pressAndHold', mouse),
        ('positionChanged', mouse), ('wheel', wheel)):
      with self.subTest(name=name):
        del heard[:]
        signal = getattr(handler, name)
        signal.connect(lambda given: heard.append(
            (type(given), given.x(), given.y(), given.buttons())))
        signal.emit(event)
        self.assertEqual(heard, [(type(event), 3, 4, both.value)])

  def test_devices(self) -> None:
    """The names of the keys, actions of a device, and devices there are
    none of."""
    from cutienator.Qt3DInput import QAction, QAxisAccumulator
    from cutienator.Qt3DInput import QInputAspect, QKeyboardDevice
    from cutienator.Qt3DInput import QLogicalDevice
    keys = QKeyboardDevice()
    names = [*keys.buttonNames()]
    self.assertEqual(len({*names}), len(names))
    for name, key in (('escape', Qt.Key.Key_Escape), ('a', Qt.Key.Key_A),
                      ('up', Qt.Key.Key_Up)):
      self.assertIn(name, names)
      self.assertEqual(keys.buttonIdentifier(name), key.value)
    one, actions = QLogicalDevice(), [QAction(), QAction()]
    for each in actions:
      one.addAction(each)
    one.removeAction(actions[0])
    self.assertEqual([*one.actions()], actions[1:])
    one, kinds = QAxisAccumulator(), QAxisAccumulator.SourceAxisType
    self.assertEqual(one.sourceAxisType(), kinds.Velocity)
    self.assertKept(
        one, 'sourceAxisType', kinds.Acceleration, kinds.Velocity)
    self.assertHeard(one, 'sourceAxisTypeChanged', kinds.Acceleration)
    #  Qt itself names these two, and makes neither by its name.
    aspect = QInputAspect()
    self.assertLessEqual(
        {'Keyboard', 'Mouse'}, {*aspect.availablePhysicalDevices()})
    for name in ('Keyboard', 'Mouse', 'no such device'):
      self.assertIsNone(aspect.createPhysicalDevice(name))

  def test_numbers_of_nodes(self) -> None:
    """A number of a node with its class, and a functor with its own."""
    from cutienator.Qt3DCore import QAbstractFunctor, QEntity
    from cutienator.Qt3DCore import QNodeId, QNodeIdTypePair

    class Functor(QAbstractFunctor):
      """One of a program."""

      def id(self) -> int:
        """Its number."""
        return 77

    self.assertEqual(Functor().id(), 77)
    thing = QEntity()
    pair = QNodeIdTypePair(
        thing.id(), QMetaObject.staticMetaObject(QEntity))
    self.assertEqual(pair.id, thing.id())
    self.assertEqual(pair.type.className(), 'Qt3DCore::QEntity')
    self.assertEqual(QNodeIdTypePair().id, QNodeId())
