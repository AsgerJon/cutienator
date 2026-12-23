"""
The ledger's P217: what ended a program at the end of an object. An object of
OpenGL Qt or Python removes with no context current, or after its own is
gone; the timers of a QOpenGLTimeMonitor and the attachments of a
QOpenGLFramebufferObject counted past their ends; a device said to be open
with nothing under it, or handed a number for memory; and a
QRestAccessManager whose QNetworkAccessManager is gone. OpenGL needs a
display: what needs a context is skipped where there is none, and was tried
with a stand-in for EGL and OpenGL as well.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import array
import ctypes
import gc
import os
import tempfile
import unittest
from typing import TYPE_CHECKING
from unittest import mock

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator import QtGui, QtOpenGL  # NOQA
from cutienator.occult import Rituals  # NOQA
from cutienator.QtCore import QBuffer, QCoreApplication, QDataStream  # NOQA
from cutienator.QtCore import QEvent, QFile, QIODevice, QObject  # NOQA
from cutienator.QtCore import QProcess, QSaveFile, QTemporaryFile  # NOQA
from cutienator.QtCore import QThread, QUrl  # NOQA
from cutienator.QtGui import QGuiApplication, QImage  # NOQA
from cutienator.QtGui import QOpenGLContext, QOpenGLExtraFunctions  # NOQA
from cutienator.QtNetwork import QHostAddress, QLocalSocket  # NOQA
from cutienator.QtNetwork import QNetworkAccessManager  # NOQA
from cutienator.QtNetwork import QNetworkRequest, QRestAccessManager  # NOQA
from cutienator.QtNetwork import QSslSocket, QTcpSocket, QUdpSocket  # NOQA
from cutienator.QtOpenGL import QOpenGLFramebufferObject  # NOQA
from cutienator.QtOpenGL import QOpenGLTexture, QOpenGLTimeMonitor  # NOQA
from cutienator.QtOpenGL import QOpenGLTimerQuery  # NOQA
from cutienator.QtOpenGL import QOpenGLVertexArrayObject  # NOQA

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List, Optional

MODE = QIODevice.OpenModeFlag
#  The two classes whose destructor asks a context, with no look.
TIMERS = QOpenGLTimerQuery, QOpenGLTimeMonitor
#  What a removal finds: which context is current, that of the object or
#  another one, and whether that of the object is gone.
STATES = 'own', 'none', 'other', 'own gone', 'own gone, other'


def remove(held: QObject) -> None:
  """Has Qt remove a QObject now, by 'deleteLater'."""
  held.deleteLater()
  QCoreApplication.sendPostedEvents(held, QEvent.Type.DeferredDelete.value)


class _Tests(unittest.TestCase):
  """What the tests below share."""

  @classmethod
  def setUpClass(cls) -> None:
    """Qt's classes of a graphical program need an application."""
    cls.app = QGuiApplication.instance() or QGuiApplication(['p217'])

  def _refused(self, error: type, said: str, call: Any, *args: Any) -> None:
    """The call raises the error, whose words hold 'said'."""
    with self.assertRaises(error) as caught:
      call(*args)
    self.assertIn(said, str(caught.exception))


