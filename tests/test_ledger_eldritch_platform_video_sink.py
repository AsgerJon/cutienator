"""
TestLedgerEldritchPlatformVideoSink tests what was written by hand on
2026-12-15 so that a program reaches what Qt has behind a QVideoSink: the
eldritch class QPlatformVideoSink of QtMultimedia and 'platformVideoSink' of
QVideoSink. And two faults found with it: a QRhi handed to a QVideoSink was
never removed, and 'deleteLater' on an object Qt goes on using, as this one,
ended the program. Real sinks and real frames, with no display.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import json
import os
import re
import sys
import threading
from typing import TYPE_CHECKING

from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

from cutienator.cute import EldritchError
from cutienator.QtCore import QCoreApplication, QEvent, QObject, QRect
from cutienator.QtCore import QSize, Qt
from cutienator.QtGui import QColor, QGuiApplication, QImage, QRhi
from cutienator.QtMultimedia import QPlatformVideoSink, QVideoFrame
from cutienator.QtMultimedia import QVideoSink

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List


def _app() -> Any:
  """Gives the QApplication of the tests, made once."""
  from cutienator.QtWidgets import QApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QApplication(sys.argv[:1])
  return found


class TestLedgerEldritchPlatformVideoSink(BaseTest):
  """A program reaches what Qt has behind a QVideoSink."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application."""
    cls.app = _app()

  def setUp(self) -> None:
    """A QVideoSink, and what Qt has behind it."""
    self.sink = QVideoSink()
    self.platform = self.sink.platformVideoSink()
    if self.platform is None:  # pragma: no cover
      self.skipTest('Qt found no plugin for video')
    self.gone = []

  def tearDown(self) -> None:
    """The sink goes."""
    self.sink = None
    self.platform = None
    self._settle()

  @staticmethod
  def _settle() -> None:
    """Has Python and Qt remove what nothing needs any more."""
    for _ in range(3):
      gc.collect()
      QCoreApplication.sendPostedEvents(
          None, QEvent.Type.DeferredDelete)
      QCoreApplication.processEvents()

  def _createRhi(self, name: str) -> QRhi:
    """A QRhi that draws nothing and notes its name as it is removed."""
    rhi = QRhi.create(QRhi.Implementation.Null, None)
    gone = self.gone
    rhi.addCleanupCallback(lambda _: gone.append(name))
    return rhi

  @staticmethod
  def _createFrame(width: int = 8, height: int = 6) -> QVideoFrame:
    """A red frame."""
    image = QImage(width, height, QImage.Format.Format_RGB32)
    image.fill(QColor(200, 10, 20))
    return QVideoFrame(image)

  def _listen(self) -> List[Any]:
    """Gives the list every signal of the sink is noted in."""
    out = []
    self.sink.videoSizeChanged.connect(lambda: out.append('size'))
    self.sink.videoFrameChanged.connect(
        lambda frame: out.append(('frame', frame.width())))
    self.sink.subtitleTextChanged.connect(
        lambda text: out.append(('text', text)))
    self.platform.rhiChanged.connect(lambda: out.append('rhi'))
    return out

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The class  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_class_is_eldritch(self) -> None:
    """Qt hands one out, and a program cannot make one."""
    self.assertTrue(QPlatformVideoSink.isEldritch())
    self.assertTrue(issubclass(QPlatformVideoSink, QObject))
    for args in ((), (self.sink,)):
      with self.assertRaises(EldritchError):
        QPlatformVideoSink(*args)

  def test_each_ritual_is_called(self) -> None:
    """Each ritual of the new ritual file is in its sigil file, and the
    class file names it once."""
    import cutienator
    root = os.path.dirname(cutienator.__file__)
    stem = os.path.join(root, 'occult', 'rituals', 'QtMultimediaRituals',
                        'q_platform_video_sink')
    with open('%s.cpp' % stem) as file:
      rituals = re.findall(r'\b(ritual_cute_\w+)\(', file.read())
    with open('%s.json' % stem) as file:
      self.assertEqual(sorted(json.load(file)['sigils']), sorted(rituals))
    self.assertEqual(len(rituals), 17)
    path = os.path.join(root, 'QtMultimedia', '_q_platform_video_sink.py')
    with open(path) as file:
      text = file.read()
    for name in rituals:
      with self.subTest(name=name):
        self.assertEqual(text.count("'%s'" % name), 1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Which object it is # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_sink_gives_the_same_object(self) -> None:
    """One cute object stands for it, and it knows its sink."""
    self.assertIsInstance(self.platform, QPlatformVideoSink)
    self.assertIs(self.sink.platformVideoSink(), self.platform)
    self.assertIs(self.platform.videoSink(), self.sink)
    self.assertIs(self.platform.parent(), self.sink)
    self.assertIsNot(QVideoSink().platformVideoSink(), self.platform)

  def test_a_child_of_the_sink_is_of_the_class(self) -> None:
    """'children' asked first gives the same object, of the same class."""
    sink = QVideoSink()
    child, = sink.children()
    self.assertIsInstance(child, QPlatformVideoSink)
    self.assertIs(sink.platformVideoSink(), child)

  def test_in_one_line(self) -> None:
    """A sink nothing else holds lives for as long as the line runs."""
    size = QVideoSink().platformVideoSink().nativeSize()
    self.assertFalse(size.isValid())
    behind = QVideoSink().platformVideoSink().videoSink()
    self.assertIsInstance(behind, QVideoSink)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Frames, sizes and subtitles  # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_there_is_nothing_at_first(self) -> None:
    """No size, no frame and no text."""
    self.assertFalse(self.platform.nativeSize().isValid())
    self.assertFalse(self.platform.currentVideoFrame().isValid())
    self.assertEqual(self.platform.subtitleText(), '')

  def test_a_size_is_that_of_the_sink(self) -> None:
    """A size set here is the sink's, which tells of it once."""
    told = self._listen()
    self.platform.setNativeSize(QSize(1920, 1080))
    self.platform.setNativeSize(QSize(1920, 1080))
    self.assertEqual(told, ['size'])
    self.assertEqual(self.sink.videoSize(), QSize(1920, 1080))
    self.assertEqual(self.platform.nativeSize(), QSize(1920, 1080))

  def test_a_frame_is_that_of_the_sink(self) -> None:
    """A frame set here is the sink's, which tells of it once, after its
    size; the one set on the sink is given here."""
    told = self._listen()
    frame = self._createFrame()
    self.platform.setVideoFrame(frame)
    self.platform.setVideoFrame(frame)
    self.assertEqual(told, ['size', ('frame', 8)])
    self.assertTrue(self.sink.videoFrame() == frame)
    self.assertEqual(self.platform.nativeSize(), QSize(8, 6))
    other = self._createFrame(10, 10)
    self.sink.setVideoFrame(other)
    self.assertTrue(self.platform.currentVideoFrame() == other)

  def test_an_empty_frame_is_taken(self) -> None:
    """A QVideoFrame of nothing takes the picture away."""
    self.platform.setVideoFrame(self._createFrame())
    self.platform.setVideoFrame(QVideoFrame())
    self.assertFalse(self.sink.videoFrame().isValid())
    self.assertFalse(self.platform.nativeSize().isValid())

  def test_a_subtitle_is_that_of_the_sink(self) -> None:
    """A text set here is the sink's, which tells of it once, and the
    next frame carries it."""
    told = self._listen()
    self.platform.setSubtitleText('Godmorgen')
    self.platform.setSubtitleText('Godmorgen')
    self.assertEqual(told, [('text', 'Godmorgen')])
    self.assertEqual(self.sink.subtitleText(), 'Godmorgen')
    self.assertEqual(self.platform.subtitleText(), 'Godmorgen')
    self.platform.setVideoFrame(self._createFrame())
    self.assertEqual(self.sink.videoFrame().subtitleText(), 'Godmorgen')

  def test_frames_of_another_thread(self) -> None:
    """A thread of Python sets frames, and each reaches a function of a
    QObject in the thread of that."""
    class Getter(QObject):
      """Notes each frame and whether it came in the main thread."""

      def take(self, frame: QVideoFrame) -> None:
        """Notes one."""
        main = threading.current_thread() is threading.main_thread()
        seen.append((frame.width(), main))

    seen = []
    getter = Getter()
    self.sink.videoFrameChanged.connect(getter.take)
    frames = [self._createFrame(8 + n, 4) for n in range(20)]

    def run() -> None:
      """Sets them all."""
      for frame in frames:
        self.platform.setVideoFrame(frame)

    thread = threading.Thread(target=run)
    thread.start()
    thread.join()
    self._settle()
    self.assertEqual(seen, [(8 + n, True) for n in range(20)])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The rendering layer  # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_new_rhi_is_told_of(self) -> None:
    """'rhiChanged' comes for a new QRhi alone, also by the sink; one set
    here alone is not that of the sink."""
    told = self._listen()
    rhi = self._createRhi('a')
    self.platform.setRhi(rhi)
    self.platform.setRhi(rhi)
    self.assertEqual(told, ['rhi'])
    self.assertIsNone(self.sink.rhi())
    self.platform.setRhi(None)
    self.sink.setRhi(rhi)
    self.assertEqual(told, ['rhi'] * 3)
    self.assertIs(self.sink.rhi(), rhi)

  def test_the_signal_is_emitted(self) -> None:
    """A program emits 'rhiChanged' as any signal."""
    told = self._listen()
    self.platform.rhiChanged.emit()
    self.assertEqual(told, ['rhi'])

  def test_a_rhi_lives_as_long_as_it_is_read(self) -> None:
    """A QRhi the program holds no more lives until another is set, and
    is removed then, with no cute object held for it."""
    self.platform = None
    self.sink.platformVideoSink().setRhi(self._createRhi('a'))
    self._settle()
    self.assertEqual(self.gone, [])
    self.sink.setVideoFrame(self._createFrame())
    self.sink.platformVideoSink().setRhi(self._createRhi('b'))
    self._settle()
    self.assertEqual(self.gone, ['a'])
    self.sink.platformVideoSink().setRhi(None)
    self._settle()
    self.assertEqual(self.gone, ['a', 'b'])

  def test_a_rhi_of_a_sink_is_removed(self) -> None:
    """The same by 'QVideoSink.setRhi': it stayed in memory for good. The
    last one goes with the sink."""
    self.sink.setRhi(self._createRhi('a'))
    self._settle()
    self.assertEqual(self.gone, [])
    self.sink.setRhi(self._createRhi('b'))
    self._settle()
    self.assertEqual(self.gone, ['a'])
    self.sink = None
    self.platform = None
    self._settle()
    self.assertEqual(self.gone, ['a', 'b'])

  def test_a_rhi_of_a_sink_its_parent_holds(self) -> None:
    """A sink the program let go of, and its parent holds, goes on reading
    its QRhi, which goes with them."""
    for later in (False, True):
      with self.subTest(later=later):
        del self.gone[:]
        parent = QObject()
        sink = QVideoSink() if later else QVideoSink(parent)
        if later:
          sink.setParent(parent)
        sink.setRhi(self._createRhi('a'))
        del sink
        self._settle()
        self.assertEqual(self.gone, [])
        self.assertIsNotNone(parent.children()[0].rhi())
        parent.deleteLater()
        self._settle()
        #  The next object kept lets go of those Qt has removed.
        self.platform.setRhi(None)
        self._settle()
        self.assertEqual(self.gone, ['a'])

  def test_a_rhi_of_a_sink_of_qt(self) -> None:
    """The QVideoSink of a QVideoWidget, which Qt made, holds its QRhi
    though the program holds no cute object of it."""
    from cutienator.QtMultimediaWidgets import QVideoWidget
    widget = QVideoWidget()
    widget.videoSink().setRhi(self._createRhi('a'))
    self._settle()
    self.assertEqual(self.gone, [])
    self.assertIsNotNone(widget.videoSink().rhi())
    widget.videoSink().setRhi(None)
    self._settle()
    self.assertEqual(self.gone, ['a'])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  What draws into a window # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_settings_of_a_window_are_taken(self) -> None:
    """Each is handed to Qt, the plugin of which may do nothing."""
    keep = Qt.AspectRatioMode.KeepAspectRatio
    for name, value in (
        ('setWinId', 0), ('setDisplayRect', QRect(0, 0, 10, 10)),
        ('setFullScreen', False), ('setAspectRatioMode', keep),
        ('setBrightness', 0.5), ('setContrast', 1), ('setHue', -1.0),
        ('setSaturation', 0.0)):
      with self.subTest(name=name):
        self.assertIsNone(getattr(self.platform, name)(value))

  def test_a_wrong_argument_is_refused(self) -> None:
    """None and others are refused before C++ is reached, and a number no
    window has."""
    for name, value in (
        ('setNativeSize', None), ('setVideoFrame', None),
        ('setSubtitleText', None), ('setRhi', 'a rhi'), ('setWinId', None),
        ('setDisplayRect', None), ('setFullScreen', None),
        ('setAspectRatioMode', None), ('setBrightness', None),
        ('setContrast', None), ('setHue', None), ('setSaturation', None)):
      with self.subTest(name=name):
        with self.assertRaises(DispatchException):
          getattr(self.platform, name)(value)
    for number in (-1, 2 ** 64):
      with self.subTest(number=number):
        with self.assertRaises(OverflowError):
          self.platform.setWinId(number)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  When it goes # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_it_goes_with_the_sink(self) -> None:
    """Every use raises once Qt removed the sink, whether the program
    asked for it or let go of the sink."""
    for asked in (True, False):
      with self.subTest(asked=asked):
        sink = QVideoSink()
        platform = sink.platformVideoSink()
        if asked:
          sink.deleteLater()
        else:
          del sink
        self._settle()
        with self.assertRaises(RuntimeError):
          platform.nativeSize()

  def test_a_program_does_not_remove_what_qt_uses(self) -> None:
    """'deleteLater' is refused on it, and on the others of its sort: the
    program ended as Qt next used the object."""
    from cutienator.QtWidgets import QGraphicsOpacityEffect, QWidget
    widget = QWidget()
    effect = QGraphicsOpacityEffect()
    widget.setGraphicsEffect(effect)
    found = [self.platform, effect.source(),
             QGuiApplication.platformNativeInterface()]
    cursor = QGuiApplication.primaryScreen().handle().cursor()
    if cursor is not None:
      found.append(cursor)
    for each in found:
      with self.subTest(name=type(each).__name__):
        with self.assertRaises(RuntimeError) as caught:
          each.deleteLater()
        self.assertIn(each.__removed_with__, str(caught.exception))
    self._settle()
    self.assertIs(self.sink.platformVideoSink(), self.platform)
    self.assertIs(effect.source(), found[1])

  def test_any_other_object_is_removed_as_before(self) -> None:
    """A QObject of a program, and the sink itself, take it."""
    for each in (QObject(), QVideoSink()):
      with self.subTest(name=type(each).__name__):
        self.assertIsNone(each.__removed_with__)
        each.deleteLater()
        self._settle()
        with self.assertRaises(RuntimeError):
          each.parent()
