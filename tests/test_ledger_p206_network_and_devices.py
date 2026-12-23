"""
The ledger's P206: networking, XML, serial devices, permissions and
positioning. What a program could not call is called here, and what ended the
program is refused.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import base64
import gc
import os
import struct
import tempfile
import time
import unittest
import uuid
import weakref
from typing import TYPE_CHECKING

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
os.environ.setdefault('QTWEBENGINE_DISABLE_SANDBOX', '1')
os.environ.setdefault('QTWEBENGINE_CHROMIUM_FLAGS', '--disable-gpu')

from cutienator.occult import Rituals  # NOQA
from cutienator.QtCore import QBluetoothPermission, QBuffer  # NOQA
from cutienator.QtCore import QByteArray, QCalendarPermission  # NOQA
from cutienator.QtCore import QCameraPermission, QContactsPermission  # NOQA
from cutienator.QtCore import QCoreApplication, QDataStream, QEvent  # NOQA
from cutienator.QtCore import QFile, QIODevice, QJsonDocument  # NOQA
from cutienator.QtCore import QList, QLocationPermission  # NOQA
from cutienator.QtCore import QMicrophonePermission, QObject  # NOQA
from cutienator.QtCore import QPermission, QPointF, QProcess  # NOQA
from cutienator.QtCore import QSaveFile, QStringList, QThread, QUrl  # NOQA
from cutienator.QtCore import QUuid, QXmlStreamReader, Qt  # NOQA
from cutienator.QtNetwork import QHttpHeaderRangeSet  # NOQA
from cutienator.QtNetwork import QHttpHeaderRangeSpec, QHttpHeaders  # NOQA
from cutienator.QtNetwork import QHttpMultiPart, QLocalServer  # NOQA
from cutienator.QtNetwork import QLocalSocket  # NOQA
from cutienator.QtNetwork import QNetworkAccessManager  # NOQA
from cutienator.QtNetwork import QNetworkReply, QNetworkRequest  # NOQA
from cutienator.QtNetwork import QRestAccessManager, QRestReply  # NOQA
from cutienator.QtNetwork import QSslCertificate, QSslKey  # NOQA
from cutienator.QtNetwork import QSslSocket  # NOQA
from cutienator.QtWidgets import QApplication  # NOQA

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List

MODE = QIODevice.OpenModeFlag

#  A key, its certificate and that of the authority that signed it, 'cutie
#  root', as 'openssl pkcs12 -export -certfile' writes them. The word is 'x'.
PKCS12 = '''
MIIFpAIBAzCCBVIGCSqGSIb3DQEHAaCCBUMEggU/MIIFOzCCA+oGCSqGSIb3DQEHBqCCA9sw
ggPXAgEAMIID0AYJKoZIhvcNAQcBMF8GCSqGSIb3DQEFDTBSMDEGCSqGSIb3DQEFDDAkBBCe
aJMazq0Jptav3SkDF6lrAgIIADAMBggqhkiG9w0CCQUAMB0GCWCGSAFlAwQBKgQQTtmpCT/Q
dWGciOeBrCsuT4CCA2AlDQz8Oz6LgRupAeBawV1/4xr3QKJTKQnUZG2ikGJQmS0m+2oKj4yR
MBxNyvDjNC2pppXYPlpaxxi2MWBgCmIDHiNKKMq8VQbsO99f9gZaHlw8g11WiYBYc/25KYIp
/SB25s37Fea2b3yKpLUNYYLpyOAjeBep2MurYuORjMTzoSLBP0iZUlXESSmMQ9XTVq+UEhl9
z80+MHcHmZnkt2y5BgGVX2kmnvERU49R7a41mKP6yuA/xhOC9sId+N4Erkc2l4qpD/XjkeT3
pIbdskjoy0igZQXnhMioB4K0Rn9X8OQb/oMonj9jnM+2rFBC4ywieypOMKImqV0a3EjBlayH
4/Yd9nHD44yKdN8Hf4+hQgwAYmFVx5AgI8/7GGXm42eLNzVNdQqJYjEAjndVQ+nwHjGiYbhH
SCXuz/9fHiaxDhGVBFfN25Kst7o0T0RkjGs0E62fGQpTCXoUHpe1xX42aRkYKwNfADdNpxqr
xWUEHO68mUM8RCGiF5JtDi4XhOavSfVQuxjB2hJ+ybidbj53TPyF5mOlsnBjfs/gUyHLL/xm
+wdWAnacGcMUrC32tHLrsEHqjb0g8vhJ7Fs5qyd2YbkJEdAeG19oyEKDUG+2BtFtPAvo8h0V
rMFyNpsyanC8nw4TWz0IX52SxrFqTLd4L/uAx5uxClc1FHON4ZvXZwJ9gRt+eYzhX6t67grY
w00ECLputoIoxUtlf5ri4GHaPxksQk+z37c+Ix/NqNJx0BOi9TCfVBCqs1EdBZNk8cUGSjEz
0jayz2XbnY79pXiyu1FjflDI/D9kCv9sjtWDrd5e8Vs76WIf1TJ8Ow7vUSPPiOs8UMhzuNaq
YoRkdrhvvRLZ3Iw5WAbdhVB1NwFEmgwwX16IR3RtZjajyGttpyizuUc/qFrOtyh7Wsv7fsIS
KjjmLm/o4XtgEQ6w1QM6TR2ZGcC9K4YKVzJ/crP1waEGXrCikapGOv2eeGkWNeQ549C+SLzM
3thpw/Fn1kGHBSoSADg+UJHzhif5JR2Yf8nzYokwbBv1ecKUuQb9SqU2dpZKCR5LnudJMRR1
A+FKPo7hlFe0tv/MML94N8AJeyD+2vrBUSw+l5C+W+vXa/z9oExHeluGo/fmsTwnQ+LN8/xF
bNaACTb9PlhOq+fbKTswggFJBgkqhkiG9w0BBwGgggE6BIIBNjCCATIwggEuBgsqhkiG9w0B
DAoBAqCB9zCB9DBfBgkqhkiG9w0BBQ0wUjAxBgkqhkiG9w0BBQwwJAQQ0ESX+8z0tvyNBp5w
fmj6QQICCAAwDAYIKoZIhvcNAgkFADAdBglghkgBZQMEASoEEPpXfgvkSIHpX/ehloTHvRAE
gZAOiyv9s3yMM/QzHJsR+xZm+q8gayhgP1iAliu7ul0B+kDtQ/cH+R4SXBElhnp033dCgpU7
9Hei7YuzBGJoIyyg8QpGdBbmEYmfYICMMZtOK3CMJFCnSnGUxZo1Pp53dmXD1FmQhE3iNAPt
rXjjCkdomYiQue5CcxACTZ+gdF8eKOFpCiCbPZBu2NQt60KkC+wxJTAjBgkqhkiG9w0BCRUx
FgQUkLJ2meS+53gdB7feAtuEDCfzqhkwSTAxMA0GCWCGSAFlAwQCAQUABCA2DQrQbNDSEaQm
OU3VxyURp+CE0agGJihTC2Fi/w33OAQQAujWxFsaq0k1LBboPl3wkgICCAA=
'''


def application() -> Any:
  """Gives the one application of the tests, which a web page can live in."""
  found = QCoreApplication.instance()
  if found is None:
    QCoreApplication.setAttribute(
        Qt.ApplicationAttribute.AA_ShareOpenGLContexts)
    found = QApplication(['p206'])
  return found


def wait(until: Callable[[], Any], seconds: float = 10.0) -> Any:
  """Lets Qt work until 'until' gives something true, or the time is up."""
  end = time.monotonic() + seconds
  while not until() and time.monotonic() < end:
    QCoreApplication.processEvents()
    time.sleep(0.002)
  return until()


def remove(each: QObject) -> None:
  """Has Qt remove an object at once."""
  each.deleteLater()
  QCoreApplication.sendPostedEvents(each, QEvent.Type.DeferredDelete)


class TestPermissions(unittest.TestCase):
  """What a program may do is asked for by the class of the permission."""

  CLASSES = (
      QBluetoothPermission, QCalendarPermission, QCameraPermission,
      QContactsPermission, QLocationPermission, QMicrophonePermission)

  @classmethod
  def setUpClass(cls) -> None:
    """Qt answers through the application."""
    cls.app = application()

  def test_a_permission_of_each_class(self) -> None:
    """'QPermission(QCameraPermission())' holds one of that class alone."""
    for cls in self.CLASSES:
      with self.subTest(cls=cls.__name__):
        permission = QPermission(cls())
        self.assertEqual(permission.type().name(), cls.__name__)
        for other in self.CLASSES:
          held = permission.value(other)
          if other is cls:
            self.assertIsInstance(held, cls)
          else:
            self.assertIsNone(held)

  def test_what_was_asked_for_is_kept(self) -> None:
    """The copy Qt keeps says what the one handed over said then."""
    exact = QLocationPermission.Accuracy.Precise
    location = QLocationPermission()
    location.setAccuracy(exact)
    permission = QPermission(location)
    location.setAccuracy(QLocationPermission.Accuracy.Approximate)
    held = permission.value(QLocationPermission)
    self.assertEqual(held.accuracy(), exact)

  def test_checked_by_its_class(self) -> None:
    """'app.checkPermission(QCameraPermission())', as Qt's documentation
    writes it."""
    for cls in self.CLASSES:
      with self.subTest(cls=cls.__name__):
        self.assertIsInstance(
            self.app.checkPermission(cls()), Qt.PermissionStatus)

  def test_requested_by_its_class(self) -> None:
    """'app.requestPermission(QCameraPermission(), app, function)'."""
    got = []  # type: List[Any]
    self.app.requestPermission(QCameraPermission(), self.app, got.append)
    self.app.requestPermission(QCalendarPermission(), got.append)
    self.assertTrue(wait(lambda: len(got) == 2))
    self.assertIsInstance(got[0].value(QCameraPermission), QCameraPermission)
    self.assertIsInstance(
        got[1].value(QCalendarPermission), QCalendarPermission)

  def test_no_permission(self) -> None:
    """Nothing else is a permission."""
    for given in ('camera', 1, None, QObject(), QCameraPermission):
      with self.subTest(given=given):
        with self.assertRaises(TypeError):
          QPermission(given)
        with self.assertRaises(TypeError):
          self.app.checkPermission(given)


class TestRestCallbacks(unittest.TestCase):
  """The requests of QRestAccessManager that take a function."""

  @classmethod
  def setUpClass(cls) -> None:
    """Replies come by the events of an application."""
    cls.app = application()

  def setUp(self) -> None:
    """A manager of its own for each test, and a page that is a text."""
    self.manager = QNetworkAccessManager()
    self.rest = QRestAccessManager(self.manager)
    self.page = QNetworkRequest(QUrl('data:text/plain,hello'))
    self.got = []  # type: List[Any]

  def test_the_reply_is_handed_over(self) -> None:
    """'rest.get(request, context, function)' calls the function with a
    QRestReply, once, and gives the QNetworkReply at once."""
    context = QObject()
    reply = self.rest.get(self.page, context, self.got.append)
    self.assertIsInstance(reply, QNetworkReply)
    self.assertEqual(self.got, [])
    self.assertTrue(wait(lambda: self.got))
    self.assertEqual(len(self.got), 1)
    self.assertIsInstance(self.got[0], QRestReply)
    self.assertEqual(self.got[0].readText(), 'hello')
    self.assertIs(self.got[0].networkReply(), reply)

  def test_no_context(self) -> None:
    """None for the object, and a function that takes nothing."""
    self.rest.get(self.page, None, lambda: self.got.append('called'))
    self.assertTrue(wait(lambda: self.got))
    self.assertEqual(self.got, ['called'])

  def test_every_request(self) -> None:
    """Each request takes a function after what it sends. Qt has nothing
    that posts to a 'data:', so those end with an error, as they should."""
    sent = QJsonDocument.fromJson(b'{"a": 1}')
    rest, page, note = self.rest, self.page, self.got.append

    def device() -> QBuffer:
      """Gives an open device with three bytes in it."""
      made = QBuffer()
      made.setData(b'abc')
      made.open(MODE.ReadOnly)
      return made

    every = [
        lambda: rest.head(page, None, note),
        lambda: rest.deleteResource(page, None, note)]
    for call, kinds in (
        (rest.get, 'bytes json device none'),
        (rest.post, 'bytes json map parts device none'),
        (rest.put, 'bytes json map parts device none'),
        (rest.patch, 'bytes json map device none'),
        (lambda request, *rest_: rest.sendCustomRequest(
            request, b'LOOK', *rest_), 'bytes device parts none')):
      made = dict(
          bytes=lambda: b'a\xff', json=lambda: sent,
          map=lambda: {'a': 1}, parts=QHttpMultiPart, device=device,
          none=lambda: None)
      for kind in kinds.split():
        every.append(lambda call=call, data=made[kind]: call(
            page, data(), self.app, note))
    for number, each in enumerate(every):
      with self.subTest(number=number):
        self.got.clear()
        self.assertIsInstance(each(), QNetworkReply)
        self.assertTrue(wait(lambda: self.got))
        self.assertIsInstance(self.got[0], QRestReply)

  def test_what_is_sent(self) -> None:
    """The data goes with the request, here into a file."""
    with tempfile.TemporaryDirectory() as folder:
      path = os.path.join(folder, 'sent.json')
      request = QNetworkRequest(QUrl.fromLocalFile(path))
      self.rest.put(request, {'a': 1}, self.app, self.got.append)
      self.assertTrue(wait(lambda: self.got))
      self.assertFalse(self.got[0].hasError())
      with open(path, 'rb') as file:
        self.assertEqual(file.read(), b'{"a":1}')

  def test_a_context_that_goes(self) -> None:
    """The function is not called once Qt has removed the object it goes
    with, or the manager itself."""
    context = QObject()
    reply = self.rest.get(self.page, context, self.got.append)
    remove(context)
    self.assertTrue(wait(reply.isFinished))
    reply = self.rest.get(self.page, None, self.got.append)
    remove(self.rest)
    self.assertTrue(wait(reply.isFinished))
    wait(lambda: False, 0.05)
    self.assertEqual(self.got, [])

  def test_a_function_of_the_class_of_the_context(self) -> None:
    """'Receiver.take' is called on the context, as '&Receiver::take'."""
    got = self.got

    class Receiver(QObject):
      """Takes a reply."""

      def take(self, reply: QRestReply) -> None:
        """Notes who was called, and with what."""
        got.append((self, reply.readText()))

    receiver = Receiver()
    self.rest.get(self.page, receiver, Receiver.take)
    self.rest.get(self.page, receiver, receiver.take)
    self.assertTrue(wait(lambda: len(got) == 2))
    self.assertEqual(got, [(receiver, 'hello')] * 2)

  def test_the_function_is_let_go(self) -> None:
    """Python holds the function until it is called, as Qt does, and not for
    as long as there is the reply; and it is called once."""
    got = self.got

    class Taker:
      """Notes a reply."""

      def __call__(self, reply: QRestReply) -> None:
        """Notes it."""
        got.append(reply)

    for context in (None, QObject()):
      with self.subTest(context=context):
        got.clear()
        taker = Taker()
        held = weakref.ref(taker)
        reply = self.rest.get(self.page, context, taker)
        del taker
        gc.collect()
        self.assertIsNotNone(held())
        self.assertTrue(wait(lambda: got))
        gc.collect()
        self.assertIsNone(held())
        reply.finished.emit()
        wait(lambda: False, 0.05)
        self.assertEqual(len(got), 1)

  def test_a_class_with_a_get_of_its_own(self) -> None:
    """A class of a program may write a 'get' taking what it likes, and
    call Qt's from it."""
    got = self.got

    class Pages(QRestAccessManager):
      """Gets a page by its text."""

      def get(self, text: str) -> QNetworkReply:
        """Gets a page that is the text."""
        page = QNetworkRequest(QUrl('data:text/plain,%s' % text))
        return super().get(page, self, self.take)

      def take(self, reply: QRestReply) -> None:
        """Notes the text of the page."""
        got.append(reply.readText())

    pages = Pages(self.manager)
    self.assertIsInstance(pages.get('mine'), QNetworkReply)
    self.assertTrue(wait(lambda: got))
    self.assertEqual(got, ['mine'])

  def test_what_the_function_raises(self) -> None:
    """An exception comes out where Python was."""

    def fail(reply: QRestReply) -> None:
      """Raises."""
      raise KeyError(reply.readText())

    self.rest.get(self.page, None, fail)
    with self.assertRaises(KeyError):
      wait(lambda: False, 5.0)

  def test_refused(self) -> None:
    """A function alone, no function, and an object of another thread, are
    refused, and nothing is sent."""
    for given in ((self.got.append,), (None, 3), (3, self.got.append),
                  (b'a', None, 'word')):
      with self.subTest(given=given):
        with self.assertRaises(TypeError):
          self.rest.get(self.page, *given)
    thread, context = QThread(), QObject()
    context.moveToThread(thread)
    with self.assertRaises(ValueError):
      self.rest.get(self.page, context, self.got.append)
    wait(lambda: False, 0.05)
    self.assertEqual(self.got, [])
    self.assertEqual(self.manager.findChildren(QNetworkReply), [])

  def test_no_manager(self) -> None:
    """Without a QNetworkAccessManager Qt sends nothing, and gives none."""
    rest = QRestAccessManager(None)
    self.assertIsNone(rest.get(self.page, None, self.got.append))


