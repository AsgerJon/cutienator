"""
TestSettingsOfRendering sets what the classes of Qt3D are told by members of
the enumerating classes of others, reads each back and hears of it. By hand:
Charon had no words for a member of another class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QList, QPointF, QUrl
from cutienator.QtGui import QColor, QGuiApplication, QImage, QVector3D

from tests.heard_test import HeardTest
from tests.in_folder import InFolder


class TestSettingsOfRendering(HeardTest, InFolder):
  """Textures, blending, picking, cameras, levels of detail, events."""

  @classmethod
  def setUpClass(cls) -> None:
    """Signals need an application."""
    super().setUpClass()
    here = Rituals.getInstalledParts()
    for part in ('Qt3DCore', 'Qt3DRender', 'Qt3DExtras'):
      if part not in here:
        raise SkipTest('%s is not installed here' % part)
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])

  def assertSaid(self, one: Any, name: str, *values: Any) -> None:
    """A setting is kept and told, and its signal carries each value."""
    self.assertKept(one, name, *values)
    self.assertHeard(one, name + 'Changed', *values)

  def test_data_of_a_texture(self) -> None:
    """What a texture is made of: ten settings that do not mix."""
    from cutienator.Qt3DRender import QAbstractTexture, QTextureData
    from cutienator.Qt3DRender import QTextureWrapMode
    one, wraps = QTextureData(), QTextureWrapMode.WrapMode
    kinds, filters = QAbstractTexture.Target, QAbstractTexture.Filter
    forms = QAbstractTexture.TextureFormat
    ways = QAbstractTexture.ComparisonFunction
    modes = QAbstractTexture.ComparisonMode
    rows = (
        ('target', kinds.Target3D, kinds.TargetCubeMap),
        ('format', forms.RGBA8_UNorm, forms.D24S8),
        ('minificationFilter', filters.Linear,
         filters.LinearMipMapNearest),
        ('magnificationFilter', filters.Nearest, filters.Linear),
        ('wrapModeX', wraps.Repeat, wraps.MirroredRepeat),
        ('wrapModeY', wraps.ClampToBorder, wraps.ClampToEdge),
        ('wrapModeZ', wraps.MirroredRepeat, wraps.Repeat),
        ('comparisonFunction', ways.CompareGreater, ways.CompareNever),
        ('comparisonMode', modes.CompareRefToTexture, modes.CompareNone))
    for name, first, _ in rows:
      self.assertKept(one, name, first)
    self.assertEqual([getattr(one, name)() for name, _, _ in rows],
                     [first for _, first, _ in rows])
    for name, _, second in rows:
      self.assertKept(one, name, second)
    self.assertEqual([getattr(one, name)() for name, _, _ in rows],
                     [second for _, _, second in rows])

  def test_blending(self) -> None:
    """How a color that lets light through is mixed with what lies behind."""
    from cutienator.Qt3DExtras import QForwardRenderer, QPhongAlphaMaterial
    from cutienator.Qt3DRender import QBlendEquation, QClearBuffers
    from cutienator.Qt3DRender import QBlendEquationArguments
    one, by = QPhongAlphaMaterial(), QBlendEquationArguments.Blending
    names = ('sourceRgbArg', 'destinationRgbArg', 'sourceAlphaArg',
             'destinationAlphaArg')
    first = (by.SourceAlpha, by.OneMinusSourceColor, by.One, by.Zero)
    second = (by.DestinationColor, by.ConstantColor, by.ConstantAlpha,
              by.SourceAlphaSaturate)
    for wanted in (first, second):
      for name, value in zip(names, wanted):
        self.assertSaid(one, name, value)
      self.assertEqual(
          tuple(getattr(one, name)() for name in names), wanted)
    how = QBlendEquation.BlendFunction
    self.assertEqual(one.blendFunctionArg(), how.Add)
    self.assertSaid(one, 'blendFunctionArg', how.Subtract, how.Max, how.Add)
    kinds = QClearBuffers.BufferType
    self.assertSaid(QForwardRenderer(), 'buffersToClear', kinds.DepthBuffer,
                    kinds.ColorBuffer, kinds.AllBuffers)

  def test_faces_and_places(self) -> None:
    """The face of a cube, the place a picture is drawn to, and what is
    waited for."""
    from cutienator.Qt3DRender import QAbstractTexture, QBlitFramebuffer
    from cutienator.Qt3DRender import QMemoryBarrier, QPickingSettings
    from cutienator.Qt3DRender import QRenderTargetOutput, QTextureImage
    from cutienator.Qt3DRender import QTextureDataUpdate
    faces = QAbstractTexture.CubeMapFace
    self.assertEqual(QTextureImage().face(), faces.CubeMapPositiveX)
    for one in (QTextureImage(), QRenderTargetOutput()):
      self.assertSaid(one, 'face', faces.CubeMapNegativeY,
                      faces.CubeMapPositiveZ, faces.AllFaces)
    one, other = QTextureDataUpdate(), QTextureDataUpdate()
    self.assertKept(one, 'face', faces.CubeMapNegativeX,
                    faces.CubeMapNegativeZ)
    other.setFace(faces.CubeMapPositiveY)
    other.setLayer(3)
    one.swap(other)
    self.assertEqual((one.face(), one.layer()), (faces.CubeMapPositiveY, 3))
    self.assertEqual(
        (other.face(), other.layer()), (faces.CubeMapNegativeZ, 0))
    one, points = QBlitFramebuffer(), QRenderTargetOutput.AttachmentPoint
    self.assertKept(one, 'sourceAttachmentPoint', points.Color3,
                    points.Depth)
    self.assertKept(one, 'destinationAttachmentPoint', points.Color1,
                    points.Stencil)
    self.assertEqual(one.sourceAttachmentPoint(), points.Depth)
    one, waits = QMemoryBarrier(), QMemoryBarrier.Operation
    self.assertEqual(
        one.waitOperations(), one.Operations(waits.NULL))
    self.assertSaid(one, 'waitOperations',
                    waits.ElementArray | waits.Uniform,
                    one.Operations(waits.TextureFetch))
    one = QPickingSettings()
    self.assertSaid(
        one, 'pickMethod', one.PickMethod.TrianglePicking,
        one.PickMethod.PrimitivePicking)
    self.assertSaid(
        one, 'pickResultMode', one.PickResultMode.AllPicks,
        one.PickResultMode.NearestPriorityPick)
    self.assertSaid(
        one, 'faceOrientationPickingMode',
        one.FaceOrientationPickingMode.BackFace,
        one.FaceOrientationPickingMode.FrontAndBackFace)

  def test_looking(self) -> None:
    """How a camera sees, and how near a thing is."""
    from cutienator.Qt3DRender import QCamera, QCameraLens, QLevelOfDetail
    from cutienator.Qt3DRender import QLevelOfDetailBoundingSphere
    kinds = QCameraLens.ProjectionType
    for one in (QCamera(), QCameraLens()):
      with self.subTest(one=type(one).__name__):
        self.assertEqual(one.projectionType(), kinds.PerspectiveProjection)
        self.assertSaid(one, 'projectionType', kinds.OrthographicProjection,
                        kinds.FrustumProjection)
    one = QCamera()
    one.setProjectionType(kinds.OrthographicProjection)
    self.assertEqual(
        one.lens().projectionType(), kinds.OrthographicProjection)
    ball = QLevelOfDetailBoundingSphere(QVector3D(1., 2., 3.), 4.)
    one, told = QLevelOfDetail(), []  # type: Any, List[Any]
    one.volumeOverrideChanged.connect(
        lambda given: told.append((given.center(), given.radius())))
    one.setVolumeOverride(ball)
    one.volumeOverrideChanged.emit(
        QLevelOfDetailBoundingSphere(QVector3D(5., 6., 7.), 8.))
    self.assertEqual(told, [(QVector3D(1., 2., 3.), 4.),
                            (QVector3D(5., 6., 7.), 8.)])

  def test_wrapping(self) -> None:
    """A texture takes how it goes on beyond its border from another."""
    from cutienator.Qt3DRender import QTexture2D, QTextureWrapMode
    modes = QTextureWrapMode.WrapMode
    one, other = QTexture2D(), QTexture2D()
    one.setWrapMode(QTextureWrapMode(
        modes.Repeat, modes.MirroredRepeat, modes.ClampToBorder))
    kept = one.wrapMode()
    self.assertEqual(
        (kept.x(), kept.y(), kept.z()),
        (modes.Repeat, modes.MirroredRepeat, modes.ClampToBorder))
    self.assertEqual(other.wrapMode().x(), modes.ClampToEdge)

  def test_what_was_hit(self) -> None:
    """The events of a click on a line, a point and a triangle, and what a
    ray met: each number in its own place."""
    from cutienator.Qt3DCore import QEntity
    from cutienator.Qt3DRender import QPickEvent, QPickLineEvent
    from cutienator.Qt3DRender import QPickPointEvent, QPickTriangleEvent
    from cutienator.Qt3DRender import QRayCaster, QRayCasterHit
    at, world, local = (
        QPointF(1., 2.), QVector3D(3., 4., 5.), QVector3D(6., 7., 8.))
    right, held = QPickEvent.Buttons.RightButton, (
        QPickEvent.Buttons.LeftButton.value
        | QPickEvent.Buttons.RightButton.value)
    shift = QPickEvent.Modifiers.ShiftModifier
    line = QPickLineEvent(
        at, world, local, 9., 10, 11, 12, right, held, shift.value)
    self.assertEqual((line.edgeIndex(), line.vertex1Index(),
                      line.vertex2Index()), (10, 11, 12))
    point = QPickPointEvent(
        at, world, local, 9., 13, right, held, shift.value)
    self.assertEqual(point.pointIndex(), 13)
    three = QPickTriangleEvent(
        at, world, local, 9., 14, 15, 16, 17, right, held, shift.value,
        QVector3D(.25, .5, .75))
    self.assertEqual(
        (three.triangleIndex(), three.vertex1Index(), three.vertex2Index(),
         three.vertex3Index()), (14, 15, 16, 17))
    self.assertEqual(three.uvw(), QVector3D(.25, .5, .75))
    for one in (line, point, three):
      self.assertEqual(
          (one.position(), one.worldIntersection(), one.localIntersection(),
           one.distance()), (at, world, local, 9.))
      self.assertEqual((one.button(), one.buttons(), one.modifiers()),
                       (right, held, shift.value))
    thing, kinds = QEntity(), QRayCasterHit.HitType
    hit = QRayCasterHit(
        kinds.TriangleHit, thing.id(), 9., local, world, 18, 19, 20, 21)
    self.assertEqual(
        (hit.type(), hit.entityId(), hit.distance(),
         hit.localIntersection(), hit.worldIntersection()),
        (kinds.TriangleHit, thing.id(), 9., local, world))
    self.assertEqual(
        (hit.primitiveIndex(), hit.vertex1Index(), hit.vertex2Index(),
         hit.vertex3Index()), (18, 19, 20, 21))
    one, told = QRayCaster(), []  # type: Any, List[Any]
    one.hitsChanged.connect(lambda hits: told.append(
        [(each.distance(), each.primitiveIndex()) for each in hits]))
    one.hitsChanged.emit(QList[QRayCasterHit]([hit, hit]))
    self.assertEqual(told, [[(9., 18), (9., 18)]])

  def test_files(self) -> None:
    """A shader is read from a file; a picture gives its dots, and lets them
    go."""
    from cutienator.Qt3DRender import QShaderProgram, QTextureImage
    from cutienator.Qt3DRender import QTextureImageData
    self.write('a.vert', b'void main() {}\n')
    self.assertEqual(bytes(QShaderProgram.loadSource(
        QUrl.fromLocalFile('%s/a.vert' % self.folder))), b'void main() {}\n')
    self.assertEqual(bytes(QShaderProgram.loadSource(
        QUrl.fromLocalFile('%s/none' % self.folder))), b'')
    image = QImage(4, 2, QImage.Format.Format_RGBA8888)
    image.fill(QColor(1, 2, 3, 255))
    self.assertTrue(image.save('a.png'))
    one = QTextureImage()
    one.setSource(QUrl.fromLocalFile('%s/a.png' % self.folder))
    given = one.dataGenerator()
    self.assertIsNotNone(given)
    self.assertTrue(given == one.dataGenerator())
    read = given()
    self.assertEqual((read.width(), read.height()), (4, 2))
    self.assertEqual(bytes(read.data())[:4], b'\x01\x02\x03\xff')
    data = QTextureImageData()
    data.setImage(image)
    self.assertEqual((data.width(), data.height()), (4, 2))
    self.assertEqual(len(data.data()), 32)
    data.cleanup()
    self.assertEqual(len(data.data()), 0)
    data.setImage(image)
    self.assertEqual(len(data.data()), 32)

  def test_reader_of_a_program(self) -> None:
    """A program's class that reads a property for the shaders."""
    from cutienator.QtCore import QVariant
    from cutienator.Qt3DRender import PropertyReaderInterface

    class Own(PropertyReaderInterface):
      """Doubles a number."""

      def readProperty(self, value: QVariant) -> QVariant:
        """Reads it."""
        return QVariant(value.toInt()[0] * 2)

    self.assertEqual(Own().readProperty(QVariant(21)).toInt()[0], 42)
