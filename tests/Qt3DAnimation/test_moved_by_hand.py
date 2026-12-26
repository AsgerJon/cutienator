"""
TestMovedByHand moves things of Qt3D from one place to the next, one step at
a time, and has a function of a program called with the values of a channel.
By hand: Charon had no list of nodes and no class of a program to hand over.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QList, QMetaType, QVariant
from cutienator.QtGui import QGuiApplication, QVector2D, QVector3D

from tests.heard_test import HeardTest


class TestMovedByHand(HeardTest):
  """Key frames, channels, callbacks, and pictures of many pictures."""

  @classmethod
  def setUpClass(cls) -> None:
    """Signals need an application."""
    super().setUpClass()
    here = Rituals.getInstalledParts()
    for part in ('Qt3DCore', 'Qt3DAnimation', 'Qt3DExtras'):
      if part not in here:
        raise SkipTest('%s is not installed here' % part)
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])

  def test_key_frames(self) -> None:
    """A thing goes from place to place, and what it does before the first
    and after the last."""
    from cutienator.Qt3DAnimation import QKeyframeAnimation
    from cutienator.Qt3DCore import QTransform
    one, target, modes = QKeyframeAnimation(), QTransform(), (
        QKeyframeAnimation.RepeatMode)
    frames = [QTransform() for _ in range(3)]
    for at, frame in enumerate(frames):
      frame.setTranslation(QVector3D(10. * at, 0., 0.))
    told = self.listen(one.targetChanged)
    one.setTarget(target)
    self.assertIs(one.target(), target)
    self.assertEqual(told, [(target,)])
    self.assertHeard(one, 'targetChanged', frames[0])
    one.setKeyframes(QList[QTransform](frames))
    self.assertEqual([*one.keyframeList()], frames)
    one.setFramePositions(QList['float']([1., 2., 3.]))
    one.setPosition(1.5)
    self.assertEqual(target.translation(), QVector3D(5., 0., 0.))
    one.setPosition(2.25)
    self.assertEqual(target.translation(), QVector3D(12.5, 0., 0.))
    for name in ('startMode', 'endMode'):
      self.assertKept(one, name, getattr(one, name)(), modes.NULL,
                      modes.Repeat, modes.Constant)
      self.assertHeard(one, name + 'Changed', modes.Repeat, modes.Constant)
    one.setPosition(9.)
    self.assertEqual(target.translation(), QVector3D(20., 0., 0.))
    one.setPosition(.5)
    self.assertEqual(target.translation(), QVector3D())
    one.removeKeyframe(frames[1])
    self.assertEqual([*one.keyframeList()], [frames[0], frames[2]])
    one.setFramePositions(QList['float']([1., 2.]))
    one.setPosition(1.5)
    self.assertEqual(target.translation(), QVector3D(10., 0., 0.))

  @staticmethod
  def clip() -> Any:
    """Gives what a channel does in half a second: it goes from 0 to 8."""
    from cutienator.Qt3DAnimation import QAnimationClipData, QChannel
    from cutienator.Qt3DAnimation import QChannelComponent, QKeyFrame
    out, channel, part = (
        QAnimationClipData(), QChannel('height'), QChannelComponent('y'))
    for at, value in ((0., 0.), (.5, 8.)):
      frame = QKeyFrame(QVector2D(at, value))
      frame.setInterpolationType(
          QKeyFrame.InterpolationType.LinearInterpolation)
      part.appendKeyFrame(frame)
    channel.appendChannelComponent(part)
    out.appendChannel(channel)
    out.setName('up')
    return out

  def test_clip(self) -> None:
    """A clip tells of new data, and hands it over."""
    from cutienator.Qt3DAnimation import QAnimationClip
    one, told = QAnimationClip(), []  # type: Any, List[Any]
    one.clipDataChanged.connect(
        lambda given: told.append((given.name(), given.channelCount())))
    one.setClipData(self.clip())
    self.assertEqual(told, [('up', 1)])
    self.assertEqual(one.clipData().name(), 'up')
    other = self.clip()
    other.setName('down')
    one.clipDataChanged.emit(other)
    self.assertEqual(told[1:], [('down', 1)])

  def test_callback(self) -> None:
    """The function of a program that is to have the values of a channel.
    Qt 6.12 itself never calls it, in C++ either: it takes a value for a
    callback to have no parts ('Data type expects 0 but found 1')."""
    from cutienator.Qt3DAnimation import QAnimationCallback
    from cutienator.Qt3DAnimation import QCallbackMapping, QChannelMapper

    class Callback(QAnimationCallback):
      """Notes the values."""

      values = ()  # type: Any

      def valueChanged(self, value: QVariant) -> None:
        """Takes one."""
        self.values += (value.toDouble()[0],)

    one, other, mapping = Callback(), Callback(), QCallbackMapping()
    kind, flags = QMetaType.Type.Float.value, QAnimationCallback.Flag
    self.assertIsNone(mapping.callback())
    mapping.setCallback(kind, one)
    self.assertIs(mapping.callback(), one)
    mapping.setCallback(kind, other, flags.OnThreadPool)
    self.assertIs(mapping.callback(), other)
    mapping.setCallback(kind, one, flags.OnOwningThread)
    self.assertIs(mapping.callback(), one)
    mapping.setChannelName('height')
    mapper = QChannelMapper()
    mapper.addMapping(mapping)
    self.assertEqual([*mapper.mappings()], [mapping])
    one.valueChanged(QVariant(2.5))
    self.assertEqual((one.values, other.values), ((2.5,), ()))

  def test_morphing(self) -> None:
    """How one shape becomes another."""
    from cutienator.Qt3DAnimation import QMorphingAnimation
    one, ways = QMorphingAnimation(), QMorphingAnimation.Method
    self.assertEqual(one.method(), ways.Relative)
    self.assertKept(one, 'method', ways.Normalized, ways.Relative)
    self.assertHeard(one, 'methodChanged', ways.Normalized, ways.Relative)

  def test_sprites(self) -> None:
    """The parts of a picture that has many pictures in it."""
    from cutienator.Qt3DExtras import QSpriteSheet, QSpriteSheetItem
    one, parts = QSpriteSheet(), [QSpriteSheetItem() for _ in range(3)]
    told = self.listen(one.spritesChanged)
    one.setSprites(QList[QSpriteSheetItem](parts[:2]))
    self.assertEqual([*one.sprites()], parts[:2])
    self.assertEqual([*told[0][0]], parts[:2])
    one.spritesChanged.emit(QList[QSpriteSheetItem](parts[1:]))
    self.assertEqual([*told[1][0]], parts[1:])

  def test_state_of_a_camera(self) -> None:
    """What the keys and the mouse say to a camera is copied."""
    from cutienator.Qt3DExtras import QAbstractCameraController
    one = QAbstractCameraController.InputState()
    names = ('rxAxisValue', 'ryAxisValue', 'txAxisValue', 'tyAxisValue',
             'tzAxisValue')
    for at, name in enumerate(names):
      setattr(one, name, 1.5 + at)
    one.leftMouseButtonActive = True
    one.shiftKeyActive = False
    other = QAbstractCameraController.InputState(one)
    one.rxAxisValue = 9.
    self.assertEqual([getattr(other, name) for name in names],
                     [1.5, 2.5, 3.5, 4.5, 5.5])
    self.assertIs(other.leftMouseButtonActive, True)
    self.assertIs(other.shiftKeyActive, False)

  def test_scene_in_a_scene(self) -> None:
    """How often a flat scene in space is drawn, and the aspects of a window
    that reads QML."""
    if 'Qt3DQuickScene2D' not in Rituals.getInstalledParts():
      self.skipTest('Qt3DQuickScene2D is not installed here')
    from cutienator.Qt3DQuickScene2D.Qt3DRender.Quick import QScene2D
    one, ways = QScene2D(), QScene2D.RenderPolicy
    self.assertKept(one, 'renderPolicy', ways.SingleShot, ways.Continuous)
    self.assertHeard(one, 'renderPolicyChanged', ways.SingleShot)

  def test_window_of_qml(self) -> None:
    """A window that reads QML takes one more aspect."""
    if 'Qt3DQuickExtras' not in Rituals.getInstalledParts():
      self.skipTest('Qt3DQuickExtras is not installed here')
    from cutienator.Qt3DAnimation import QAnimationAspect
    from cutienator.Qt3DQuickExtras.Qt3DExtras.Quick import Qt3DQuickWindow
    self.putBackLater('QSG_RHI_BACKEND', 'QT3D_RENDERER')
    one, aspect = Qt3DQuickWindow(), QAnimationAspect()
    engine = one.engine().aspectEngine()
    before = len(engine.aspects())
    one.registerAspect(aspect)
    self.assertEqual(len(engine.aspects()), before + 1)
    self.assertIn(aspect, [*engine.aspects()])