class TestXmlOfBytes(unittest.TestCase):
  """XML in bytes is read in the encoding it names."""

  LATIN = '<?xml version="1.0" encoding="ISO-8859-1"?><a>\xe6\xf8</a>'
  BROKEN = b'<a><b></a>'

  def _given(self, text: bytes) -> tuple:
    """The same bytes in the two ways a program has them."""
    return text, QByteArray(text), bytearray(text)

  def test_a_document_of_bytes(self) -> None:
    """QDomDocument reads the encoding, and gives a ParseResult."""
    from cutienator.QtXml import QDomDocument
    option = QDomDocument.ParseOption
    for text in (self.LATIN.encode('latin-1'),
                 self.LATIN.replace('ISO-8859-1', 'UTF-16').encode('utf-16'),
                 self.LATIN.replace('ISO-8859-1', 'UTF-8').encode()):
      for given in self._given(text):
        for options in ((), (option.Default,),
                        (option.UseNamespaceProcessing,),
                        (option.PreserveSpacingOnlyNodes,),
                        (option.UseNamespaceProcessing
                         | option.PreserveSpacingOnlyNodes,)):
          with self.subTest(given=given, options=options):
            document = QDomDocument()
            result = document.setContent(given, *options)
            self.assertIsInstance(result, QDomDocument.ParseResult)
            self.assertTrue(result)
            self.assertEqual(
                document.documentElement().text(), '\xe6\xf8')

  def test_a_broken_document(self) -> None:
    """The result of broken XML is false and says where it is broken, for a
    QByteArray with an option too, which gave a tuple that is true."""
    from cutienator.QtXml import QDomDocument
    for given in self._given(self.BROKEN):
      for options in ((), (QDomDocument.ParseOption.Default,)):
        with self.subTest(given=given, options=options):
          result = QDomDocument().setContent(given, *options)
          self.assertFalse(result)
          self.assertEqual(result.errorLine, 1)
          self.assertNotEqual(result.errorMessage, '')

  def test_an_option_does_its_work(self) -> None:
    """The option reaches Qt."""
    from cutienator.QtXml import QDomDocument
    option = QDomDocument.ParseOption
    for given in self._given(b'<x:a xmlns:x="urn:x"><b> </b></x:a>'):
      with self.subTest(given=given):
        document = QDomDocument()
        document.setContent(given, option.UseNamespaceProcessing)
        root = document.documentElement()
        self.assertEqual(root.namespaceURI(), 'urn:x')
        self.assertFalse(root.firstChild().hasChildNodes())
        document.setContent(given, option.PreserveSpacingOnlyNodes)
        root = document.documentElement()
        self.assertTrue(root.firstChild().hasChildNodes())

  def test_the_older_forms(self) -> None:
    """The forms Qt deprecates still give a tuple."""
    from cutienator.QtXml import QDomDocument
    given = QDomDocument().setContent(QByteArray(b'<a/>'), True)
    self.assertEqual(given, (True, 0, 0))

  def _text(self, reader: QXmlStreamReader) -> str:
    """Gives every text a reader reads."""
    found = []
    while not reader.atEnd():
      reader.readNext()
      if reader.isCharacters():
        found.append(str(reader.text()))
    self.assertFalse(reader.hasError(), reader.errorString())
    return ''.join(found)

  def test_a_reader_of_bytes(self) -> None:
    """QXmlStreamReader takes bytes as it is made, and more of them."""
    text = self.LATIN.encode('latin-1')
    for given in self._given(text):
      with self.subTest(given=given):
        self.assertEqual(self._text(QXmlStreamReader(given)), '\xe6\xf8')
        reader = QXmlStreamReader()
        reader.addData(given)
        self.assertEqual(self._text(reader), '\xe6\xf8')
    reader = QXmlStreamReader(text[:-6])
    reader.addData(text[-6:])
    self.assertEqual(self._text(reader), '\xe6\xf8')

  def test_bytes_that_read_as_text(self) -> None:
    """Bytes that are UTF-8 as well are read in the encoding they name, not
    as a text."""
    from cutienator.QtXml import QDomDocument
    text = self.LATIN.replace('\xe6\xf8', '\xc3\xa6')
    for given in self._given(text.encode('latin-1')):
      with self.subTest(given=given):
        document = QDomDocument()
        self.assertTrue(document.setContent(given))
        self.assertEqual(document.documentElement().text(), '\xc3\xa6')
        self.assertEqual(self._text(QXmlStreamReader(given)), '\xc3\xa6')
        reader = QXmlStreamReader()
        reader.addData(given)
        self.assertEqual(self._text(reader), '\xc3\xa6')

  def test_a_reader_of_text(self) -> None:
    """A text is read as it was, and nothing else is one."""
    self.assertEqual(self._text(QXmlStreamReader('<a>\xe6</a>')), '\xe6')
    for given in (3, QObject(), ['<a/>']):
      with self.subTest(given=given):
        with self.assertRaises(TypeError):
          QXmlStreamReader(given)
        with self.assertRaises(TypeError):
          QXmlStreamReader().addData(given)

  def test_a_name_of_text(self) -> None:
    """Qt marks two functions of QUuid the same way: a text is its UTF-8."""
    space = uuid.NAMESPACE_DNS
    for call, wanted in ((QUuid.createUuidV3, uuid.uuid3),
                         (QUuid.createUuidV5, uuid.uuid5)):
      with self.subTest(call=wanted):
        made = call(QUuid(str(space)), 'r\xf8d.dk')
        self.assertEqual(
            made.toString(QUuid.StringFormat.WithoutBraces),
            str(wanted(space, 'r\xf8d.dk')))