class TestTimersNeverMade(_Tests):
  """Timers whose 'create' never ran, with no context at all."""

  def test_removed(self) -> None:
    """By 'deleteLater', by the parent, and as the program lets go: a
    QOpenGLTimerQuery ended the program each time."""
    for cls in TIMERS:
      with self.subTest(cls=cls.__name__):
        told = []  # type: List[str]
        alone, parent = cls(), QObject()
        child = cls(parent)
        inner = QObject(child)
        for each in (alone, child, inner):
          each.destroyed.connect(lambda *_: told.append('gone'))
        remove(alone)
        remove(parent)
        self.assertEqual(told, ['gone'] * 3)
        for each in (alone, child, inner):
          self._refused(RuntimeError, 'removed', each.objectName)
        let_go = cls()
        del let_go
        gc.collect()
        QCoreApplication.sendPostedEvents(
            None, QEvent.Type.DeferredDelete.value)

  def test_nothing_comes_after(self) -> None:
    """The events and the timers of one that is gone are gone with it, and
    no function of its class is called as it goes."""
    seen = []  # type: List[str]

    class Own(QOpenGLTimerQuery):
      """Notes what Qt calls."""

      def childEvent(self, event: QEvent) -> None:
        """A child came or went."""
        seen.append('childEvent')

      def timerEvent(self, event: QEvent) -> None:
        """A timer ran out."""
        seen.append('timerEvent')

      def customEvent(self, event: QEvent) -> None:
        """An event of a program."""
        seen.append('customEvent')

    parent = QObject()
    query = Own(parent)
    query.startTimer(0)
    QCoreApplication.postEvent(query, QEvent(QEvent.Type.User))
    remove(parent)
    for _ in range(3):
      QCoreApplication.processEvents()
    self.assertEqual(seen, [])

  def test_in_another_thread(self) -> None:
    """One made and removed in a thread of its own."""
    ended = []  # type: List[bool]

    class Worker(QThread):
      """Makes the timers and has Qt remove them."""

      def run(self) -> None:
        """Runs in the thread."""
        for cls in TIMERS:
          made = cls()
          made.startTimer(1000)
          remove(made)
          ended.append(made.uglySide.isGone())

    worker = Worker()
    worker.start()
    self.assertTrue(worker.wait(20000))
    self.assertEqual(ended, [True, True])


class TestEndsWithoutOpenGL(_Tests):
  """What is refused whether or not there is a context."""

  def test_a_binder_of_nothing(self) -> None:
    """'Binder(None)' ended the program: Qt asks the object at once."""
    with self.assertRaises(TypeError):
      QOpenGLVertexArrayObject.Binder(None)

  def test_a_binder_outlives_what_it_binds(self) -> None:
    """The end of a Binder releases a QOpenGLVertexArrayObject that is
    gone."""
    parent = QObject()
    binder = QOpenGLVertexArrayObject.Binder(
        QOpenGLVertexArrayObject(parent))
    remove(parent)
    self._refused(RuntimeError, 'removed', binder.release)
    del binder
    gc.collect()
    with QOpenGLVertexArrayObject.Binder(QOpenGLVertexArrayObject()) as one:
      one.release()

  def test_the_timers_a_monitor_asks_for(self) -> None:
    """'create' makes lists as long as 'sampleCount' before it looks for
    anything else."""
    monitor = QOpenGLTimeMonitor()
    monitor.setSampleCount(2 ** 31 - 1)
    with mock.patch.object(
        QOpenGLTimeMonitor, '_roomFor', side_effect=MemoryError) as asked:
      with self.assertRaises(MemoryError):
        monitor.create()
    self.assertEqual(asked.call_args[0][0], 2 ** 31 - 1)

  def test_a_monitor_is_asked_past_its_class(self) -> None:
    """What Qt counts by is asked of Qt, whatever a class of a program says
    of itself."""

    class Own(QOpenGLTimeMonitor):
      """Says that it is made, and has few timers."""

      def sampleCount(self) -> int:
        """Not what Qt has."""
        return 2

      def isCreated(self) -> bool:
        """Not so."""
        return True

    monitor = Own()
    monitor.setSampleCount(9)
    with mock.patch.object(QOpenGLTimeMonitor, '_roomFor') as asked:
      self.assertFalse(monitor.create())
    self.assertEqual(asked.call_args[0][0], 9)
    for call in (monitor.waitForSamples, monitor.waitForIntervals):
      self._refused(RuntimeError, 'is not created', call)

  def test_a_block_whose_object_is_gone(self) -> None:
    """The end of a 'with' block says that it released nothing."""
    bound = QOpenGLVertexArrayObject()
    with self.assertRaises(RuntimeError) as caught:
      with QOpenGLVertexArrayObject.Binder(bound) as binder:
        remove(bound)
    self.assertIn('Qt has removed', str(caught.exception))
    self._refused(RuntimeError, 'Qt has removed', binder.release)

  def test_a_function_the_context_has_not(self) -> None:
    """A QOpenGLFunctions calls through nothing where the context has not
    the function: it is looked for once, and refused by its name."""
    functions = QOpenGLExtraFunctions()
    ugly = functions.uglySide
    ritual = 'ritual_ZN21QOpenGLExtraFunctions14glBlendBarrierEv'
    self._refused(RuntimeError, "'QOpenGLExtraFunctions.glBlendBarrier'",
                  ugly._needFunction, ritual)
    with mock.patch.object(Rituals, 'callFrom', return_value=True) as asked:
      ugly._needFunction(ritual)
      ugly._needFunction(ritual)
    asked.assert_called_once_with(
        'QtGui', 'ritual_cute_gl_has_function', b'glBlendBarrier')


