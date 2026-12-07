"""
TestStubsByHandG01Qt3dcoreMore tests the stubs of Qt3DCore, Qt3DInput and
Qt3DRender written by hand on 2026-12-06: the smart pointers of
QAbstractAspect, QAspectJob, QTextureData and QTextureDataUpdate, the
constructors of the events of Qt3DInput, and the std::vector of
AbstractCollisionGathererFunctor.computeHits. They run against the real
target files. Where a check stands on a ritual the target files here do
not have (one written by hand on 2026-12-06, or a part not installed
here), it is skipped, saying so: the four horsemen build them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import sys
import unittest
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest
from worktoy.waitaminute import TypeException
from worktoy.waitaminute.dispatch import DispatchException

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable


def _app() -> Any:
  """Gives the QGuiApplication of the tests, made once."""
  from cutienator.QtGui import QGuiApplication
  found = QGuiApplication.instance()
  if found is None:
    found = QGuiApplication(sys.argv[:1])
  return found


class TestStubsByHandG01Qt3dcoreMore(BaseTest):
  """The stubs of the group g01-qt3dcore-more, written by hand."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QObject wants."""
    cls.app = _app()
    from cutienator.QtGui import QGuiApplication
    if not isinstance(cls.app, QGuiApplication):
      raise unittest.SkipTest(
          'these tests need a QGuiApplication, and another '
          'application was made before them in this run')

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])

  def test_single_shot_job_runs(self) -> None:
    """A job Python made runs once with the next frame, and Python holds
    it exactly as long as Qt does."""
    from cutienator.Qt3DCore import Qt3DCore
    ran = []

    class Job(Qt3DCore.QAspectJob):
      """A job of the program."""

      def run(self) -> None:
        """Qt calls it on a thread of its own."""
        ran.append('run')

      def postFrame(self, aspectEngine: Any) -> None:
        """Qt calls it after the frame."""
        ran.append('post')

    class Aspect(Qt3DCore.QAbstractAspect):
      """An aspect of the program."""

    engine = self._orSkip(lambda: Qt3DCore.QAspectEngine())
    #  Kept as long as the program runs: removing, from Python, an aspect
    #  engine that has a root entity ends the program in a crash, job or
    #  no job (seen on gcheap 2026-12-06), which is not of this group.
    type(self).engineKept = engine
    engine.setRunMode(Qt3DCore.QAspectEngine.RunMode.Manual)
    aspect = Aspect()
    engine.registerAspect(aspect)
    engine.setRootEntity(Qt3DCore.QEntity())
    before = len(vars(Qt3DCore.QAspectJob).get(
        '__aspect_jobs_held__', ()))
    self._orSkip(lambda: aspect.scheduleSingleShotJob(Job()))
    gc.collect()
    held = vars(Qt3DCore.QAspectJob)['__aspect_jobs_held__']
    self.assertEqual(len(held), before + 1)
    engine.processFrame()
    self.assertEqual(ran, ['run', 'post'])
    self.assertEqual(len(held), before)
    engine.processFrame()
    self.assertEqual(ran, ['run', 'post'])

  def test_many_single_shot_jobs(self) -> None:
    """Many jobs over many frames, one of them scheduled twice: each
    runs as often as it was scheduled, and Python holds none after."""
    from cutienator.Qt3DCore import Qt3DCore
    ran = []

    class Job(Qt3DCore.QAspectJob):
      """A job of the program."""

      def run(self) -> None:
        """Qt calls it on a thread of its pool."""
        ran.append(1)

    class Aspect(Qt3DCore.QAbstractAspect):
      """An aspect of the program."""

    engine = self._orSkip(lambda: Qt3DCore.QAspectEngine())
    #  Kept as long as the program runs, as in 'test_single_shot_job_runs'.
    type(self).manyEngineKept = engine
    engine.setRunMode(Qt3DCore.QAspectEngine.RunMode.Manual)
    aspect = Aspect()
    engine.registerAspect(aspect)
    engine.setRootEntity(Qt3DCore.QEntity())
    twice = Job()
    self._orSkip(lambda: aspect.scheduleSingleShotJob(twice))
    aspect.scheduleSingleShotJob(twice)
    held = vars(Qt3DCore.QAspectJob)['__aspect_jobs_held__']
    address = twice.uglySide.getAddress()
    self.assertEqual(held[address][1], 2)
    del twice
    for _ in range(25):
      for _ in range(4):
        aspect.scheduleSingleShotJob(Job())
      engine.processFrame()
    engine.processFrame()
    gc.collect()
    self.assertEqual(len(ran), 102)
    self.assertNotIn(address, held)

  def test_jobs_to_execute(self) -> None:
    """Qt's own gives no jobs, a list; a time beyond a qint64 is refused
    before C++."""
    from cutienator.Qt3DCore import Qt3DCore
    aspect = self._orSkip(lambda: Qt3DCore.QAbstractAspect())
    self.assertEqual(self._orSkip(lambda: aspect.jobsToExecute(0)), [])
    self.assertEqual(aspect.jobsToExecute(-2 ** 63), [])
    self.assertEqual(aspect.jobsToExecute(2 ** 63 - 1), [])
    with self.assertRaises(OverflowError):
      aspect.jobsToExecute(2 ** 63)
    with self.assertRaises(OverflowError):
      aspect.jobsToExecute(-2 ** 63 - 1)
    with self.assertRaises(DispatchException):
      aspect.jobsToExecute('now')

  def test_jobs_of_qt(self) -> None:
    """A job Qt gave as a shared pointer: its dependencies, and handed to
    'scheduleSingleShotJob' by the pointer it holds."""
    from cutienator.Qt3DCore import Qt3DCore
    core = self._orSkip(lambda: Qt3DCore.QCoreAspect())
    core.onRegistered()
    job = core.calculateBoundingVolumeJob()
    self.assertIsInstance(job, Qt3DCore.QAspectJob)
    self.assertFalse(job.uglySide.isOurs())
    self.assertEqual(self._orSkip(lambda: job.dependencies()), [])
    other = Qt3DCore.QAbstractAspect()
    other.scheduleSingleShotJob(job)
    other.scheduleSingleShotJob(None)

  def test_dependencies_of_a_new_job(self) -> None:
    """A job Python made waits for nothing: an empty list."""
    from cutienator.Qt3DCore import Qt3DCore

    class Job(Qt3DCore.QAspectJob):
      """A job of the program."""

      def run(self) -> None:
        """Never called here."""

    job = self._orSkip(lambda: Job())
    self.assertEqual(self._orSkip(lambda: job.dependencies()), [])

  def test_events_of_qt3d_input(self) -> None:
    """The events of Qt3DInput made of the events of QtGui, which Qt
    copies."""
    from cutienator.QtCore import QEvent, QPoint, QPointF, Qt
    from cutienator.QtGui import QMouseEvent, QWheelEvent
    from cutienator.Qt3DInput import Qt3DInput
    press = QMouseEvent(
        QEvent.Type.MouseButtonPress, QPointF(3.5, 4.5),
        Qt.MouseButton.LeftButton, Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.ShiftModifier)
    wheel = QWheelEvent(
        QPointF(1, 2), QPointF(10, 20), QPoint(0, 0), QPoint(0, 120),
        Qt.MouseButton.NoButton, Qt.KeyboardModifier.NoModifier,
        Qt.ScrollPhase.NoScrollPhase, False)
    with self.assertRaises(TypeException):
      Qt3DInput.QMouseEvent(wheel)
    with self.assertRaises(TypeException):
      Qt3DInput.QWheelEvent(press)
    mouse = self._orSkip(lambda: Qt3DInput.QMouseEvent(press))
    self.assertEqual((mouse.x(), mouse.y()), (3, 4))
    self.assertIs(mouse.button(), Qt3DInput.QMouseEvent.Buttons.LeftButton)
    self.assertIs(
        mouse.modifiers(), Qt3DInput.QMouseEvent.Modifiers.ShiftModifier)
    self.assertIs(mouse.type(), QEvent.Type.MouseButtonPress)
    turned = self._orSkip(lambda: Qt3DInput.QWheelEvent(wheel))
    self.assertEqual((turned.x(), turned.y()), (1, 2))
    self.assertEqual(turned.angleDelta().y(), 120)
    self.assertIs(turned.type(), QEvent.Type.Wheel)

  def test_texture_data_images(self) -> None:
    """Image data added is shared with Qt: 'imageData' gives the very
    cute objects, None for a pointer to none."""
    from cutienator.Qt3DRender import Qt3DRender
    data = self._orSkip(lambda: Qt3DRender.QTextureData())
    self.assertEqual(self._orSkip(lambda: data.imageData()), [])
    image = Qt3DRender.QTextureImageData()
    image.setWidth(7)
    self._orSkip(lambda: data.addImageData(image))
    data.addImageData(None)
    found = data.imageData()
    self.assertEqual(len(found), 2)
    self.assertIs(found[0], image)
    self.assertIsNone(found[1])
    image.setHeight(9)
    self.assertEqual(data.imageData()[0].height(), 9)
    with self.assertRaises(DispatchException):
      data.addImageData(data)

  def test_texture_data_update_data(self) -> None:
    """'setData' shares the image data with Qt, as 'data' gives it."""
    from cutienator.Qt3DRender import Qt3DRender
    update = Qt3DRender.QTextureDataUpdate()
    self.assertIsNone(self._orSkip(lambda: update.data()))
    image = Qt3DRender.QTextureImageData()
    self._orSkip(lambda: update.setData(image))
    self.assertIs(update.data(), image)
    update.setData(None)
    self.assertIsNone(update.data())
    update.setData(Qt3DRender.QTextureImageData())
    gc.collect()
    self.assertEqual(update.data().width(), -1)

  def test_compute_hits(self) -> None:
    """Any iterable of entities; the hits are a list. What Qt refuses is
    refused before C++."""
    from cutienator.Qt3DRender import Qt3DRender
    utils = Qt3DRender.Render.PickingUtils
    mode = Qt3DRender.QPickingSettings.PickResultMode
    gatherer = self._orSkip(lambda: utils.EntityCollisionGathererFunctor())
    hits = self._orSkip(lambda: gatherer.computeHits([], mode.AllPicks))
    self.assertEqual(hits, [])
    self.assertEqual(gatherer.computeHits(iter(()), mode.NearestPick), [])
    triangles = utils.TriangleCollisionGathererFunctor()
    self.assertEqual(
        triangles.computeHits((), mode.NearestPriorityPick), [])
    with self.assertRaises(TypeException):
      gatherer.computeHits(5, mode.AllPicks)
    with self.assertRaises(TypeException):
      gatherer.computeHits([1], mode.AllPicks)
    with self.assertRaises(TypeException):
      gatherer.computeHits([], 1)