class TestPositioning(unittest.TestCase):
  """The area monitor of QtPositioning."""

  SIGNAL = '2areaEntered(QGeoAreaMonitorInfo,QGeoPositionInfo)'

  @classmethod
  def setUpClass(cls) -> None:
    """A source watches by the events of an application."""
    cls.app = application()

  def test_an_update_of_a_monitor_alone(self) -> None:
    """'requestUpdate' takes a QGeoAreaMonitorInfo; the address of another
    object was handed to Qt as one, which ended the program."""
    if 'QtPositioning' not in Rituals.getInstalledParts():
      self.skipTest('QtPositioning is not installed here')
    from cutienator.QtPositioning import QGeoAreaMonitorInfo
    from cutienator.QtPositioning import QGeoAreaMonitorSource
    from cutienator.QtPositioning import QGeoCircle, QGeoCoordinate
    source = QGeoAreaMonitorSource.createDefaultSource(None)
    if source is None:
      self.skipTest('no source of area monitors here')
    for given in (QPointF(1.5, 2.5), QObject(), QGeoCoordinate(1, 2),
                  QByteArray(b'a'), QUrl('a:b'), 'a', 3, None):
      with self.subTest(given=given):
        with self.assertRaises(TypeError):
          source.requestUpdate(given, self.SIGNAL)
    monitor = QGeoAreaMonitorInfo('here')
    monitor.setArea(QGeoCircle(QGeoCoordinate(1, 2), 50))
    self.assertIsInstance(source.requestUpdate(monitor, self.SIGNAL), bool)