class TestEndsOfOpenGL(_Tests):
  """The ends of what OpenGL has something for, where this machine has
  OpenGL."""

  @classmethod
  def setUpClass(cls) -> None:
    """A surface that is never shown."""
    super().setUpClass()
    kind = QtGui.QSurfaceFormat
    cls.wanted = kind()
    cls.wanted.setRenderableType(kind.RenderableType.OpenGL)
    cls.wanted.setVersion(3, 3)
    cls.wanted.setProfile(kind.OpenGLContextProfile.CoreProfile)
    context = QOpenGLContext()
    context.setFormat(cls.wanted)
    if not context.create():
      raise unittest.SkipTest('no OpenGL here')
    if context.isOpenGLES() or (
        context.format().majorVersion(),
        context.format().minorVersion()) < (3, 3):
      raise unittest.SkipTest('an older OpenGL here')
    cls.surface = QtGui.QOffscreenSurface()
    cls.surface.setFormat(context.format())
    cls.surface.create()

  @classmethod
  def tearDownClass(cls) -> None:
    """The surface goes."""
    cls.surface = None

  def setUp(self) -> None:
    """Every test begins with a context of its own, and another one."""
    self.contexts = []  # type: List[QOpenGLContext]
    self.other, self.own = self._context(), self._context()

  def tearDown(self) -> None:
    """No context stays."""
    for context in self.contexts:
      if not context.uglySide.isGone():
        self._end(context)

  def _context(self) -> QOpenGLContext:
    """A new context that shares nothing, current from here on."""
    context = QOpenGLContext()
    context.setFormat(self.wanted)
    self.assertTrue(context.create())
    self.assertTrue(context.makeCurrent(self.surface))
    self.contexts.append(context)
    return context

  @staticmethod
  def _end(context: QOpenGLContext) -> None:
    """Has Qt remove a context."""
    if QOpenGLContext.currentContext() is context:
      context.doneCurrent()
    remove(context)

  def _reach(self, state: str) -> Optional[QOpenGLContext]:
    """Brings the two contexts into one of 'STATES', and gives the one
    current then."""
    if 'gone' in state:
      self._end(self.own)
    if 'other' in state:
      self.assertTrue(self.other.makeCurrent(self.surface))
      return self.other
    if state == 'own':
      return self.own
    if state == 'none':
      self.own.doneCurrent()
    return None

  def test_timers(self) -> None:
    """A timer goes in each state of the contexts, made or not, and leaves
    the current one current."""
    for state in STATES:
      for cls in TIMERS:
        for made in (True, False):
          with self.subTest(state=state, made=made, cls=cls.__name__):
            self.other, self.own = self._context(), self._context()
            timer = cls()
            if made:
              self.assertTrue(timer.create())
            current = self._reach(state)
            remove(timer)
            self.assertTrue(timer.uglySide.isGone())
            self.assertIs(QOpenGLContext.currentContext(), current)

  def test_timers_go_with_their_context(self) -> None:
    """The queries of a context that goes are gone, whichever is current,
    and 'isCreated' says so; they are made anew in another one."""
    for current in (self.own, self.other):
      with self.subTest(own=current is self.own):
        self.own = self._context()
        timers = [cls() for cls in TIMERS]
        for timer in timers:
          self.assertTrue(timer.create())
        if current is self.other:
          self.other.makeCurrent(self.surface)
        self._end(self.own)
        self.assertEqual([each.isCreated() for each in timers],
                         [False, False])
        self.assertTrue(self.other.makeCurrent(self.surface))
        self._refused(RuntimeError, "'create'", timers[0].begin)
        self._refused(RuntimeError, "'create'", timers[1].recordSample)
        for timer in timers:
          self.assertTrue(timer.create())
        timers[0].begin()
        self.assertEqual(timers[1].recordSample(), 0)

  def test_a_texture(self) -> None:
    """A QOpenGLTexture goes in each state of the contexts. One made of a
    QImage was of no context for the look before its calls as well."""
    image = QImage(4, 4, QImage.Format.Format_RGBA8888)
    image.fill(0)
    for state in STATES:
      for source in (QOpenGLTexture.Target.Target2D, image):
        with self.subTest(state=state, image=source is image):
          self.other, self.own = self._context(), self._context()
          texture = QOpenGLTexture(source)
          if source is not image:
            self.assertTrue(texture.create())
          self.assertTrue(texture.isCreated())
          current = self._reach(state)
          if state == 'own gone, other':
            self._refused(RuntimeError, 'is gone', texture.bind)
          del texture
          gc.collect()
          self.assertIs(QOpenGLContext.currentContext(), current)

  def test_a_texture_is_removed(self) -> None:
    """Where OpenGL can be called the destructor runs, once."""
    seen = []  # type: List[str]
    run = Rituals.callFrom

    def note(part: str, ritual: str, *args: Any) -> Any:
      """Notes the rituals of a destructor of QOpenGLTexture."""
      if ritual == 'ritual_ZN14QOpenGLTextureD1Ev':
        seen.append(ritual)
      return run(part, ritual, *args)

    with mock.patch.object(Rituals, 'callFrom', new=note):
      for gone, count in ((False, 1), (True, 1)):
        texture = QOpenGLTexture(QOpenGLTexture.Target.Target2D)
        self.assertTrue(texture.create())
        if gone:
          self._reach('own gone, other')
        del texture
        gc.collect()
        self.assertEqual(len(seen), count)

  def test_a_binder(self) -> None:
    """A Binder goes in each state of the contexts, and after the object it
    binds."""
    for state in STATES:
      with self.subTest(state=state):
        self.other, self.own = self._context(), self._context()
        bound = QOpenGLVertexArrayObject()
        binder = QOpenGLVertexArrayObject.Binder(bound)
        self.assertTrue(bound.isCreated())
        self._reach(state)
        del binder
        gc.collect()
    self.assertTrue(self.other.makeCurrent(self.surface))
    bound = QOpenGLVertexArrayObject()
    binder = QOpenGLVertexArrayObject.Binder(bound)
    remove(bound)
    del binder
    gc.collect()

  def test_a_block_of_a_binder(self) -> None:
    """A 'with' block that ends where nothing can be released raises, and
    ended the program. An exception of the block goes on alone."""
    for state in ('none', 'own gone', 'own gone, other'):
      for error in (None, KeyError('mine')):
        with self.subTest(state=state, error=error):
          self.other, self.own = self._context(), self._context()
          said = 'is gone' if state == 'own gone, other' else 'is current'
          with self.assertRaises((RuntimeError, KeyError)) as caught:
            with QOpenGLVertexArrayObject.Binder(
                QOpenGLVertexArrayObject()) as binder:
              self._reach(state)
              if error is not None:
                raise error
          if error is None:
            self.assertIn(said, str(caught.exception))
          else:
            self.assertIs(caught.exception, error)
            self.assertIsNone(error.__context__)
          self._refused(RuntimeError, "'with' block ended", binder.release)
    self.assertTrue(self.other.makeCurrent(self.surface))
    with QOpenGLVertexArrayObject.Binder(QOpenGLVertexArrayObject()):
      pass

  def test_the_samples_of_a_monitor(self) -> None:
    """'recordSample' has as many timers as 'create' made, and
    'isResultAvailable' asks for the last sample: neither goes past the
    list, on either side."""
    monitor = QOpenGLTimeMonitor()
    monitor.setSampleCount(3)
    self.assertTrue(monitor.create())
    for _ in range(2):
      self._refused(RuntimeError, 'recordSample', monitor.isResultAvailable)
      self.assertEqual([monitor.recordSample() for _ in range(3)], [0, 1, 2])
      monitor.isResultAvailable()
      self._refused(RuntimeError, "'reset'", monitor.recordSample)
      self.assertEqual(len(monitor.waitForSamples()), 3)
      self.assertEqual(len(monitor.waitForIntervals()), 2)
      monitor.reset()
    monitor.setSampleCount(9)
    for place in range(3):
      self.assertEqual(monitor.recordSample(), place)
    self._refused(RuntimeError, "'reset'", monitor.recordSample)

  def test_a_monitor_made_anew(self) -> None:
    """New timers have no samples. Qt went on from the last one of those
    before, and wrote as many results into the shorter list."""
    monitor = QOpenGLTimeMonitor()
    monitor.setSampleCount(200)
    self.assertTrue(monitor.create())
    for _ in range(200):
      monitor.recordSample()
    monitor.setSampleCount(2)
    self.assertTrue(monitor.create())
    self.assertEqual(len(monitor.waitForSamples()), 2)
    self.assertEqual(monitor.recordSample(), 0)
    self.assertTrue(monitor.create())
    self.assertEqual(monitor.recordSample(), 1)
    monitor.destroy()
    self.assertTrue(monitor.create())
    self.assertEqual(monitor.recordSample(), 0)

  def test_the_attachments_of_a_framebuffer(self) -> None:
    """An index below 0 read before the list; one past it Qt answers."""
    framebuffer = QOpenGLFramebufferObject(4, 4)
    for index in (-1, -2 ** 31):
      self._refused(IndexError, 'counted from 0', framebuffer.takeTexture,
                    index)
      self._refused(IndexError, 'counted from 0', framebuffer.toImage, True,
                    index)
    self.assertEqual(framebuffer.takeTexture(1), 0)
    self.assertTrue(framebuffer.toImage(True, 1).isNull())
    self.assertEqual(framebuffer.toImage(True, 0).width(), 4)
    self.assertNotEqual(framebuffer.takeTexture(0), 0)

  def test_functions_of_the_context(self) -> None:
    """A function is looked for again after 'initializeOpenGLFunctions',
    and one the context has runs."""
    given = self.own.extraFunctions()
    given.glFlush()
    own = QOpenGLExtraFunctions()
    own.initializeOpenGLFunctions()
    own.glFlush()
    run, there = Rituals.callFrom, [True]

    def answer(part: str, ritual: str, *args: Any) -> Any:
      """Says for each function what 'there' says."""
      if ritual == 'ritual_cute_gl_has_function':
        return there[0]
      return run(part, ritual, *args)

    with mock.patch.object(Rituals, 'callFrom', new=answer):
      there[0] = False
      own.glFlush()
      own.initializeOpenGLFunctions()
      self._refused(RuntimeError, "'QOpenGLFunctions.glFlush'", own.glFlush)


