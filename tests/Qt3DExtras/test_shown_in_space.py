"""
TestShownInSpace draws a scene of Qt3D in a window: a picture painted by a
program, a capture of what was drawn, what the graphics card says that it
can, and the events of the window. By hand: Charon draws nothing, and the
card is another one on every machine.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QCoreApplication, QRect, QSize
from cutienator.QtCore import qInstallMessageHandler
from cutienator.QtGui import QColor, QGuiApplication, QImage
from cutienator.QtGui import QOffscreenSurface, QOpenGLContext, QPainter
from cutienator.QtGui import QResizeEvent, QSurfaceFormat

from tests.handed_on import HandedOn
from tests.heard_test import HeardTest
from tests.in_folder import InFolder

#  The numbers OpenGL has for what it is asked, of its own header.
VENDOR, RENDERER, VERSION, WORDS = 0x1F00, 0x1F01, 0x1F02, 0x8B8C
NUMBERS = (('maxSamples', 0x8D57), ('maxTextureSize', 0x0D33),
           ('maxTextureUnits', 0x8872), ('maxTextureLayers', 0x88FF),
           ('maxUBOSize', 0x8A30), ('maxUBOBindings', 0x8A2F),
           ('maxImageUnits', 0x8F38), ('maxSSBOSize', 0x90DE),
           ('maxSSBOBindings', 0x90DD), ('maxComputeInvocations', 0x90EB),
           ('maxComputeSharedMemorySize', 0x8262))


class TestShownInSpace(HeardTest, InFolder):
  """Qt3DWindow, QPaintedTextureImage, QRenderCapabilities."""

  @classmethod
  def setUpClass(cls) -> None:
    """A window needs an application."""
    super().setUpClass()
    here = Rituals.getInstalledParts()
    for part in ('Qt3DCore', 'Qt3DRender', 'Qt3DExtras'):
      if part not in here:
        raise SkipTest('%s is not installed here' % part)
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])

  def setUp(self) -> None:
    """A window of Qt3D writes into the environment of the program what it
    draws with; it is put back, as others read it."""
    super().setUp()
    self.putBackLater('QSG_RHI_BACKEND', 'QT3D_RENDERER')

  @staticmethod
  def painted() -> type:
    """Gives a class of a program that paints a picture for a texture."""
    from cutienator.Qt3DRender import QPaintedTextureImage

    class Painted(QPaintedTextureImage):
      """Is red, and its left half green."""

      seen = ()  # type: Any

      def paint(self, painter: QPainter) -> None:
        """Paints it."""
        size = painter.device().width(), painter.device().height()
        self.seen += (size,)
        painter.fillRect(QRect(0, 0, *size), QColor(255, 0, 0))
        painter.fillRect(
            QRect(0, 0, size[0] // 2, size[1]), QColor(0, 255, 0))

    return Painted

  def test_painted(self) -> None:
    """A picture is painted anew for each new size, and when a program says
    so; what is given to the card is the picture."""
    one = self.painted()()
    self.assertEqual(one.size(), QSize(256, 256))
    self.assertEqual((one.width(), one.height()), (256, 256))
    told = {name: self.listen(getattr(one, name + 'Changed'))
            for name in ('width', 'height', 'size')}
    first = one.dataGenerator()
    self.assertEqual(one.seen, ())
    one.setSize(QSize(8, 6))
    self.assertEqual(one.size(), QSize(8, 6))
    self.assertEqual(one.seen, ((8, 6),))
    #  Qt says the height for the width here: a slip of its own
    #  (qpaintedtextureimage.cpp, setSize).
    self.assertEqual(told['width'], [(6,)])
    self.assertEqual(told['height'], [(6,)])
    self.assertEqual(told['size'], [(QSize(8, 6),)])
    one.setWidth(4)
    self.assertEqual(one.size(), QSize(4, 6))
    one.setHeight(2)
    self.assertEqual(one.size(), QSize(4, 2))
    self.assertEqual(told['size'][1:], [(QSize(4, 6),), (QSize(4, 2),)])
    self.assertEqual(one.seen, ((8, 6), (4, 6), (4, 2)))
    #  The same size, or none, paints nothing.
    one.setSize(QSize(4, 2))
    one.setWidth(0)
    self.assertEqual(len(one.seen), 3)
    before = one.dataGenerator()
    self.assertFalse(before == first)
    self.assertTrue(before == one.dataGenerator())
    #  Green on the left and red on the right, four numbers for a dot.
    given = before()
    self.assertEqual((given.width(), given.height()), (4, 2))
    row = b'\x00\xff\x00\xff' * 2 + b'\xff\x00\x00\xff' * 2
    self.assertEqual(bytes(given.data()), row * 2)
    one.update()
    one.update(QRect(0, 0, 1, 1))
    self.assertEqual(len(one.seen), 5)
    self.assertFalse(before == one.dataGenerator())
    for name, value in (('widthChanged', 7), ('heightChanged', 9),
                        ('sizeChanged', QSize(7, 9))):
      self.assertHeard(one, name, value)

  def test_what_the_card_can(self) -> None:
    """The same as OpenGL says to whoever asks it."""
    from cutienator.Qt3DRender import QRenderCapabilities
    context, surface = QOpenGLContext(), QOffscreenSurface()
    context.setFormat(QSurfaceFormat.defaultFormat())
    if not context.create():
      self.assertFalse(QRenderCapabilities().isValid())
      self.skipTest('there is no OpenGL here')
    surface.setFormat(context.format())
    surface.create()
    one = QRenderCapabilities()
    self.assertTrue(one.isValid())
    self.assertTrue(context.makeCurrent(surface))
    self.addCleanup(context.doneCurrent)
    can, form = context.functions(), context.format()
    kind = one.API.OpenGLES if context.isOpenGLES() else one.API.OpenGL
    self.assertEqual(one.api(), kind)
    version = form.majorVersion(), form.minorVersion()
    self.assertEqual((one.majorVersion(), one.minorVersion()), version)
    self.assertEqual(one.profile().value, form.profile().value)
    self.assertEqual(
        [*one.extensions()],
        sorted(bytes(each).decode() for each in context.extensions()))

    def words(which: int) -> str:
      """Asks OpenGL for a text."""
      said = can.glGetString(which)
      return said if isinstance(said, str) else bytes(said).decode()

    self.assertEqual(
        (one.vendor(), one.renderer(), one.driverVersion(),
         one.glslVersion()),
        (words(VENDOR), words(RENDERER), words(VERSION), words(WORDS)))
    #  Qt looks at the two numbers of the version one by one: at 4.0 it says
    #  that there are no blocks of numbers (qrendercapabilities.cpp).
    major, minor = version
    least = (3, 2) if context.isOpenGLES() else (4, 3)
    isNew = major >= least[0] and minor >= least[1]
    self.assertEqual(
        (one.supportsUBO(), one.supportsSSBO(), one.supportsImageStore(),
         one.supportsCompute()),
        (major >= 3 and minor >= 1, isNew, isNew, isNew))
    if not isNew or context.isOpenGLES():
      return
    for name, which in NUMBERS:
      with self.subTest(name=name):
        self.assertEqual(getattr(one, name)(), self.number(can, which))
    more = context.extraFunctions()
    for name, which in (('Count', 0x91BE), ('Size', 0x91BF)):
      for at, letter in enumerate('XYZ'):
        with self.subTest(name=name, letter=letter):
          self.assertEqual(
              getattr(one, 'maxWorkGroup%s%s' % (name, letter))(),
              self.number(more, which, at))

  @staticmethod
  def number(can: Any, which: int, *at: int) -> int:
    """Asks OpenGL for a number, or for one of three."""
    from ctypes import c_int
    held = (c_int * 4)()
    if at:
      can.glGetIntegeri_v(which, at[0], held)
    else:
      can.glGetIntegerv(which, held)
    return held[0]

  def test_window(self) -> None:
    """A program's class of the window hands on what comes: the picture is
    as wide as the window, and the scene is there once it is shown."""
    from cutienator.Qt3DCore import QEntity
    from cutienator.Qt3DExtras import Qt3DWindow
    from cutienator.QtGui import QShowEvent
    names = ('event', 'resizeEvent', 'showEvent')
    for own in (False, True):
      with self.subTest(own=own):
        make = HandedOn.handingOn(Qt3DWindow, *names) if own else Qt3DWindow
        one = make()
        one.resize(300, 100)
        self.assertTrue(QCoreApplication.sendEvent(
            one, QResizeEvent(QSize(300, 100), QSize(9, 9))))
        self.assertEqual(one.camera().aspectRatio(), 3.)
        one.resize(100, 200)
        self.assertTrue(QCoreApplication.sendEvent(
            one, QResizeEvent(QSize(100, 200), QSize(300, 100))))
        self.assertEqual(one.camera().aspectRatio(), .5)
        if own:
          self.assertEqual(
              make.taken, ['event', 'resizeEvent', 'event', 'resizeEvent'])
        if not QOpenGLContext().create():
          continue
        #  Shown, it makes the scene of its own go on.
        camera, root = one.camera(), QEntity()
        one.setRootEntity(root)
        self.assertEqual([*root.parentNode().components()], [])
        QCoreApplication.sendEvent(one, QShowEvent())
        self.assertIn(
            one.renderSettings(), [*root.parentNode().components()])
        self.assertIs(camera.parentNode(), root.parentNode())
        if own:
          self.assertEqual({*make.taken}, {*names})

  def test_animations(self) -> None:
    """A window takes one more aspect by its name; of a name nobody has Qt
    complains."""
    #  Until 2026-12-26 Qt knew the name only after a class of Qt3DAnimation
    #  was used (P358).
    if 'Qt3DAnimation' not in Rituals.getInstalledParts():
      self.skipTest('Qt3DAnimation is not installed here')
    from cutienator.Qt3DExtras import Qt3DWindow
    one, said = Qt3DWindow(), []
    before = qInstallMessageHandler(
        lambda kind, where, text: said.append(text))
    self.addCleanup(qInstallMessageHandler, before)
    one.registerAspect('animation')
    self.assertEqual(said, [])
    one.registerAspect('no such one')
    self.assertEqual(len(said), 1)
    self.assertIn('no such one', said[0])

  def test_captured(self) -> None:
    """What was drawn is given back as a picture, and saved."""
    from cutienator.Qt3DCore import QEntity
    from cutienator.Qt3DExtras import Qt3DWindow
    from cutienator.Qt3DRender import QRenderCapture
    if QGuiApplication.platformName() in ('offscreen', 'minimal'):
      self.skipTest('there is no screen here')
    one, root = Qt3DWindow(), QEntity()
    self.addCleanup(one.hide)
    graph = one.defaultFrameGraph()
    graph.setClearColor(QColor(0, 0, 255))
    capture = QRenderCapture()
    one.activeFrameGraph().setParent(capture)
    one.setActiveFrameGraph(capture)
    one.setRootEntity(root)
    one.resize(80, 60)
    one.show()
    self.until(one.isExposed)
    replies = [capture.requestCapture(), capture.requestCapture()]
    self.until(lambda: all(each.isComplete() for each in replies))
    numbers = [each.captureId() for each in replies]
    self.assertEqual(numbers[1], numbers[0] + 1)
    image = replies[0].image()
    self.assertEqual(image.size(), one.size() * one.devicePixelRatio())
    self.assertEqual(image.pixelColor(40, 30), QColor(0, 0, 255))
    self.assertTrue(replies[0].saveImage('%s/a.png' % self.folder))
    self.assertEqual(QImage('a.png').pixelColor(40, 30), QColor(0, 0, 255))
    self.assertFalse(replies[0].saveImage('%s/no/a.png' % self.folder))