class TestDevices(unittest.TestCase):
  """What a program hands on to a device of Qt, and to a closed one."""

  @classmethod
  def setUpClass(cls) -> None:
    """The sockets work by the events of an application."""
    cls.app = application()

  def test_bytes_handed_on_to_a_local_socket(self) -> None:
    """'super().writeData(data)' in a class built on QLocalSocket takes the
    bytes Qt hands over, whatever they are."""
    seen = []  # type: List[bytes]

    class Socket(QLocalSocket):
      """Notes what goes through."""

      def writeData(self, data: bytes) -> int:
        """Hands the bytes on."""
        seen.append(bytes(data))
        return super().writeData(data)

    with tempfile.TemporaryDirectory() as folder:
      server = QLocalServer()
      self.assertTrue(server.listen(os.path.join(folder, 's')))
      socket = Socket()
      socket.connectToServer(os.path.join(folder, 's'))
      self.assertTrue(wait(server.hasPendingConnections))
      other = server.nextPendingConnection()
      sent = b'a\xff\x00b'
      self.assertEqual(socket.write(sent), len(sent))
      self.assertTrue(wait(lambda: other.bytesAvailable() == len(sent)))
      self.assertEqual(bytes(other.readAll()), sent)
      self.assertEqual(seen, [sent])
      with self.assertRaises(TypeError):
        socket.writeData('abc')
      socket.abort()
      server.close()

  def _closed(self) -> list:
    """Gives closed devices, each with the functions Qt runs without a look
    whether the device is open."""
    from cutienator.QtBluetooth import QBluetoothSocket
    from cutienator.QtSerialPort import QSerialPort
    return [
        (QSerialPort(), 'writeData skipData'),
        (QSslSocket(), 'readData writeData skipData'),
        (QFile(__file__), 'readData readLineData writeData skipData'),
        (QSaveFile(__file__), 'readData readLineData writeData skipData'),
        (QProcess(), 'writeData skipData'),
        (QBuffer(), 'skipData'),
        (QBluetoothSocket(), 'skipData')]

  def test_a_closed_device(self) -> None:
    """What only an open device can do is refused of a closed one; it ended
    the program."""
    arguments = dict(
        readData=(bytearray(4), 4), readLineData=(bytearray(4), 4),
        writeData=(b'abc',), skipData=(4,))
    for device, names in self._closed():
      for name in names.split():
        with self.subTest(device=type(device).__name__, name=name):
          with self.assertRaises(ValueError):
            getattr(device, name)(*arguments[name])

  def test_a_device_open_the_other_way(self) -> None:
    """What writes is refused of a device open for reading alone, and what
    skips of one open for writing alone: the memory for it is not there
    either, and that ended the program too."""
    with tempfile.TemporaryDirectory() as folder:
      path = os.path.join(folder, 'a')
      with open(path, 'wb') as made:
        made.write(b'abc')
      file = QFile(path)
      self.assertTrue(file.open(MODE.ReadOnly))
      with self.assertRaises(ValueError):
        file.writeData(b'abc')
      self.assertEqual(file.skipData(2), 2)
      file.close()
      for device in (QFile(path), QSaveFile(path)):
        with self.subTest(device=type(device).__name__):
          self.assertTrue(device.open(MODE.WriteOnly))
          with self.assertRaises(ValueError):
            device.skipData(2)
          self.assertEqual(device.writeData(b'abc'), 3)
      with open(path, 'rb') as kept:
        self.assertEqual(kept.read(), b'')

  def test_a_name_of_a_class_of_a_program(self) -> None:
    """Qt is asked whether the device is open, not a function a class of a
    program has by that name."""

    class Port(QFile):
      """Says something of its own."""

      said = True

      def isOpen(self) -> bool:
        """Not what Qt says."""
        return self.said

    port = Port(__file__)
    with self.assertRaises(ValueError):
      port.readData(bytearray(4), 4)
    self.assertTrue(port.open(MODE.ReadOnly))
    port.said = False
    self.assertEqual(port.readData(bytearray(4), 4), 4)

  def test_an_open_device(self) -> None:
    """The same functions work on an open device."""
    with tempfile.TemporaryDirectory() as folder:
      file = QFile(os.path.join(folder, 'a'))
      self.assertTrue(file.open(MODE.ReadWrite | MODE.Unbuffered))
      self.assertEqual(file.writeData(b'a\xff\x00b\ncd'), 7)
      self.assertTrue(file.seek(0))
      memory = bytearray(3)
      self.assertEqual(file.readData(memory, 3), 3)
      self.assertEqual(memory, b'a\xff\x00')
      self.assertEqual(file.readLineData(bytearray(9), 9), 2)
      file.close()
    buffer = QBuffer()
    buffer.setData(b'abcdef')
    self.assertTrue(buffer.open(MODE.ReadOnly))
    self.assertEqual(buffer.skipData(4), 4)
    self.assertEqual(bytes(buffer.readAll()), b'ef')


