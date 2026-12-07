"""
TestQtCallsPythonWords tests that Qt calls the Python functions a class
of a program writes in the place of Qt's own where Qt hands memory, text
as C has it, bytes, or a number it takes back through its address, as
the dev tooling writes them since 2026-12-07 for every class: each
function has the shape of the cute function of its name. Where Qt calls
the function from its own code, the test has Qt's own code call it; where
Qt calls it only from a platform plugin, on an object of its own, or as
it loads a plugin, the test calls it through the ritual of the cute
function, whose C++ call goes to the Cute++ class as Qt's would. They
stand on the class files and ritual files the finishing class run brings
in, and the target files Summon builds of them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import sys
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List, Optional, Tuple


def _app() -> Any:
  """Gives the application of the tests, made once: a QApplication where
  none is made yet, else the one there is."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    from cutienator.QtWidgets import QApplication
    found = QApplication(sys.argv[:1])
  return found


class TestQtCallsPythonWords(BaseTest):
  """Qt calls what a program wrote, handed memory, text as C has it,
  bytes and numbers it takes back."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which every QObject wants."""
    cls.app = _app()

  def _needGui(self) -> None:
    """Skips a test of a window where the application of the suite is
    no QGuiApplication: an earlier module made a QCoreApplication."""
    from cutienator.QtGui import QGuiApplication
    if not isinstance(self.app, QGuiApplication):
      self.skipTest('the application of this run is no QGuiApplication')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  'chars': QTranslator.translate   # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_translator_chars(self) -> None:
    """QCoreApplication.translate asks the translator a program wrote,
    handing it the context and the text as 'str', and None where Qt
    hands no text."""
    from cutienator.QtCore import QCoreApplication, QTranslator

    class Shouting(QTranslator):
      """Translates every text into its capitals."""

      def __init__(self) -> None:
        super().__init__()
        self.calls = []  # type: List[Tuple[Any, ...]]

      def translate(self, context: Optional[str], sourceText: Optional[str],
                    disambiguation: Optional[str], n: int) -> str:
        """Gives the text in capitals, with its context before it."""
        self.calls.append((context, sourceText, disambiguation, n))
        return '%s/%s' % (context, (sourceText or '').upper())

    shouting = Shouting()
    QCoreApplication.installTranslator(shouting)
    try:
      self.assertEqual(
          QCoreApplication.translate('Ctx', 'hello'), 'Ctx/HELLO')
      self.assertEqual(shouting.calls[-1], ('Ctx', 'hello', None, -1))
      self.assertEqual(
          QCoreApplication.translate('Ctx', 'h\xe6', 'which', 2),
          'Ctx/H\xc6')
      self.assertEqual(shouting.calls[-1], ('Ctx', 'h\xe6', 'which', 2))
    finally:
      QCoreApplication.removeTranslator(shouting)
    count = len(shouting.calls)
    QCoreApplication.translate('Ctx', 'gone')
    self.assertEqual(len(shouting.calls), count)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  'memory' and 'number given back': nativeEvent   # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_window_native_event(self) -> None:
    """Qt's own QWindowSystemInterface.handleNativeEvent hands the event
    to the nativeEvent a window of a program wrote, and gives on what it
    gave back."""
    self._needGui()
    from cutienator.QtCore import QByteArray
    from cutienator.QtGui import QWindow, QWindowSystemInterface

    class Native(QWindow):
      """A window that reads the native events Qt hands it."""

      def __init__(self) -> None:
        super().__init__()
        self.seen = []  # type: List[Tuple[Any, ...]]

      def nativeEvent(self, eventType: Any,
                      message: Optional[int]) -> Tuple[bool, int]:
        """Reads the first byte of the event at its address; stops one
        whose first byte is 7, and gives Qt the result 4660 and that
        byte."""
        self.seen.append((bytes(eventType), message))
        if message is None:
          return False, 0
        first = ctypes.c_uint8.from_address(message).value
        return first == 7, 4660 + first
    window = Native()
    kind = QByteArray(b'xcb_generic_event_t')
    event = (ctypes.c_uint8 * 4)(7, 1, 2, 3)
    address = ctypes.addressof(event)
    self.assertEqual(QWindowSystemInterface.handleNativeEvent(
        window, kind, address), (True, 4667))
    self.assertEqual(window.seen, [(b'xcb_generic_event_t', address)])
    other = (ctypes.c_uint8 * 4)(8, 0, 0, 0)
    stopped, _ = QWindowSystemInterface.handleNativeEvent(
        window, kind, ctypes.addressof(other))
    self.assertFalse(stopped)

  def test_widget_native_event(self) -> None:
    """Qt hands the native event of the window of a widget on to the
    nativeEvent the widget of a program wrote."""
    self._needGui()
    from cutienator.QtCore import QByteArray
    from cutienator.QtGui import QWindowSystemInterface
    from cutienator.QtWidgets import QApplication, QWidget
    if not isinstance(self.app, QApplication):
      self.skipTest('the application of this run is no QApplication')

    class Native(QWidget):
      """A widget that reads the native events Qt hands it."""

      def __init__(self) -> None:
        super().__init__()
        self.seen = []  # type: List[Tuple[Any, ...]]

      def nativeEvent(self, eventType: Any,
                      message: Optional[int]) -> Tuple[bool, int]:
        """Reads the first byte of the event at its address; stops one
        whose first byte is 7, and gives Qt the result 4660 and that
        byte."""
        self.seen.append((bytes(eventType), message))
        if message is None:
          return False, 0
        first = ctypes.c_uint8.from_address(message).value
        return first == 7, 4660 + first
    widget = Native()
    widget.winId()
    window = widget.windowHandle()
    self.assertIsNotNone(window)
    kind = QByteArray(b'xcb_generic_event_t')
    event = (ctypes.c_uint8 * 2)(7, 9)
    address = ctypes.addressof(event)
    self.assertEqual(QWindowSystemInterface.handleNativeEvent(
        window, kind, address), (True, 4667))
    self.assertEqual(widget.seen, [(b'xcb_generic_event_t', address)])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  'bytes' with its length taken as one argument: QTextCodec   # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_codec_bytes(self) -> None:
    """QTextCodec.toUnicode, Qt's own, hands the bytes to the
    convertToUnicode a codec of a program wrote, as 'bytes' with no
    length beside them, as the cute convertToUnicode(in_, state) takes
    them, and the address of Qt's state, a whole number; QTextCodec,
    whose abstract methods Python can now all write, is made of a class
    that writes them, and of no other."""
    from worktoy.waitaminute.meta import MissingImplementation
    from cutienator.QtCore import QByteArray
    from cutienator.QtCore5Compat import QTextCodec

    class Upper(QTextCodec):
      """A codec of Latin-1 that reads every letter in capitals."""

      def __init__(self) -> None:
        super().__init__()
        self.calls = []  # type: List[Tuple[Any, ...]]

      def name(self) -> Any:
        """The name of the codec."""
        return QByteArray(b'x-cute-upper')

      def mibEnum(self) -> int:
        """A number no codec of Qt has."""
        return 3999

      def convertToUnicode(self, in_: bytes, state: Optional[int]) -> str:
        """Reads the bytes as Latin-1, in capitals."""
        self.calls.append((in_, state))
        return in_.decode('latin-1').upper()

      def convertFromUnicode(self, in_: Any, length: int,
                             state: Optional[int]) -> Any:
        """Writes a question mark for each letter."""
        self.calls.append(('from', length, state))
        return QByteArray(b'?' * length)

    with self.assertRaises(MissingImplementation):
      QTextCodec()
    codec = Upper()
    self.assertEqual(codec.toUnicode(QByteArray(b'abc\xe6')), 'ABC\xc6')
    data, state = codec.calls[-1]
    self.assertEqual(data, b'abc\xe6')
    #  Qt hands the address of a state of its own, or none.
    self.assertIsInstance(state, (int, type(None)))
    self.assertEqual(codec.toUnicode(QByteArray()), '')
    self.assertEqual(codec.calls[-1][0], b'')
    self.assertEqual(bytes(codec.fromUnicode('xyz')), b'???')
    self.assertEqual(codec.calls[-1][:2], ('from', 3))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  'memory' given back: a native handle   # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_native_handle_given_back(self) -> None:
    """'display' and 'connection' of an X11 application a program
    writes give Qt an address, a whole number, or None. Qt asks for them
    only in its xcb platform plugin, so the test calls them through the
    rituals of the cute functions: their C++ call goes to the Cute++
    class, as Qt's would. What is no address is refused where Python
    called."""
    from cutienator.occult import Rituals
    from cutienator.QtGui.QNativeInterface import QX11Application
    display = 'ritual_ZNK16QNativeInterface15QX11Application7displayEv'
    connection = (
        'ritual_ZNK16QNativeInterface15QX11Application10connectionEv')

    class Fake(QX11Application):
      """An X11 application with a display at 0x1234 and no
      connection."""

      def __init__(self, given: Any = 0x1234) -> None:
        super().__init__()
        self.given = given

      def display(self) -> Any:
        """Gives the address of the display."""
        return self.given

      def connection(self) -> Optional[int]:
        """Gives no address."""
        return None

    fake = Fake()
    address = fake.uglySide.getAddress()
    self.assertEqual(Rituals.callFrom('QtGui', display, address), 0x1234)
    self.assertIsNone(Rituals.callFrom('QtGui', connection, address))
    wrong = Fake('no address')
    with self.assertRaises(TypeError):
      Rituals.callFrom('QtGui', display, wrong.uglySide.getAddress())
    huge = Fake(2 ** 64)
    with self.assertRaises(OverflowError):
      Rituals.callFrom('QtGui', display, huge.uglySide.getAddress())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  'bytes' with its length an argument of its own, and 'chars'   # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_pixmap_bytes_beside_length(self) -> None:
    """'fromData' of a platform pixmap a program writes is handed the
    bytes Qt hands, a copy of as many as the length beside them says,
    the length itself, and the format, text as C has it, as 'str', in
    the shape of the cute fromData(buffer, len, format, flags). Qt calls
    it on a pixmap of its own platform alone, so the test calls it
    through the ritual of the cute function, whose C++ call goes to the
    Cute++ class, as Qt's would."""
    self._needGui()
    from cutienator.occult import Rituals
    from cutienator.QtGui import QImage, QPlatformPixmap
    ritual = ('ritual_ZN15QPlatformPixmap8fromDataEPKhjPKc6QFlagsIN2Qt19'
              'ImageConversionFlagEE')

    class Pix(QPlatformPixmap):
      """A platform pixmap that notes the data Qt hands it."""

      def __init__(self) -> None:
        super().__init__(QPlatformPixmap.PixelType.PixmapType, 77)
        self.calls = []  # type: List[Tuple[Any, ...]]

      def metric(self, metric: Any) -> int:
        """No metric."""
        return 0

      def hasAlphaChannel(self) -> bool:
        """No alpha channel."""
        return False

      def toImage(self) -> Any:
        """An empty image."""
        return QImage()

      def paintEngine(self) -> Any:
        """No engine."""
        return None

      def devicePixelRatio(self) -> float:
        """One pixel to a pixel."""
        return 1.0

      def setDevicePixelRatio(self, scaleFactor: float) -> None:
        """Keeps nothing."""

      def resize(self, width: int, height: int) -> None:
        """Keeps nothing."""

      def fromImage(self, image: Any, flags: Any) -> None:
        """Keeps nothing."""

      def fill(self, color: Any) -> None:
        """Keeps nothing."""

      def fromData(self, buffer: bytes, length: int,
                   format: Optional[str], flags: Any) -> bool:
        """Notes what Qt handed."""
        self.calls.append((buffer, length, format))
        return True

    pix = Pix()
    data = ctypes.create_string_buffer(b'\x89PNG\x00rest', 10)
    self.assertTrue(Rituals.callFrom(
        'QtGui', ritual, pix.uglySide.getAddress(),
        ctypes.addressof(data), 5, b'PNG', 0))
    self.assertEqual(pix.calls, [(b'\x89PNG\x00', 5, 'PNG')])
    self.assertTrue(Rituals.callFrom(
        'QtGui', ritual, pix.uglySide.getAddress(), None, 0, None, 0))
    self.assertEqual(pix.calls[-1], (b'', 0, None))

  def test_qml_types_chars(self) -> None:
    """'registerTypes' of a QML extension a program writes is handed the
    URI, text as C has it, as a 'str'. QQmlTypesExtensionInterface
    had no Cute++ class before: its abstract method is now one Python
    writes, so an object of a class that writes it is made, and none of
    the class itself. Qt calls it as it loads a QML plugin, so the test
    calls it through the ritual of the cute function."""
    from worktoy.waitaminute.meta import MissingImplementation
    from cutienator.occult import Rituals
    from cutienator.QtQml import QQmlTypesExtensionInterface
    ritual = 'ritual_ZN27QQmlTypesExtensionInterface13registerTypesEPKc'

    class Types(QQmlTypesExtensionInterface):
      """Notes each URI it is to register its types under."""

      def __init__(self) -> None:
        super().__init__()
        self.uris = []  # type: List[Optional[str]]

      def registerTypes(self, uri: Optional[str]) -> None:
        """Notes the URI."""
        self.uris.append(uri)

    with self.assertRaises(MissingImplementation):
      QQmlTypesExtensionInterface()
    types = Types()
    Rituals.callFrom('QtQml', ritual, types.uglySide.getAddress(),
                     'cute.types\xe6'.encode())
    Rituals.callFrom('QtQml', ritual, types.uglySide.getAddress(), None)
    self.assertEqual(types.uris, ['cute.types\xe6', None])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  A Cute++ class the shipped ritual file lacked   # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_proxy_factory(self) -> None:
    """QNetworkProxyFactory.proxyForQuery, Qt's own, asks the factory a
    program wrote and installed. Its ritual file shipped no Cute++ class
    and no constructor, though its class file names both: RetakeExpert
    puts them in, and an object of the class is made."""
    from cutienator.QtCore import QUrl
    from cutienator.QtNetwork import (
        QNetworkProxy, QNetworkProxyFactory, QNetworkProxyQuery)

    class Fixed(QNetworkProxyFactory):
      """Sends every query through one proxy."""

      def __init__(self) -> None:
        super().__init__()
        self.hosts = []  # type: List[str]

      def queryProxy(self, query: Any) -> List[Any]:
        """The one proxy, for the host asked."""
        self.hosts.append(query.url().host())
        return [QNetworkProxy(QNetworkProxy.ProxyType.HttpProxy,
                              'proxy.example', 3128)]

    fixed = Fixed()
    #  Qt owns the factory from here on, and removes it as another is
    #  installed: the object is kept for as long as the test runs.
    QNetworkProxyFactory.setApplicationProxyFactory(fixed)
    found = QNetworkProxyFactory.proxyForQuery(
        QNetworkProxyQuery(QUrl('http://cute.example/')))
    self.assertEqual(fixed.hosts, ['cute.example'])
    self.assertEqual(len(found), 1)
    self.assertEqual(found[0].hostName(), 'proxy.example')
    self.assertEqual(found[0].port(), 3128)