class TestDevices(_Tests):
  """Devices with nothing under them, and memory a number stands for."""

  def _files(self, folder: str) -> list:
    """The three classes of a file, each closed."""
    path = os.path.join(folder, 'a')
    with open(path, 'wb') as made:
      made.write(b'abc')
    return [QFile(path), QSaveFile(path), QTemporaryFile()]

  def test_a_file_opened_past_its_class(self) -> None:
    """'QIODevice.open' and 'setOpenMode' say that a closed file is open,
    and 'close' ended the program then."""
    with tempfile.TemporaryDirectory() as folder:
      for file in self._files(folder):
        with self.subTest(cls=type(file).__name__):
          for call in (lambda: QIODevice.open(file, MODE.ReadWrite),
                       lambda: file.setOpenMode(MODE.ReadWrite)):
            self._refused(ValueError, "'open'", call)
            self.assertFalse(file.isOpen())
          file.setOpenMode(MODE.NotOpen)
          self.assertFalse(file.isOpen())

  def test_an_open_file(self) -> None:
    """The mode of an open file can be set, and a class of a program opens
    a file by the 'open' it is built on."""

    class Text(QFile):
      """Always opens as text."""

      def open(self, mode: QIODevice.OpenMode) -> bool:
        """As QFile does."""
        return super().open(mode | MODE.Text)

    with tempfile.TemporaryDirectory() as folder:
      path = os.path.join(folder, 'a')
      with open(path, 'wb') as made:
        made.write(b'a\r\nb')
      file = Text(path)
      self.assertTrue(file.open(MODE.ReadOnly))
      self.assertEqual(bytes(file.read(2)), b'a\n')
      file.setOpenMode(MODE.ReadOnly)
      self.assertFalse(file.isTextModeEnabled())
      self.assertEqual(bytes(file.readAll()), b'b')
      file.close()

  def test_other_devices(self) -> None:
    """The other devices look for themselves, and can be said to be open."""
    for cls in (QBuffer, QProcess, QTcpSocket, QUdpSocket, QLocalSocket):
      with self.subTest(cls=cls.__name__):
        device = cls()
        self.assertTrue(QIODevice.open(device, MODE.ReadWrite))
        device.setOpenMode(MODE.ReadOnly)
        self.assertTrue(device.isOpen())
        self.assertEqual(bytes(device.read(3)), b'')
        device.close()

  def test_an_ssl_socket(self) -> None:
    """A QSslSocket that never connected has no socket under it: every
    'read' and 'write' ended the program after 'open'."""
    socket = QSslSocket()
    #  One of the program's own is none Qt would read from.
    QTcpSocket(socket)
    for call in (lambda: socket.open(MODE.ReadWrite),
                 lambda: QIODevice.open(socket, MODE.ReadWrite),
                 lambda: socket.setOpenMode(MODE.ReadOnly)):
      self._refused(ValueError, 'connectToHost', call)
      self.assertFalse(socket.isOpen())
    self._refused(ValueError, 'setSocketDescriptor',
                  socket.startServerEncryption)
    self.assertEqual(socket.mode(), QSslSocket.SslMode.UnencryptedMode)
    socket.startClientEncryption()
    self.assertTrue(
        socket.bind(QHostAddress(QHostAddress.SpecialAddress.LocalHost)))
    self.assertTrue(socket.isOpen())
    socket.close()
    self.assertTrue(socket.open(MODE.ReadWrite))
    self.assertEqual(bytes(socket.read(3)), b'')
    self.assertEqual(socket.write(b'abc'), -1)
    socket.abort()

  def test_a_number_for_memory(self) -> None:
    """A number was taken for the address Qt writes at, whatever it was."""
    memory = ctypes.create_string_buffer(8)
    buffer = QBuffer()
    buffer.setData(b'abcdef\n')
    self.assertTrue(buffer.open(MODE.ReadOnly))
    stream = QDataStream(buffer)
    names = 'read readLine peek readData readLineData'.split()
    for number in (ctypes.addressof(memory), 1, 0, -1):
      with self.subTest(number=number):
        for name in names:
          for count in (4, 0):
            self._refused(TypeError, 'bytearray', getattr(buffer, name),
                          number, count)
        self._refused(TypeError, 'bytearray', buffer.getChar, number)
        self._refused(TypeError, 'bytearray', stream.readRawData, number, 4)
        self._refused(TypeError, 'bytearray', QUdpSocket().readDatagram,
                      number, 4)
    self.assertEqual(memory.raw, bytes(8))
    self.assertEqual(buffer.pos(), 0)
    self.assertEqual(buffer.read(memory, 3), 3)
    self.assertEqual(memory.raw[:4], b'abc\0')
    into = array.array('B', [0, 0])
    self.assertEqual(stream.readRawData(into, 2), 2)
    self.assertEqual(into.tobytes(), b'de')
    self.assertTrue(buffer.getChar(None))

  def test_the_same_in_each_class(self) -> None:
    """The 'readData' and 'readLineData' of each class of a device."""
    from cutienator.QtBluetooth import QBluetoothSocket
    from cutienator.QtSerialPort import QSerialPort
    with tempfile.TemporaryFile() as opened:
      file = QFile()
      self.assertTrue(file.open(opened.fileno(), MODE.ReadOnly))
      devices = [file, QProcess(), QTcpSocket(), QUdpSocket(),
                 QLocalSocket(), QBluetoothSocket(), QSerialPort()]
      for device in devices:
        for name in ('readData', 'readLineData'):
          with self.subTest(cls=type(device).__name__, name=name):
            self._refused(TypeError, 'bytearray', getattr(device, name),
                          4096, 4)
      file.close()