class TestHistories(unittest.TestCase):
  """The pages a web page has shown, saved and loaded."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application and the one profile."""
    if 'QtWebEngineCore' not in Rituals.getInstalledParts():
      raise unittest.SkipTest('QtWebEngineCore is not installed here')
    cls.app = application()
    from cutienator.QtWebEngineCore import QWebEngineProfile
    cls.profile = QWebEngineProfile()

  def _page(self, *urls: str) -> Any:
    """Gives a new page that has shown some addresses, one by one."""
    from cutienator.QtWebEngineCore import QWebEnginePage
    page, done = QWebEnginePage(self.profile), []
    page.loadFinished.connect(done.append)
    for count, url in enumerate(urls, 1):
      page.load(QUrl(url))
      self.assertTrue(wait(lambda: len(done) >= count, 40.0))
    return page

  def test_saved_and_loaded(self) -> None:
    """'stream << page.history()' and 'stream >> other.history()'."""
    urls = ['data:text/html,one', 'data:text/html,two']
    page = self._page(*urls)
    for order in QDataStream.ByteOrder:
      with self.subTest(order=order):
        data = QByteArray()
        stream = QDataStream(data, MODE.WriteOnly)
        stream.setByteOrder(order)
        self.assertIs(stream << page.history(), stream)
        self.assertGreater(data.size(), 12)
        other = self._page()
        self.assertEqual(other.history().count(), 0)
        stream = QDataStream(data, MODE.ReadOnly)
        stream.setByteOrder(order)
        self.assertIs(stream >> other.history(), stream)
        self.assertEqual(stream.status(), QDataStream.Status.Ok)
        self.assertTrue(wait(lambda: other.history().count() == 2))
        self.assertEqual(
            [each.url().toString() for each in other.history().items()],
            urls)
        self.assertEqual(other.history().currentItemIndex(), 1)

  def test_the_page_is_gone(self) -> None:
    """The history of a page Qt has removed is neither saved nor
    loaded."""
    page = self._page()
    history = page.history()
    remove(page)
    with self.assertRaises(RuntimeError):
      QDataStream(QByteArray(), MODE.WriteOnly) << history
    with self.assertRaises(RuntimeError):
      QDataStream(QByteArray(), MODE.ReadOnly) >> history

  def test_a_stream_of_something_else(self) -> None:
    """What was never a history leaves the history as it is and says so by
    the status of the stream; a count or a place no saved history has ended
    the program."""
    page = self._page('data:text/html,one')
    for numbers in ((), (1,), (4,), (4, 1), (4, -1, 0), (4, 0, 0),
                    (4, 1, 0), (4, 1, 1), (4, 1, -2), (4, 500000000, 0)):
      with self.subTest(numbers=numbers):
        data = QByteArray()
        stream = QDataStream(data, MODE.WriteOnly)
        for number in numbers:
          stream << number
        stream = QDataStream(data, MODE.ReadOnly)
        stream >> page.history()
        self.assertNotEqual(stream.status(), QDataStream.Status.Ok)
        self.assertEqual(page.history().count(), 1)

  def test_a_damaged_history(self) -> None:
    """A page of a saved history whose state is empty inside, or whose
    referrer has a policy there is not, ended the program. Now the history
    stays as it is, and the status of the stream says so."""
    page = self._page('data:text/html,one')
    data = QByteArray()
    QDataStream(data, MODE.WriteOnly) << page.history()
    whole = bytes(data)

    def after(place: int) -> int:
      """Gives where the text beginning at a place ends."""
      size, = struct.unpack_from('>I', whole, place)
      return place + 4 + (0 if size == 2 ** 32 - 1 else size)

    state = after(after(12))
    policy = after(after(state) + 5)
    self.assertEqual(struct.unpack_from('<i', whole, state + 4)[0],
                     after(state) - state - 8)
    corrupt = QDataStream.Status.ReadCorruptData
    for what, place, put, status in (
        ('an empty state', state + 12, bytes(4), corrupt),
        ('a policy too high', policy, struct.pack('>i', 9), corrupt),
        ('a policy below 0', policy, struct.pack('>i', -1), corrupt),
        ('a text too long', state, b'\x7f\xff\xff\xff',
         QDataStream.Status.ReadPastEnd),
        ('nothing wrong', policy, struct.pack('>i', 8),
         QDataStream.Status.Ok)):
      with self.subTest(what=what):
        damaged = bytearray(whole)
        damaged[place:place + 4] = put
        other = self._page()
        stream = QDataStream(QByteArray(bytes(damaged)), MODE.ReadOnly)
        stream >> other.history()
        self.assertEqual(stream.status(), status)
        wait(lambda: other.history().count(), 0.2)
        self.assertEqual(
            other.history().count(), int(what == 'nothing wrong'))
        self.assertEqual(stream.atEnd(), what == 'nothing wrong')

  def test_a_long_history(self) -> None:
    """A history of more bytes than are looked at first is loaded whole."""
    page = self._page('data:text/html,' + 70000 * 'a')
    data = QByteArray()
    QDataStream(data, MODE.WriteOnly) << page.history()
    self.assertGreater(data.size(), 1 << 16)
    other = self._page()
    stream = QDataStream(data, MODE.ReadOnly)
    stream >> other.history()
    self.assertEqual(stream.status(), QDataStream.Status.Ok)
    self.assertTrue(wait(lambda: other.history().count() == 1))

  def test_nothing_else_is_a_stream(self) -> None:
    """Only a QDataStream writes and reads a history."""
    history = self._page().history()
    for other in (3, 'a', QObject()):
      with self.subTest(other=other):
        with self.assertRaises(TypeError):
          other << history
        with self.assertRaises(TypeError):
          other >> history


