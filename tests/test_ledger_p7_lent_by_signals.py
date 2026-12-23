"""
TestLedgerP7LentBySignals tests the signals of Qt that hand a function an
object of Qt's own, to change or to answer: the 'QSqlRecord &' of
'QSqlTableModel.beforeInsert', the request of 'QWebEnginePage.
newWindowRequested', the 'QAuthenticator *' of a socket and the event of
'QPointingDevice.grabChanged'. Until 2026-12-17 they were refused, or ended
the program where it had brought in the class (the ledger's P7).

The servers of these tests are their own, on this computer's own address, and
the web profile is off the record: nothing is written into the folders of the
user.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import base64
import gc
import http.server
import os
import sys
import threading
import time
from typing import TYPE_CHECKING
from unittest import SkipTest, mock

from worktoy.work_test import BaseTest

from cutienator.cute import CuteMixin, Signal
from cutienator.occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List


class _Proxy(http.server.BaseHTTPRequestHandler):
  """Lets through who gives the name 'me' and the password 'secret'."""

  protocol_version = 'HTTP/1.1'

  def do_CONNECT(self) -> None:
    """Answers one question of a socket."""
    given = self.headers.get('Proxy-Authorization', '')
    known = bool(given) and (
        base64.b64decode(given.split()[-1]) == b'me:secret')
    self.send_response(200 if known else 407)
    if not known:
      self.send_header('Proxy-Authenticate', 'Basic realm="a place"')
      self.send_header('Content-Length', '0')
    self.end_headers()

  def log_message(self, *args: Any) -> None:
    """Says nothing."""


class TestLedgerP7LentBySignals(BaseTest):
  """Tests of what a signal lends the function connected to it."""

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  HELPERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests, able to show web pages where the
    web engine is here."""
    if 'QtGui' not in Rituals.getInstalledParts():
      raise SkipTest('QtGui is not installed here')
    os.environ.setdefault('QTWEBENGINE_DISABLE_SANDBOX', '1')
    os.environ.setdefault('QTWEBENGINE_CHROMIUM_FLAGS', '--disable-gpu')
    from cutienator.QtCore import QCoreApplication
    from cutienator.QtGui import QGuiApplication
    cls.app = QCoreApplication.instance()
    if cls.app is None:
      if 'QtWebEngineQuick' in Rituals.getInstalledParts():
        from cutienator import QtWebEngineQuick
        QtWebEngineQuick.initialize()
      cls.app = QGuiApplication(sys.argv[:1])
    if not isinstance(cls.app, QGuiApplication):
      raise SkipTest('another test made another application')

  def setUp(self) -> None:
    """What the functions connected note."""
    self.seen = []  # type: List[Any]
    self.tables = 0

  @staticmethod
  def _wait(until: Callable[[], Any], seconds: float = 30.0) -> Any:
    """Lets Qt work until 'until' gives something true, or the time is
    up."""
    from cutienator.QtCore import QCoreApplication
    end = time.monotonic() + seconds
    while not until() and time.monotonic() < end:
      QCoreApplication.processEvents()
      time.sleep(0.004)
    return until()

  def _table(self) -> Any:
    """A model on an empty table in memory."""
    if 'QtSql' not in Rituals.getInstalledParts():
      raise SkipTest('QtSql is not installed here')
    from cutienator.QtSql import QSqlDatabase, QSqlQuery, QSqlTableModel
    if not QSqlDatabase.isDriverAvailable('QSQLITE'):
      raise SkipTest("no driver 'QSQLITE' here")
    self.tables += 1
    base = QSqlDatabase.addDatabase('QSQLITE', 'p7 %d' % self.tables)
    base.setDatabaseName(':memory:')
    self.assertTrue(base.open())
    query = QSqlQuery(base)
    self.assertTrue(query.exec('create table t (id integer, word text)'))
    model = QSqlTableModel(None, base)
    model.setTable('t')
    self.assertTrue(model.select())
    return model

  def _add(self, model: Any, number: int) -> str:
    """Puts a row into the table, and gives the word the table has in it."""
    self.assertTrue(model.insertRow(0))
    model.setData(model.index(0, 0), number)
    self.assertTrue(model.submitAll())
    model.setFilter('id = %d' % number)
    self.assertTrue(model.select())
    word = model.data(model.index(0, 1)).value()
    model.setFilter('')
    self.assertTrue(model.select())
    return word

  def _page(self) -> Any:
    """A web page that shows something, and another one, empty."""
    if 'QtWebEngineCore' not in Rituals.getInstalledParts() or (
        'QtWebEngineQuick' not in Rituals.getInstalledParts()):
      raise SkipTest('the web engine is not installed here')
    from cutienator.QtWebEngineCore import QWebEnginePage, QWebEngineProfile
    from cutienator.QtWebEngineCore import QWebEngineSettings
    profile = QWebEngineProfile()
    page, other = QWebEnginePage(profile), QWebEnginePage(profile)
    page.settings().setAttribute(
        QWebEngineSettings.WebAttribute.JavascriptCanOpenWindows, True)
    page.setHtml('<title>a</title>')
    self.assertTrue(self._wait(lambda: page.title() == 'a'))
    return profile, page, other

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  A PLAIN REFERENCE  # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_insert(self) -> None:
    """The function writes into the record before Qt puts it into the
    table."""
    model = self._table()

    def fill(*args: Any) -> None:
      """Writes the word."""
      args[-1].setValue('word', 'filled')
      args[-1].setGenerated('word', True)

    for signal in (model.beforeInsert, model.primeInsert):
      signal.connect(fill)
      self.assertEqual(self._add(model, 10 + len(self.seen)), 'filled')
      signal.disconnect(fill)
      self.seen.append(signal)
    self.assertEqual(self._add(model, 20), '')

  def test_update(self) -> None:
    """The function changes what a row becomes; it may take fewer arguments
    than the signal hands over."""
    model = self._table()
    self._add(model, 1)
    model.beforeUpdate.connect(
        lambda row, record: record.setValue('word', 'not %s' % (
            record.value('word').value())))
    model.beforeUpdate.connect(self.seen.append)
    model.setData(model.index(0, 1), 'new')
    self.assertTrue(model.submitAll())
    self.assertTrue(model.select())
    self.assertEqual(model.data(model.index(0, 1)).value(), 'not new')
    self.assertEqual(self.seen, [0])

  def test_each_function_sees_the_change_before(self) -> None:
    """Two functions and the signal of another object are handed the same
    record, one after the other."""
    model, other = self._table(), self._table()
    other.beforeInsert.connect(
        lambda record: record.setValue('word', 'a'))
    model.beforeInsert.connect(other.beforeInsert)

    def more(record: Any) -> None:
      """Writes after what is there."""
      record.setValue('word', record.value('word').value() + 'b')
      record.setGenerated('word', True)

    model.beforeInsert.connect(more)
    self.assertEqual(self._add(model, 1), 'ab')

  def test_kept_record(self) -> None:
    """A record a program keeps is its own from then on, also where the
    function raised; nothing is copied where nothing is kept."""
    model = self._table()
    real, names = CuteMixin._standAlone, []  # type: Any, List[str]

    def note(record: Any, name: str) -> None:
      """Notes each copy."""
      names.append(name)
      real(record, name)

    def read(record: Any) -> None:
      """Reads alone."""
      self.assertEqual(record.count(), 2)

    with mock.patch.object(CuteMixin, '_standAlone', note):
      model.beforeInsert.connect(read)
      self._add(model, 1)
      self.assertEqual(names, [])
      model.beforeInsert.connect(self.seen.append)
      self._add(model, 2)
      self._add(model, 3)
      self.assertEqual(names, ['beforeInsert'] * 2)
    model.beforeInsert.disconnect()

    def bad(record: Any) -> None:
      """Keeps the record and raises."""
      self.seen.append(record)
      raise ValueError('mine')

    model.beforeInsert.connect(bad)
    model.insertRow(0)
    model.setData(model.index(0, 0), 4)
    with self.assertRaises(ValueError):
      model.submitAll()
    del model
    gc.collect()
    self.assertEqual(
        [one.value('id').value() for one in self.seen], [2, 3, 4])
    self.seen[0].setValue('id', 7)
    self.assertEqual(
        [one.value('id').value() for one in self.seen], [7, 3, 4])

  def test_record_of_the_program(self) -> None:
    """A signal a program sends hands over the program's own object, which
    stays what it is."""
    from cutienator.QtSql import QSqlRecord
    model, record = self._table(), QSqlRecord()
    model.beforeInsert.connect(self.seen.append)
    model.beforeInsert.emit(record)
    self.assertIs(self.seen[0], record)
    self.assertTrue(record.isEmpty())

  def test_ways_to_connect(self) -> None:
    """By the types in brackets, in the body of a class, and by a method;
    with a queued connection, for which Qt keeps nothing lent, it is
    refused."""
    from cutienator.QtCore import Qt
    model = self._table()
    from cutienator.QtSql import QSqlRecord, QSqlTableModel
    for form in (QSqlRecord, 'QSqlRecord &', 'QSqlRecord&'):
      model.beforeInsert[form].connect(self.seen.append)
    with self.assertRaises(KeyError):
      model.beforeInsert['QString'].connect(self.seen.append)
    self._add(model, 1)
    self.assertEqual(len(self.seen), 3)
    self.assertTrue(model.beforeInsert.disconnect(self.seen.append))
    kinds = Qt.ConnectionType
    with self.assertRaises(ValueError):
      model.beforeInsert.connect(self.seen.append, kinds.QueuedConnection)
    model.beforeInsert.connect(self.seen.append, kinds.DirectConnection)
    self._add(model, 2)
    self.assertEqual(len(self.seen), 4)
    seen = self.seen

    class Own(QSqlTableModel):
      """Connects in its body."""

      @QSqlTableModel.beforeInsert.connect
      def fill(self, record: Any) -> None:
        """Notes the class of what it is handed."""
        seen.append(type(record))

    own = Own()
    own.beforeInsert.emit(QSqlRecord())
    self.assertIs(seen[-1], QSqlRecord)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WEB PAGES  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_new_window(self) -> None:
    """Another page shows the window a page opens, twice: Qt makes the second
    request where the first one was."""
    profile, page, other = self._page()

    def opened(request: Any) -> None:
      """Has the other page show it."""
      from cutienator.QtWebEngineCore import QWebEngineNewWindowRequest
      self.assertIsInstance(request, QWebEngineNewWindowRequest)
      self.assertEqual(request.requestedUrl().toString(), 'about:blank')
      request.openIn(other)
      self.seen.append(request)

    page.newWindowRequested.connect(opened)
    for title in ('new', 'newer'):
      page.runJavaScript(
          'window.open("about:blank").document.title = "%s"' % title)
      self.assertTrue(self._wait(lambda: other.title() == title))
    self.assertEqual(len(self.seen), 2)
    for request in self.seen:
      with self.assertRaises(RuntimeError):
        request.requestedUrl()
    self.assertIsNotNone(profile)

  def test_navigation(self) -> None:
    """A page goes where the function lets it go."""
    from cutienator.QtCore import QUrl
    profile, page, _ = self._page()

    def asked(request: Any) -> None:
      """Refuses one address."""
      self.seen.append(request.url().toString())
      if 'stop' in self.seen[-1]:
        request.reject()

    page.navigationRequested.connect(asked)
    for word in ('stop', 'go'):
      page.setUrl(QUrl('data:text/html,<title>%s</title>' % word))
      self.assertTrue(self._wait(
          lambda: any(word in one for one in self.seen)))
    self.assertTrue(self._wait(lambda: page.title() == 'go'))
    self.assertEqual(len(self.seen), 2)
    self.assertIsNotNone(profile)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  AUTHENTICATORS # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_proxy_of_a_socket(self) -> None:
    """The function gives a proxy the name and the password it wants, and
    what it keeps is its own."""
    if 'QtNetwork' not in Rituals.getInstalledParts():
      raise SkipTest('QtNetwork is not installed here')
    from cutienator.QtNetwork import QNetworkProxy, QTcpSocket
    server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), _Proxy)
    self.addCleanup(server.server_close)
    self.addCleanup(server.shutdown)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    socket = QTcpSocket()
    socket.setProxy(QNetworkProxy(
        QNetworkProxy.ProxyType.HttpProxy, '127.0.0.1',
        server.server_address[1]))

    def give(proxy: Any, authenticator: Any) -> None:
      """Gives both."""
      self.assertEqual(authenticator.realm(), 'a place')
      authenticator.setUser('me')
      authenticator.setPassword('secret')
      self.seen.append(authenticator)

    ended = []  # type: List[Any]
    socket.proxyAuthenticationRequired.connect(give)
    socket.connected.connect(lambda: ended.append('connected'))
    socket.errorOccurred.connect(ended.append)
    socket.connectToHost('example.test', 80)
    self.assertTrue(self._wait(lambda: ended))
    self.assertEqual(ended, ['connected'])
    self.assertEqual(self.seen[0].user(), 'me')

  def test_visitor_of_a_web_socket(self) -> None:
    """A server lets a visitor in, or not, by where it comes from."""
    if 'QtWebSockets' not in Rituals.getInstalledParts():
      raise SkipTest('QtWebSockets is not installed here')
    from cutienator.QtCore import QUrl
    from cutienator.QtNetwork import QHostAddress
    from cutienator.QtWebSockets import QWebSocket, QWebSocketServer
    server = QWebSocketServer(
        'here', QWebSocketServer.SslMode.NonSecureMode)
    self.assertTrue(server.listen(QHostAddress('127.0.0.1'), 0))

    def ask(visitor: Any) -> None:
      """Lets one in alone."""
      visitor.setAllowed(visitor.origin() == 'friend')
      self.seen.append(visitor)

    server.originAuthenticationRequired.connect(ask)
    for origin, wanted in (('friend', 'in'), ('foe', 'out')):
      ended = []  # type: List[str]
      client = QWebSocket(origin)
      client.connected.connect(lambda: ended.append('in'))
      client.disconnected.connect(lambda: ended.append('out'))
      client.open(QUrl('ws://127.0.0.1:%d' % server.serverPort()))
      self.assertTrue(self._wait(lambda: ended))
      self.assertEqual(ended[0], wanted)
      client.abort()
    self.assertEqual([one.origin() for one in self.seen],
                     ['friend', 'foe'])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  EVENTS AND ADDRESSES # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_event_by_its_address(self) -> None:
    """An event is the one Qt has, of its own class, and None where there is
    none. One Qt made is over after the call."""
    from cutienator.QtCore import QEvent, QPointF, Qt
    from cutienator.QtGui import QEventPoint, QMouseEvent, QPointingDevice
    device = QPointingDevice.primaryPointingDevice()
    device.grabChanged.connect(lambda *args: self.seen.append(args))
    at, left = QPointF(1, 2), Qt.MouseButton.LeftButton
    event = QMouseEvent(QEvent.Type.MouseButtonPress, at, at, at, left, left,
                        Qt.KeyboardModifier.NoModifier)
    point = QEventPoint(3, QEventPoint.State.Pressed, at, at)
    taken = QPointingDevice.GrabTransition.GrabPassive
    device.grabChanged.emit(self.app, taken, event, point)
    device.grabChanged.emit(None, taken, None, point)
    device.grabChanged.disconnect()
    first, second = self.seen
    self.assertIs(first[0], self.app)
    self.assertIs(first[1], taken)
    self.assertIs(first[2], event)
    self.assertEqual(first[3].id(), 3)
    self.assertEqual(second[0::2], (None, None))
    self.assertIs(event.type(), QEvent.Type.MouseButtonPress)

  def test_event_is_over_after_the_call(self) -> None:
    """What '_callLent' lends as an event raises after the call, and the
    function is told which signal lent it."""
    from cutienator.QtCore import QEvent
    event = QEvent(QEvent.Type.User)
    address = event.uglySide.getAddress()
    lender = lambda place, sides: CuteMixin._cuteOfLent(
        'address', QEvent, place, sides)
    with mock.patch.object(Signal, '_argumentAt', return_value=address):
      event.uglySide.endLoan('the test hands it over anew')
      Signal._callLent(self.seen.append, (None,), 64,
                       {0: lender, None: 'moved'})
    with self.assertRaisesRegex(RuntimeError, "lent it to 'moved'"):
      self.seen[0].type()

  def test_address_of_a_list(self) -> None:
    """What no cute class stands for is handed as its address, as the
    function of the same name gives it."""
    if 'QtGraphs' not in Rituals.getInstalledParts():
      raise SkipTest('QtGraphs is not installed here')
    from cutienator.QtGraphs import QCustom3DVolume
    volume = QCustom3DVolume()
    volume.textureDataChanged.connect(self.seen.append)
    volume.textureDataChanged.emit(0x10000)
    volume.textureDataChanged.emit(None)
    self.assertEqual(self.seen, [0x10000, 0])