class TestRestAccessManagers(_Tests):
  """A QRestAccessManager reads the address of a QNetworkAccessManager."""

  def test_its_manager_is_gone(self) -> None:
    """Every request and 'networkAccessManager' raise once Qt has removed
    the manager, where they ended the program; the rest goes on."""
    request = QNetworkRequest(QUrl('http://127.0.0.1:1/'))
    parent = QObject()
    manager = QNetworkAccessManager(parent)
    rest = QRestAccessManager(manager)
    self.assertIs(rest.networkAccessManager(), manager)
    remove(parent)
    called = []  # type: List[Any]
    for call, args in (
        (rest.networkAccessManager, ()), (rest.get, (request,)),
        (rest.get, (request, b'abc')),
        (rest.get, (request, rest, called.append)),
        (rest.post, (request, b'abc')), (rest.put, (request, b'abc')),
        (rest.patch, (request, b'abc')), (rest.head, (request,)),
        (rest.deleteResource, (request,)),
        (rest.sendCustomRequest, (request, b'X', b'abc'))):
      with self.subTest(call=call.__name__, args=len(args)):
        self._refused(RuntimeError, 'QNetworkAccessManager', call, *args)
    self.assertEqual(called, [])
    rest.setObjectName('rest')
    self.assertEqual(rest.objectName(), 'rest')
    remove(rest)

  def test_a_device_is_not_kept(self) -> None:
    """The device a refused request was handed is the program's own."""
    manager = QNetworkAccessManager()
    rest = QRestAccessManager(manager)
    remove(manager)
    device = QBuffer()
    device.setData(b'abc')
    told = []  # type: List[str]
    device.destroyed.connect(lambda *_: told.append('gone'))
    self._refused(RuntimeError, 'QNetworkAccessManager', rest.post,
                  QNetworkRequest(QUrl('http://127.0.0.1:1/')), device)
    del device
    gc.collect()
    QCoreApplication.sendPostedEvents(
        None, QEvent.Type.DeferredDelete.value)
    self.assertEqual(told, ['gone'])

  def test_no_manager_and_one_there(self) -> None:
    """One made with none gives None, as in C++, and one whose manager is
    held by it alone sends."""
    self.assertIsNone(QRestAccessManager(None).networkAccessManager())
    rest = QRestAccessManager(QNetworkAccessManager())
    gc.collect()
    self.assertIsNotNone(rest.networkAccessManager())


if __name__ == '__main__':
  unittest.main()