class TestFrames(unittest.TestCase):
  """The frames of the CAN bus."""

  @classmethod
  def setUpClass(cls) -> None:
    """Skips the tests where QtSerialBus is not installed."""
    if 'QtSerialBus' not in Rituals.getInstalledParts():
      raise unittest.SkipTest('QtSerialBus is not installed here')

  def test_which_message_a_frame_was(self) -> None:
    """'processor.parseFrame(frame).uniqueId' is the number of the message
    the frame was."""
    from cutienator.QtCore import QSysInfo
    from cutienator.QtSerialBus import QCanBusFrame, QCanFrameProcessor
    from cutienator.QtSerialBus import QCanMessageDescription
    from cutienator.QtSerialBus import QCanUniqueIdDescription, QtCanBus
    message, place = QCanMessageDescription(), QCanUniqueIdDescription()
    message.setSize(1)
    message.setUniqueId(0x123)
    place.setSource(QtCanBus.DataSource.FrameId)
    place.setBitLength(11)
    place.setEndian(QSysInfo.Endian.LittleEndian)
    processor = QCanFrameProcessor()
    processor.setUniqueIdDescription(place)
    processor.setMessageDescriptions([message])
    result = processor.parseFrame(QCanBusFrame(0x123, b'\x2a'))
    self.assertEqual(processor.errorString(), '')
    self.assertEqual(result.uniqueId, 0x123)
    self.assertIs(type(result.uniqueId), int)

  def test_the_number_is_written(self) -> None:
    """The member is written as in C++, a number of 32 bits alone."""
    from cutienator.QtSerialBus import QCanFrameProcessor, QtCanBus
    result = QCanFrameProcessor.ParseResult()
    for number in (7, 2 ** 32 - 1, 0):
      result.uniqueId = number
      self.assertEqual(result.uniqueId, number)
    for given, error in (
        (-1, OverflowError), (2 ** 32, OverflowError), (True, TypeError),
        ('1', TypeError), (1.0, TypeError), (None, TypeError),
        (QtCanBus.DataFormat.Float, TypeError)):
      with self.subTest(given=given):
        with self.assertRaises(error):
          result.uniqueId = given
    self.assertEqual(result.uniqueId, 0)


