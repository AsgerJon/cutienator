"""
TestFramesAndWindows draws on frames, windows and paint devices of OpenGL, by
classes of a program that note what Qt calls and hand it on. By hand, as the
dots that come out are looked at, and as a window needs a screen.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import unittest
from typing import Any, List, Optional

from cutienator.QtCore import QByteArray, QPoint, QRect, QRectF, QSize
from cutienator.QtGui import QColor, QImage, QMatrix4x4, QOpenGLContext
from cutienator.QtGui import QPaintDevice, QPaintEngine, QPainter
from cutienator.QtGui import QPaintEvent, QResizeEvent
from cutienator.QtOpenGL import QOpenGLFramebufferObject
from cutienator.QtOpenGL import QOpenGLFramebufferObjectFormat
from cutienator.QtOpenGL import QOpenGLPaintDevice, QOpenGLTexture
from cutienator.QtOpenGL import QOpenGLTextureBlitter, QOpenGLWindow

from tests.kept_test import KeptTest
from tests.open_gl import OpenGLTest

RED, GREEN, BLUE = QColor(255, 0, 0), QColor(0, 255, 0), QColor(0, 0, 255)
WHITE, BLACK = QColor(255, 255, 255), QColor(0, 0, 0)
Frame, Metric = QOpenGLFramebufferObject, QPaintDevice.PaintDeviceMetric
#  'QInternal::OpenGL', what kind of paint device it is.
OPENGL = 0x0b


class Noting(QOpenGLPaintDevice):
  """A paint device of a program: notes each call and hands it on."""

  def __init__(self, *args: Any) -> None:
    """Has noted nothing yet."""
    self.noted = []
    QOpenGLPaintDevice.__init__(self, *args)

  def devType(self) -> int:
    """Notes that Qt asks what kind it is."""
    self.noted.append('devType')
    return super().devType()

  def paintEngine(self) -> Optional[QPaintEngine]:
    """Notes that Qt asks for what paints."""
    self.noted.append('paintEngine')
    return super().paintEngine()

  def metric(self, metric: Metric) -> int:
    """Notes what of its size Qt asks for."""
    self.noted.append(metric)
    return super().metric(metric)

  def ensureActiveTarget(self) -> None:
    """Notes that Qt is about to draw here."""
    self.noted.append('ensureActiveTarget')
    super().ensureActiveTarget()


class Window(QOpenGLWindow):
  """A window of a program: notes each call and hands it on."""

  def __init__(self, *args: Any) -> None:
    """Has noted nothing yet."""
    self.noted, self.given, self.failed = [], [], []
    QOpenGLWindow.__init__(self, *args)

  def paintGL(self) -> None:
    """Paints by a QPainter, and keeps the device Qt hands it."""
    self.noted.append('paintGL')
    painter = QPainter(self)
    painter.fillRect(QRect(0, 0, 200, 200), BLUE)
    painter.fillRect(QRect(10, 20, 30, 40), RED)
    painter.end()

  def paintEvent(self, event: Optional[QPaintEvent]) -> None:
    """Notes the event."""
    self.noted.append(('paintEvent', event.region().boundingRect().size()))
    super().paintEvent(event)
    self.noted.append('painted')

  def resizeEvent(self, event: Optional[QResizeEvent]) -> None:
    """Notes the event."""
    self.noted.append(('resizeEvent', event.size()))
    super().resizeEvent(event)

  def resizeGL(self, wide: int, high: int) -> None:
    """Notes the size."""
    self.noted.append(('resizeGL', QSize(wide, high)))

  def metric(self, metric: Metric) -> int:
    """Notes what of its size Qt asks for."""
    self.noted.append(metric)
    return super().metric(metric)

  def redirected(self, offset: Optional[QPoint]) -> Optional[QPaintDevice]:
    """Notes that Qt asks where to paint in its place."""
    self.given.append(super().redirected(offset))
    return self.given[-1]


class TestFramesAndWindows(OpenGLTest, KeptTest):
  """What can be drawn on, by OpenGL and by a QPainter."""

  def setUp(self) -> None:
    """A context with all functions OpenGL ever had."""
    super().setUp()
    names = {each.name: each for each in self.versions}
    self.one = names.get('QOpenGLFunctions_4_5_Compatibility', None)
    if self.one is None:
      raise unittest.SkipTest('there is no OpenGL 4.5 here')
    self.current()
    while self.one.glGetError():
      pass

  def current(self) -> None:
    """Goes to the context of the test."""
    self.assertTrue(self.one.context.makeCurrent(self.one.surface))

  def tearDown(self) -> None:
    """No call has left an error behind."""
    self.current()
    gc.collect()
    self.assertEqual(self.one.glGetError(), 0)
    super().tearDown()

  def fill(self, frame: Frame, *parts: Any, index: int = 0) -> None:
    """Fills parts of a frame, each a colour and its left, lower, width and
    height as OpenGL counts them."""
    for colour, (left, lower, wide, high) in parts:
      self.one.glClearTexSubImage(
          [*frame.textures()][index], 0, left, lower, 0, wide, high, 1,
          0x1908, 0x1401, bytes(colour.getRgb()))

  def test_frames(self) -> None:
    """Makes frames by a size and what is attached, or by a format."""
    kind = Frame.Attachment
    one = Frame(QSize(8, 6), kind.CombinedDepthStencil, 0x0DE1, 0x805B)
    self.assertTrue(one.isValid())
    self.assertEqual((one.size(), one.attachment()),
                     (QSize(8, 6), kind.CombinedDepthStencil))
    self.assertEqual(
        (one.format().textureTarget(), one.format().internalTextureFormat()),
        (0x0DE1, 0x805B))
    self.assertEqual(self.one.ask(
        'i', 1, 'glGetNamedFramebufferAttachmentParameteriv', one.handle(),
        0x8CE0, 0x8CD1), [one.texture()])
    self.assertEqual(self.one.ask(
        'i', 1, 'glGetTextureLevelParameteriv', one.texture(), 0, 0x1003),
        [0x805B])

    def held(name: int) -> int:
      """Says what sort of thing is attached: nothing, or a buffer."""
      return self.one.ask('i', 1, 'glGetNamedFramebufferAttachment'
                          'Parameteriv', one.handle(), name, 0x8CD0)[0]

    self.assertEqual((held(0x8D00), held(0x8D20)), (0x8D41, 0x8D41))
    one.setAttachment(kind.NoAttachment)
    self.assertEqual(one.attachment(), kind.NoAttachment)
    self.assertEqual((held(0x8D00), held(0x8D20)), (0, 0))
    one.setAttachment(kind.Depth)
    self.assertEqual((held(0x8D00), held(0x8D20)), (0x8D41, 0))
    one.addColorAttachment(QSize(5, 7), 0x8051)
    self.assertEqual([*one.sizes()], [QSize(8, 6), QSize(5, 7)])
    names = [*one.textures()]
    self.assertEqual((len(names), names[0]), (2, one.texture()))
    self.assertEqual([self.one.ask(
        'i', 1, 'glGetTextureLevelParameteriv', names[1], 0, name)[0]
        for name in (0x1000, 0x1001, 0x1003)], [5, 7, 0x8051])

  def test_formats(self) -> None:
    """Says in a format what a frame is to be like."""
    kind = QOpenGLFramebufferObjectFormat
    one = kind()
    self.assertEqual((one.samples(), one.mipmap(), one.textureTarget()),
                     (0, False, 0x0DE1))
    for name, value in (('Samples', 4), ('Mipmap', True),
                        ('TextureTarget', 0x84F5),
                        ('InternalTextureFormat', 0x8059),
                        ('Attachment', Frame.Attachment.Depth)):
      with self.subTest(name=name):
        other = kind(one)
        self.assertNotEqual(
            other.uglySide.getAddress(), one.uglySide.getAddress())
        self.assertTrue(other == one)
        self.assertFalse(other != one)
        getattr(other, 'set' + name)(value)
        self.assertEqual(getattr(other, name[0].lower() + name[1:])(), value)
        self.assertTrue(other != one)
        self.assertFalse(other == one)
        #  The one it was copied of is as it was.
        self.assertTrue(one == kind())
        one = other
        last = kind(one)
        self.assertTrue(last == one)
        one = kind()
    one.setSamples(4)
    many = Frame(16, 12, one)
    self.assertEqual((many.width(), many.height()), (16, 12))
    #  With several samples the dots are in a buffer, and in no texture: Qt
    #  gives the name of that. A driver may take more samples than asked.
    self.assertEqual(self.one.glIsRenderbuffer(many.texture()), 1)
    count = many.format().samples()
    self.assertGreaterEqual(count, 4)
    self.assertEqual(self.one.ask(
        'i', 1, 'glGetNamedFramebufferParameteriv', many.handle(), 0x80A9),
        [count])
    for isSmaller in (False, True):
      one = kind()
      one.setMipmap(isSmaller)
      frame = Frame(16, 12, one)
      self.assertEqual([self.one.ask(
          'i', 1, 'glGetTextureLevelParameteriv', frame.texture(), level,
          0x1000)[0] for level in (0, 1, 4)],
          [16, 8, 1] if isSmaller else [16, 0, 0])

  def colours(self, frame: Frame, *places: Any, index: int = 0
              ) -> List[QColor]:
    """Gives the colours of a frame, at places counted from the top."""
    #  Qt looks at the one that is drawn on alone, and would read another
    #  where the two were left apart.
    before = self.one.wholes(0x8CA6)[0]
    self.one.glBindFramebuffer(0x8D40, 0)
    image = frame.toImage(True, index)
    self.one.glBindFramebuffer(0x8D40, before)
    return [image.pixelColor(*place) for place in places]

  def test_copied_between_frames(self) -> None:
    """Copies parts of one frame into another, and goes back to the one that
    was in use, to the first of all, or stays."""
    source, target = Frame(8, 8), Frame(8, 8)
    for frame in (source, target):
      #  Qt attaches it to the frame that is in use.
      self.assertTrue(frame.bind())
      frame.addColorAttachment(QSize(8, 8))
    self.fill(source, (GREEN, (0, 0, 8, 8)), (RED, (0, 0, 4, 4)))
    self.fill(source, (BLUE, (0, 0, 8, 8)), index=1)

    def clean() -> None:
      """Has the target black, and a third frame in use."""
      for index in (0, 1):
        self.fill(target, (BLACK, (0, 0, 8, 8)), index=index)
      self.assertTrue(self.third.bind())

    def used() -> List[int]:
      """Gives what is drawn on, and what is read."""
      return [self.one.wholes(name)[0] for name in (0x8CA6, 0x8CAA)]

    self.third = Frame(8, 8)
    third = [self.third.handle()] * 2
    left, right = (1, 6), (6, 6)
    clean()
    Frame.blitFramebuffer(target, source, 0x4000, 0x2600)
    self.assertEqual(used(), third)
    self.assertEqual(self.colours(target, left, right, (1, 1)),
                     [RED, GREEN, GREEN])
    #  A QRect goes from below here: two dots of the red corner become the
    #  upper left four times four.
    clean()
    Frame.blitFramebuffer(target, QRect(0, 4, 4, 4), source,
                          QRect(1, 1, 2, 2), 0x4000, 0x2600, 0, 1)
    self.assertEqual(used(), third)
    self.assertEqual(self.colours(target, (0, 0), (3, 3), (4, 3), (3, 4),
                                  index=1), [RED, RED, BLACK, BLACK])
    self.assertEqual(self.colours(target, (0, 0)), [BLACK])
    policy = Frame.FramebufferRestorePolicy
    first = self.one.context.defaultFramebufferObject()
    for how, wanted in (
        (policy.DontRestoreFramebufferBinding,
         [target.handle(), source.handle()]),
        (policy.RestoreFramebufferBindingToDefault, [first, first]),
        (policy.RestoreFrameBufferBinding, third)):
      with self.subTest(how=how):
        clean()
        Frame.blitFramebuffer(
            target, QRect(5, 0, 3, 2), source, QRect(0, 0, 3, 2), 0x4000,
            0x2600, 1, 0, how)
        self.assertEqual(used(), wanted)
        self.assertEqual(
            self.colours(target, (5, 7), (7, 6), (4, 7), (5, 5)),
            [BLUE, BLUE, BLACK, BLACK])
        self.assertEqual(self.colours(target, (5, 7), index=1), [BLACK])
    #  As it is let go it goes back to what this context draws on first.
    self.assertTrue(self.third.release())
    del self.third

  def test_set_down(self) -> None:
    """Sets a texture down on a frame, a part of it, half there, or with red
    and blue changed."""
    one, frame = QOpenGLTextureBlitter(), Frame(8, 8)
    self.assertTrue(one.create())
    #  The first is of OpenGL ES alone; the second is asked of the driver.
    self.assertIs(one.supportsExternalOESTarget(), False)
    self.assertIs(one.supportsRectangleTarget(), any(
        self.one.context.hasExtension(QByteArray(name)) for name in (
            b'GL_ARB_texture_rectangle', b'GL_EXT_texture_rectangle')))
    image = QImage(4, 4, QImage.Format.Format_RGBA8888)
    image.fill(QColor(200, 100, 40))
    image.setPixelColor(3, 0, QColor(20, 220, 120))
    texture = QOpenGLTexture(
        image, QOpenGLTexture.MipMapGeneration.DontGenerateMipMaps)
    texture.setMinMagFilters(
        QOpenGLTexture.Filter.Nearest, QOpenGLTexture.Filter.Nearest)
    self.one.glDisable(0x0BE2)
    origin = QOpenGLTextureBlitter.Origin.OriginTopLeft
    place = one.targetTransform(QRectF(0, 0, 8, 8), QRect(0, 0, 8, 8))
    self.assertEqual(place, QMatrix4x4())

    def down(source: Any) -> List[Any]:
      """Sets it down on all of the frame, and gives two of its dots."""
      self.fill(frame, (BLACK, (0, 0, 8, 8)))
      self.assertTrue(frame.bind())
      self.one.glViewport(0, 0, 8, 8)
      one.bind()
      one.blit(texture.textureId(), place, source)
      one.release()
      dots = self.dots(self.one, 8)
      self.assertTrue(frame.release())
      #  The lower left one, and that at the upper right.
      return [tuple(dots[0]), tuple(dots[63])]

    plain, other = (200, 100, 40, 255), (20, 220, 120, 255)
    #  The image begins at the top, and so do the dots of the texture.
    self.assertEqual(down(origin), [plain, other])
    whole = one.sourceTransform(QRectF(0, 0, 4, 4), QSize(4, 4), origin)
    self.assertEqual(down(whole), [plain, other])
    #  The one dot of the upper right alone, on all of the frame: Qt counts
    #  the part from the other end where the image begins at the top.
    part = one.sourceTransform(QRectF(3, 3, 1, 1), QSize(4, 4), origin)
    self.assertEqual(down(part), [other, other])
    one.setRedBlueSwizzle(True)
    self.assertEqual(
        down(origin), [(40, 100, 200, 255), (120, 220, 20, 255)])
    one.setRedBlueSwizzle(False)
    one.setOpacity(0.2)
    self.assertEqual([each[3] for each in down(origin)], [51, 51])
    one.setOpacity(1.0)
    self.assertEqual(down(origin), [plain, other])
    one.destroy()

  def test_painted_by_a_program(self) -> None:
    """Paints on a paint device of a program, which Qt asks what it is."""
    frame = Frame(16, 12, Frame.Attachment.CombinedDepthStencil)
    self.assertTrue(frame.bind())
    empty = Noting()
    self.assertEqual((empty.size(), empty.dotsPerMeterY() > 0),
                     (QSize(), True))
    one = Noting(16, 12)
    self.assertEqual(one.size(), QSize(16, 12))
    self.assertIs(one.context(), self.one.context)
    painter = QPainter(one)
    self.assertEqual(one.noted.count('ensureActiveTarget'), 1)
    self.assertIn('devType', one.noted)
    self.assertIn('paintEngine', one.noted)
    painter.fillRect(0, 0, 16, 12, WHITE)
    painter.fillRect(1, 2, 3, 4, RED)
    painter.end()
    self.assertEqual(self.colours(frame, (1, 2), (3, 5), (4, 5), (1, 6)),
                     [RED, RED, WHITE, WHITE])
    self.assertEqual(QOpenGLPaintDevice.devType(one), OPENGL)
    self.assertEqual(one.paintEngine().type(), QPaintEngine.Type.OpenGL2)
    #  Turned upside down, three from the left and two from below.
    one.setPaintFlipped(True)
    self.assertTrue(one.paintFlipped())
    painter = QPainter(one)
    painter.fillRect(0, 0, 16, 12, WHITE)
    painter.fillRect(1, 2, 3, 4, RED)
    painter.end()
    self.assertEqual(self.colours(frame, (1, 9), (3, 6), (1, 2), (1, 10)),
                     [RED, RED, WHITE, WHITE])
    one.setPaintFlipped(False)
    #  A second one that is painted on in between has an engine of its own.
    other = Noting(16, 12)
    painter = QPainter(one)
    self.assertNotEqual(other.paintEngine().uglySide.getAddress(),
                        one.paintEngine().uglySide.getAddress())
    painter.end()
    self.assertTrue(frame.release())

  def test_how_large(self) -> None:
    """Says how large a paint device is, in dots and on paper."""
    one = Noting(QSize(4, 3))
    one.setSize(QSize(200, 100))
    self.assertEqual(one.size(), QSize(200, 100))
    one.setDotsPerMeterX(4000.0)
    one.setDotsPerMeterY(800.0)
    self.assertEqual((one.dotsPerMeterX(), one.dotsPerMeterY()),
                     (4000.0, 800.0))
    for ratio in (1.0, 2.5):
      one.setDevicePixelRatio(ratio)
      self.assertEqual(one.devicePixelRatioF(), ratio)
      self.assertEqual(one.metric(Metric.PdmDevicePixelRatio), int(ratio))
      self.assertEqual(
          one.metric(Metric.PdmDevicePixelRatioScaled), int(ratio * 0x10000))
    rows = (('width', Metric.PdmWidth, 200),
            ('height', Metric.PdmHeight, 100),
            ('widthMM', Metric.PdmWidthMM, 50),
            ('heightMM', Metric.PdmHeightMM, 125),
            ('depth', Metric.PdmDepth, 32),
            ('logicalDpiX', Metric.PdmDpiX, 102),
            ('logicalDpiY', Metric.PdmDpiY, 20),
            ('physicalDpiX', Metric.PdmPhysicalDpiX, 102),
            ('physicalDpiY', Metric.PdmPhysicalDpiY, 20),
            ('colorCount', Metric.PdmNumColors, 0))
    for name, metric, wanted in rows:
      with self.subTest(name=name):
        del one.noted[:]
        self.assertEqual(getattr(one, name)(), wanted)
        self.assertEqual(one.noted, [metric])
        self.assertEqual(one.metric(metric), wanted)

  def test_a_window(self) -> None:
    """Shows a window of a program, which paints by a QPainter."""
    held = QOpenGLWindow.UpdateBehavior
    one = Window(self.one.context, held.PartialUpdateBlit)
    self.assertIs(one.shareContext(), self.one.context)
    self.assertEqual(one.updateBehavior(), held.PartialUpdateBlit)
    self.assertIsNone(QOpenGLWindow.redirected(one, None))
    swapped = []
    one.frameSwapped.connect(lambda: swapped.append(len(one.noted)))
    one.resize(QSize(120, 90))
    try:
      one.show()
      self.until(lambda: swapped)
      size = one.size()
      noted = [each for each in one.noted if not isinstance(each, Metric)]
      self.assertIn(('resizeEvent', size), noted)
      self.assertEqual(noted[noted.index(('resizeEvent', size)) + 1],
                       ('resizeGL', size))
      at = noted.index(('paintEvent', size))
      self.assertEqual(noted[at + 1:at + 3], ['paintGL', 'painted'])
      self.assertEqual(one.metric(Metric.PdmWidth), size.width())
      del one.noted[:]
      self.assertEqual(one.metric(Metric.PdmDepth), 32)
      self.assertEqual(one.depth(), 32)
      self.assertEqual(one.noted, [Metric.PdmDepth] * 2)
      image = one.grabFramebuffer()
      ratio = one.devicePixelRatio()
      self.assertEqual(
          [image.pixelColor(int(x * ratio), int(y * ratio)) for x, y in (
              (12, 22), (38, 58), (5, 22), (12, 65))],
          [RED, RED, BLUE, BLUE])
      #  It paints on a device Qt made, and on none for another context.
      self.assertIsNotNone(one.given[0])
      self.assertEqual(one.given[0].devType(), OPENGL)
      self.current()
      self.assertIsNone(one.redirected(None))
      count = len(swapped)
      one.frameSwapped.emit()
      self.assertEqual(len(swapped), count + 1)
    finally:
      one.given = []
      one.destroy()

  def test_the_device_of_a_window(self) -> None:
    """Asks the paint device that Qt made for a window: it paints on the
    frame of the window, and goes there again as it is told to."""
    kind = QOpenGLWindow.UpdateBehavior.PartialUpdateBlit
    window = Window(self.one.context, kind)
    window.resize(QSize(120, 90))
    try:
      window.show()
      self.until(lambda: 'painted' in window.noted)
      window.makeCurrent()
      self.assertIs(QOpenGLContext.currentContext(), window.context())
      one = window.redirected(None)
      #  It has all that a paint device of OpenGL has, not of any.
      self.assertIsInstance(one, QOpenGLPaintDevice)
      self.assertIs(one.context(), window.context())
      self.assertEqual(one.devType(), OPENGL)
      self.assertEqual(one.paintEngine().type(), QPaintEngine.Type.OpenGL2)
      ratio = window.devicePixelRatio()
      self.assertEqual(
          (one.metric(Metric.PdmWidth), one.metric(Metric.PdmHeight)),
          (int(window.width() * ratio), int(window.height() * ratio)))
      self.assertEqual(one.metric(Metric.PdmDepth), 32)
      frame = window.defaultFramebufferObject()
      self.assertGreater(frame, 0)
      window.context().functions().glBindFramebuffer(0x8D40, 0)
      self.assertEqual(self.bound(window), 0)
      one.ensureActiveTarget()
      self.assertEqual(self.bound(window), frame)
    finally:
      window.given, one = [], None
      window.destroy()

  @staticmethod
  def bound(window: Window) -> int:
    """Gives the frame that a window's context draws on."""
    held = bytearray(4)
    window.context().functions().glGetIntegerv(0x8CA6, held)
    return int.from_bytes(held, 'little')
