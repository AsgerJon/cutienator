"""
TestMadeAndCopied makes, copies or is refused the small objects of QtGui:
what a gradient keeps, the names of native things, the data of a brush, what
a paint engine is handed. And it looks at classes of a program whose method
Qt has none of. By hand, as each has a way of its own.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
import ctypes
import gc
import sys
import threading
from typing import Any, List

from worktoy.waitaminute.dispatch import DispatchException

from cutienator.QtCore import QObject, QPoint, QPointF, QRectF, Qt
from cutienator.QtCore import qInstallMessageHandler
from cutienator.QtGui import QAbstractUndoItem, QAccessible
from cutienator.QtGui import QAccessibleBridge, QAccessibleBridgePlugin
from cutienator.QtGui import QAccessibleEvent, QAccessibleInterface
from cutienator.QtGui import QAccessiblePlugin, QBrushData
from cutienator.QtGui import QBrushDataPointerDeleter, QColor
from cutienator.QtGui import QDesktopServices, QFont, QFontMetricsF
from cutienator.QtGui import QGenericPlugin, QGradient, QGuiApplication
from cutienator.QtGui import QImage, QNativeInterface, QOffscreenSurface
from cutienator.QtGui import QOpenGLContext, QOpenGLExtraFunctionsPrivate
from cutienator.QtGui import QOpenGLFunctions, QPaintEngine
from cutienator.QtGui import QPaintEngineState, QPainter, QPixmap, QRawFont
from cutienator.QtGui import QSyntaxHighlighter, QTextDocument, QTextItem
from cutienator.QtGui import QVulkanWindowRenderer

from tests.kept_test import KeptTest

Native = QNativeInterface


class Engine(QPaintEngine):
  """Draws nothing, and tries to copy what it is handed."""

  def __init__(self) -> None:
    """It can do all there is."""
    super().__init__(QPaintEngine.PaintEngineFeature.AllFeatures)
    self.words, self.refused = [], []

  def begin(self, device: Any) -> bool:
    """Begins."""
    return True

  def end(self) -> bool:
    """Ends."""
    return True

  def type(self) -> QPaintEngine.Type:
    """Says that it is of a program."""
    return QPaintEngine.Type.User

  def drawPixmap(self, r: QRectF, pm: QPixmap, sr: QRectF) -> None:
    """Draws nothing."""

  def updateState(self, state: QPaintEngineState) -> None:
    """Is told of the pen and the like."""
    self.attempt(QPaintEngineState, state)

  def drawTextItem(self, p: QPointF, textItem: QTextItem) -> None:
    """Is told of words."""
    self.words.append(textItem.text())
    self.attempt(QTextItem, textItem)

  def attempt(self, kind: Any, one: Any) -> None:
    """Notes how a copy, and a new one, are refused."""
    for name, call in (('new', kind), ('of', lambda: kind(one)),
                       ('copy', lambda: copy.copy(one))):
      try:
        call()
        self.refused.append((kind.__name__, name, 'made'))
      except TypeError as error:
        self.refused.append((kind.__name__, name, type(error).__name__))


class Paper(QImage):
  """An image that is painted on by the engine of the program."""

  def __init__(self, engine: Engine) -> None:
    """Keeps the engine."""
    super().__init__(60, 40, QImage.Format.Format_RGB32)
    self.engine = engine

  def paintEngine(self) -> QPaintEngine:
    """Gives it."""
    return self.engine


class Undone(QAbstractUndoItem):
  """What a program undoes, in a list of what a document does."""

  noted = ()

  def undo(self) -> None:
    """Notes it, and asks Qt, which has nothing for it."""
    self.noted += ('undo',)
    super().undo()

  def redo(self) -> None:
    """The same for the way back."""
    self.noted += ('redo',)
    super().redo()


class Coloured(QSyntaxHighlighter):
  """Colours nothing."""

  def highlightBlock(self, text: str) -> None:
    """Asks Qt, which has nothing for it."""
    super().highlightBlock(text)


class Bridge(QAccessibleBridge):
  """Would tell other programs of this one."""

  def setRootObject(self, one: Any) -> None:
    """Asks Qt, which has nothing for it."""
    super().setRootObject(one)

  def notifyAccessibilityUpdate(self, event: QAccessibleEvent) -> None:
    """Asks Qt, which has nothing for it."""
    super().notifyAccessibilityUpdate(event)


class Bridges(QAccessibleBridgePlugin):
  """Would make a bridge."""

  def create(self, key: str) -> Any:
    """Asks Qt, which has nothing for it."""
    return super().create(key)


class Readers(QAccessiblePlugin):
  """Would say what an object is to a reader."""

  def create(self, key: str, one: Any) -> Any:
    """Asks Qt, which has nothing for it."""
    return super().create(key, one)


class Devices(QGenericPlugin):
  """Would make what reads a device."""

  def create(self, name: str, spec: str) -> Any:
    """Asks Qt, which has nothing for it."""
    return super().create(name, spec)


class Observer(QAccessible.ActivationObserver):
  """Hears that a reader came or went."""

  def __init__(self) -> None:
    """Has heard nothing."""
    super().__init__()
    self.heard = []

  def accessibilityActiveChanged(self, active: bool) -> None:
    """Notes it."""
    self.heard.append(active)


class Frames(QVulkanWindowRenderer):
  """Draws nothing."""

  def startNextFrame(self) -> None:
    """Asks Qt, which has nothing for it."""
    super().startNextFrame()


class TestMadeAndCopied(KeptTest):
  """Small objects of QtGui, and classes that a program finishes."""

  @classmethod
  def setUpClass(cls) -> None:
    """Makes the program."""
    super().setUpClass()
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])

  def assertOwn(self, *some: Any) -> None:
    """Checks that each stands for a C++ object of its own."""
    places = {one.uglySide.getAddress() for one in some}
    self.assertEqual(len(places), len(some))
    self.assertNotIn(None, places)
    self.assertNotIn(0, places)

  def needLinux(self) -> None:
    """Skips a test of what Qt has on Linux alone."""
    if not sys.platform.startswith('linux'):
      self.skipTest('Qt has these on Linux alone')

  def test_names_of_native_things(self) -> None:
    """Makes and copies what Qt finds a native interface by."""
    self.needLinux()
    for name in ('QEGLContext', 'QGLXContext', 'QWaylandApplication',
                 'QWaylandScreen', 'QX11Application'):
      with self.subTest(name=name):
        kind = getattr(Native, name)
        one = kind.TypeInfo()
        other = kind.TypeInfo(one)
        self.assertIs(type(other), kind.TypeInfo)
        self.assertOwn(one, other, copy.copy(one), copy.deepcopy(one))

  def test_native_things_of_a_program(self) -> None:
    """Makes a native interface that a program writes: only one that writes
    all of its methods is made, and C++ calls what it wrote."""
    self.needLinux()
    rows = (
        ('QEGLContext', 'nativeContext config display invalidateContext'),
        ('QGLXContext', 'nativeContext'), ('QWaylandScreen', 'output'),
        ('QWaylandApplication', 'display compositor seat keyboard pointer '
         'touch lastInputSerial lastInputSeat xkbContext'))
    for name, methods in rows:
      with self.subTest(name=name):
        kind = getattr(Native, name)
        names = methods.split()
        self.assertTrue(all(hasattr(kind, each) for each in names))
        with self.assertRaises(TypeError) as caught:
          kind()
        for each in names:
          self.assertIn("'%s'" % each, str(caught.exception))
        asked = []  # type: List[str]
        written = {each: self.answer(asked, each) for each in names}
        one = type(kind)('Own', (kind,), written)()
        #  As C++ calls it: by the table of its methods, in the order of the
        #  header, behind the two that remove it.
        place = one.uglySide.getAddress()
        table = (ctypes.c_void_p * (2 + len(names))).from_address(
            ctypes.c_void_p.from_address(place).value)
        call = ctypes.CFUNCTYPE(ctypes.c_void_p, ctypes.c_void_p)
        given = [call(method)(place) for method in table[2:]]
        self.assertEqual(asked, names)
        #  'invalidateContext' answers nothing.
        self.assertEqual(
            [each for name, each in zip(names, given) if name[0] != 'i'],
            [1 + at for at, name in enumerate(names) if name[0] != 'i'])

  @staticmethod
  def answer(asked: List[str], name: str) -> Any:
    """Gives a method that notes its name, and answers how many were."""

    def given(self: Any) -> int:
      """Answers it."""
      asked.append(name)
      return len(asked)

    return given

  def test_what_a_gradient_keeps(self) -> None:
    """Makes and copies the places a gradient keeps: six numbers."""
    kind, held = QGradient.QGradientData, ctypes.c_double * 6

    def numbers(one: Any) -> List[float]:
      """Gives them."""
      return [*held.from_address(one.uglySide.getAddress())]

    one = kind()
    self.assertEqual(numbers(one), [0.0] * 6)
    given = [1.5, -2.5, 3.0, 4.0, 5.0, 6.25]
    held.from_address(one.uglySide.getAddress())[:] = given
    other = kind(one)
    self.assertOwn(one, other)
    held.from_address(one.uglySide.getAddress())[0] = 9.0
    self.assertEqual(numbers(other), given)

  def test_plain_ones(self) -> None:
    """Makes what has nothing of its own, and no reader of the screen."""
    one = QDesktopServices()
    other = QDesktopServices(one)
    self.assertIs(type(other), QDesktopServices)
    self.assertOwn(one, other)
    #  All that QAccessible has is asked of the class: Qt gives no object,
    #  so there is none to copy.
    for given in ((), (None,), (one,)):
      with self.assertRaises(DispatchException):
        QAccessible(*given)
    self.assertEqual(QColor(b'#102030'), QColor(16, 32, 48))
    self.assertEqual(QColor(b'steelblue').name(), '#4682b4')
    for none in (b'no colour', b'', None):
      self.assertFalse(QColor(none).isValid())

  def test_handed_to_an_engine(self) -> None:
    """Refuses a program what only Qt hands to a paint engine."""
    engine = Engine()
    painter = QPainter(Paper(engine))
    painter.setPen(QColor(1, 2, 3))
    painter.drawText(QPoint(5, 20), 'word')
    painter.end()
    self.assertEqual(engine.words, ['word'])
    for name in ('QTextItem', 'QPaintEngineState'):
      self.assertLessEqual({(name, how, 'EldritchError') for how in (
          'new', 'of', 'copy')}, {*engine.refused})
    self.assertNotIn('made', [row[2] for row in engine.refused])

  def test_methods_qt_has_none_of(self) -> None:
    """Says so, where a class of a program asks Qt for a method that only
    the program can write; and has Qt call what the program wrote."""
    undone, document = Undone(), QTextDocument('a word')
    event = QAccessibleEvent(document, QAccessible.Event.Focus)
    rows = (
        (undone, 'undo', ()), (undone, 'redo', ()),
        (Coloured(document), 'highlightBlock', ('text',)),
        (Bridge(), 'setRootObject', (None,)),
        (Bridge(), 'notifyAccessibilityUpdate', (event,)),
        (Bridges(), 'create', ('a',)),
        (Readers(), 'create', ('a', QObject())),
        (Devices(), 'create', ('a', 'b')),
        (Frames(), 'startNextFrame', ()))
    for one, name, given in rows:
      with self.subTest(kind=type(one).__name__, name=name):
        with self.assertRaises(NotImplementedError) as caught:
          getattr(one, name)(*given)
        self.assertIn("'%s'" % name, str(caught.exception))
        self.assertIn(type(one).__name__, str(caught.exception))
    self.assertEqual(undone.noted, ('undo', 'redo'))
    with self.assertRaises(NotImplementedError):
      QAccessible.ActivationObserver.accessibilityActiveChanged(
          Observer(), True)

  def test_a_reader_comes_and_goes(self) -> None:
    """Tells an observer of a program that a reader of the screen came and
    went, and nothing once it is taken out."""
    before = QAccessible.isActive()
    self.addCleanup(QAccessible.setActive, before)
    QAccessible.setActive(False)
    one = Observer()
    QAccessible.installActivationObserver(one)
    try:
      QAccessible.setActive(True)
      self.assertTrue(QAccessible.isActive())
      QAccessible.setActive(False)
      self.assertEqual(one.heard[-2:], [True, False])
      count = len(one.heard)
      #  It lets the bridges of plugins go, of which Qt has none; who asks
      #  and who is told stay as they are.
      QAccessible.cleanup()
      QAccessible.setActive(True)
      self.assertEqual(one.heard[count:], [True])
      image = QAccessible.queryAccessibleInterface(self.app)
      self.assertIsInstance(image, QAccessibleInterface)
    finally:
      QAccessible.removeActivationObserver(one)
    count = len(one.heard)
    QAccessible.setActive(False)
    self.assertEqual(len(one.heard), count)

  def test_data_of_a_brush(self) -> None:
    """Lets go of the data of a brush that others still have."""
    one, leave = QBrushData(), QBrushDataPointerDeleter()
    one.color = QColor(1, 2, 3)
    one.ref.storeRelaxed(3)
    leave(one)
    self.assertEqual(one.ref.loadRelaxed(), 2)
    QBrushDataPointerDeleter(leave)(one)
    self.assertEqual(one.ref.loadRelaxed(), 1)
    self.assertEqual(one.color, QColor(1, 2, 3))
    leave(None)
    self.assertEqual(one.ref.loadRelaxed(), 1)

  def test_data_of_a_brush_that_is_gone(self) -> None:
    """Has the last one let go of the data of a brush: it is gone then, and
    says so. Qt takes that of a picture or a gradient for a larger object, so
    the plain data is not let go of as one of those."""
    one, leave = QBrushData(), QBrushDataPointerDeleter()
    one.ref.storeRelaxed(1)
    kinds = Qt.BrushStyle
    for kind in (kinds.TexturePattern, kinds.LinearGradientPattern,
                 kinds.RadialGradientPattern, kinds.ConicalGradientPattern):
      one.style = kind
      with self.assertRaises(ValueError):
        leave(one)
      self.assertEqual((one.ref.loadRelaxed(), one.style), (1, kind))
    one.style = kinds.SolidPattern
    leave(one)
    with self.assertRaises(RuntimeError):
      one.style
    with self.assertRaises(RuntimeError):
      one.color = QColor(1, 2, 3)
    with self.assertRaises(RuntimeError):
      leave(one)

  def test_fonts_begun_anew(self) -> None:
    """Has Qt forget the fonts it has at hand: it reads the same font anew,
    and words are as wide as before, of a font from before as well. Two
    others do nothing in Qt. Each thread has fonts of its own at hand, so
    those of the program stay."""
    found, kept = [], []

    def measure() -> None:
      """Notes how wide words are, before and after each."""
      font = QFont()
      font.setPixelSize(17)
      found.append(QFontMetricsF(font).horizontalAdvance('a few words'))
      for forget in (QFont.cleanup, QFont.initialize, QFont.cacheStatistics,
                     QFont.cleanup):
        before = QRawFont.fromFont(font)
        kept.append(before == QRawFont.fromFont(QFont(font)))
        found.append(forget())
        #  One is the other where Qt has it at hand, and read it once.
        other = QFont()
        other.setPixelSize(17)
        kept.append(before == QRawFont.fromFont(other))
        other = QFont(font.family())
        other.setPixelSize(17)
        for each in (font, other):
          found.append(
              QFontMetricsF(each).horizontalAdvance('a few words'))

    thread = threading.Thread(target=measure)
    thread.start()
    thread.join(60)
    self.assertFalse(thread.is_alive())
    self.assertGreater(found[0], 0)
    self.assertEqual(found, [
        found[0], *(None, found[0], found[0]) * 4])
    self.assertEqual(
        kept, [True, False, True, True, True, True, True, False])

  def test_a_number_on_the_icon(self) -> None:
    """Asks the desktop for a number on the icon of the program: under X11 it
    is asked by the name of a file, and Qt warns where there is none."""
    if self.app.platformName() != 'xcb':
      self.skipTest('this platform says nothing of it')
    before, said = self.app.desktopFileName(), []
    self.addCleanup(self.app.setDesktopFileName, before)
    handler = qInstallMessageHandler(
        lambda kind, context, text: said.append(text))
    try:
      self.app.setDesktopFileName('')
      self.app.setBadgeNumber(3)
    finally:
      qInstallMessageHandler(handler)
    self.assertEqual(said, ['Cannot set badge number - '
                            'QGuiApplication::desktopFileName() is empty'])

  def test_behind_the_functions(self) -> None:
    """Copies the addresses that are behind the functions of a context."""
    context, surface = QOpenGLContext(), QOffscreenSurface()
    if not context.create():
      self.skipTest('there is no OpenGL here')
    surface.setFormat(context.format())
    surface.create()
    self.assertTrue(context.makeCurrent(surface))
    one = QOpenGLFunctions(context).d_ptr
    other = type(one)(one)
    self.assertOwn(one, other)
    self.assertTrue(QOpenGLFunctions.isInitialized(other))
    self.assertFalse(QOpenGLFunctions.isInitialized(None))
    #  They begin with these three, in this order.
    wanted = [context.getProcAddress(name) for name in (
        'glBindTexture', 'glBlendFunc', 'glClear')]
    self.assertNotIn(None, wanted)
    self.assertEqual([*(ctypes.c_void_p * 3).from_address(
        other.uglySide.getAddress())], wanted)
    #  With those that OpenGL ES 3 brought behind the 144 plain ones it is of
    #  another class. C++ gives it as the plain one as well, and Qt casts it.
    #  The cute object of before stands at the same place, so it goes first.
    del one, other
    gc.collect()
    kind = QOpenGLExtraFunctionsPrivate
    one = kind._cuteAt(
        context.extraFunctions().d_ptr.uglySide.getAddress())
    other = kind(one)
    self.assertIs(type(other), kind)
    self.assertOwn(one, other)
    held = (ctypes.c_void_p * 145).from_address(other.uglySide.getAddress())
    self.assertEqual([*held[:3], held[144]], [
        *wanted, context.getProcAddress('glReadBuffer')])
    context.doneCurrent()