class TestRanges(unittest.TestCase):
  """The ranges of bytes a request asks for."""

  def test_a_range_of_numbers(self) -> None:
    """'QHttpHeaderRangeSpec(0, 499)', as C++'s '{0, 499}'."""
    for given, start, end in (
        ((0, 499), 0, 499), ((500, None), 500, None), ((None, 5), None, 5),
        ((7,), 7, None), ((None, None), None, None),
        ((-1, 2 ** 63 - 1), -1, 2 ** 63 - 1)):
      with self.subTest(given=given):
        spec = QHttpHeaderRangeSpec(*given)
        self.assertEqual((spec.start, spec.end), (start, end))
    self.assertTrue(QHttpHeaderRangeSpec(1, 5).isValid())
    self.assertFalse(QHttpHeaderRangeSpec(5, 1).isValid())

  def test_a_range_is_changed(self) -> None:
    """'start' and 'end' are written, with None for none."""
    spec = QHttpHeaderRangeSpec()
    spec.start, spec.end = 3, 9
    self.assertEqual(spec, QHttpHeaderRangeSpec(3, 9))
    spec.end = None
    self.assertEqual((spec.start, spec.end), (3, None))
    for given, error in (('3', TypeError), (3.5, TypeError),
                         (2 ** 63, OverflowError),
                         (-2 ** 63 - 1, OverflowError)):
      with self.subTest(given=given):
        with self.assertRaises(error):
          spec.start = given
        with self.assertRaises(error):
          spec.end = given
        with self.assertRaises(error):
          QHttpHeaderRangeSpec(given, 5)
    self.assertEqual((spec.start, spec.end), (3, None))

  def test_a_set_of_ranges(self) -> None:
    """A set is made of a list, and a list stands for one."""
    specs = [QHttpHeaderRangeSpec(0, 499), QHttpHeaderRangeSpec(500, None)]
    for given in (specs, tuple(specs), [(0, 499), (500, None)]):
      with self.subTest(given=given):
        self.assertEqual(QHttpHeaderRangeSet(given).ranges(), specs)
        headers = QHttpHeaders()
        headers.setRangeValues(given)
        self.assertEqual(headers.rangeValues().ranges(), specs)
        self.assertEqual(
            bytes(headers.value(QHttpHeaders.WellKnownHeader.Range)),
            b'bytes=0-499, 500-')
    self.assertEqual(QHttpHeaderRangeSet([]).ranges(), [])

  def test_no_ranges(self) -> None:
    """A list of anything else is refused."""
    for given in ([1, 2], ['0-499'], [(1, 2, 3)], 'bytes=0-499', 3):
      with self.subTest(given=given):
        with self.assertRaises(TypeError):
          QHttpHeaderRangeSet(given)
        with self.assertRaises(TypeError):
          QHttpHeaders().setRangeValues(given)


class TestFilledLists(unittest.TestCase):
  """Lists a program hands over for Qt to fill."""

  @classmethod
  def setUpClass(cls) -> None:
    """The engine of QML needs an application."""
    cls.app = application()

  def test_the_authorities_of_a_certificate(self) -> None:
    """'importPkcs12' fills a QList[QSslCertificate], which it took as an
    address alone."""
    if not QSslSocket.supportsSsl():
      self.skipTest('no OpenSSL here')
    device = QBuffer()
    device.setData(base64.b64decode(PKCS12))
    key, leaf = QSslKey(), QSslCertificate()
    others = QList[QSslCertificate]()
    device.open(MODE.ReadOnly)
    self.assertTrue(QSslCertificate.importPkcs12(
        device, key, leaf, others, b'x'))
    self.assertFalse(key.isNull())
    named = QSslCertificate.SubjectInfo.CommonName
    self.assertEqual([*leaf.subjectInfo(named)], ['cutie leaf'])
    self.assertEqual(len(others), 1)
    self.assertEqual([*others[0].subjectInfo(named)], ['cutie root'])
    for given in ([], 0, 1, 'a', QList[QUrl]()):
      with self.subTest(given=given):
        device.seek(0)
        with self.assertRaises(TypeError):
          QSslCertificate.importPkcs12(device, key, leaf, given, b'x')
        with self.assertRaises(TypeError):
          QSslCertificate.importPkcs12(device, key, leaf, given)

  def test_why_a_plugin_failed(self) -> None:
    """'engine.importPlugin' fills a QList[QQmlError]."""
    if 'QtQml' not in Rituals.getInstalledParts():
      self.skipTest('QtQml is not installed here')
    from cutienator.QtQml import QQmlEngine, QQmlError
    engine, errors = QQmlEngine(), QList[QQmlError]()
    path = '/nowhere/libx.so'
    self.assertFalse(engine.importPlugin(path, 'X', errors))
    self.assertEqual(len(errors), 1)
    self.assertNotEqual(errors[0].description(), '')
    self.assertFalse(engine.importPlugin(path, 'X', None))
    for given in ([], 0, 1, 'a', QList[QUrl]()):
      with self.subTest(given=given):
        with self.assertRaises(TypeError):
          engine.importPlugin(path, 'X', given)

  def test_where_a_script_failed(self) -> None:
    """'engine.evaluate' fills a QStringList with the calls that led to an
    error; it took an int as the address of one."""
    if 'QtQml' not in Rituals.getInstalledParts():
      self.skipTest('QtQml is not installed here')
    from cutienator.QtQml import QJSEngine
    engine, calls = QJSEngine(), QStringList()
    code = 'function f() { throw new Error("x") }\nf()'
    engine.evaluate(code, 'a.js', 1, calls)
    self.assertEqual(len(calls), 2)
    self.assertTrue(calls[0].startswith('f:1:'), calls[0])
    self.assertEqual(engine.evaluate('1 + 1', 'a.js', 1, None).toInt(), 2)
    for given in ([], 0, 1, 'a'):
      with self.subTest(given=given):
        with self.assertRaises(TypeError):
          engine.evaluate(code, 'a.js', 1, given)


if __name__ == '__main__':
  unittest.main()
