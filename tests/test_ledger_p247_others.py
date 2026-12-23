"""
Ledger P247: calls with plain arguments that ended the program, in Qt
Designer, Network, Network Authorization, QML, Quick, Remote Objects, SCXML,
Sensors, Spatial Audio and SQL. Each refuses now what Qt would read through,
and does as before what it did.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import os
import subprocess
import sys
import tempfile
import types
from typing import Any, Callable, Dict, Optional
from unittest import TestCase

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.QtCore import QBuffer, QByteArray, QIODevice  # NOQA
from cutienator.QtCore import QByteArrayView, QObject  # NOQA
from cutienator.QtCore import QCoreApplication, QEvent  # NOQA
from cutienator.QtCore import QDateTime, QElapsedTimer  # NOQA
from cutienator.QtCore import QMetaObject, QSize, QSizeF, Qt  # NOQA
from cutienator.QtCore import QXmlStreamReader  # NOQA
from cutienator.QtCore import QStringListModel, QUrl, QVariant  # NOQA
from cutienator.QtGui import QColor, QTextDocument  # NOQA
from cutienator.QtWidgets import QApplication, QPushButton  # NOQA
from cutienator.QtWidgets import QWidget  # NOQA
from cutienator.occult import Rituals  # NOQA

SCXML = b"""<scxml xmlns="http://www.w3.org/2005/07/scxml" version="1.0"
 datamodel="null" initial="red"><state id="red"/></scxml>"""

#  The parts of Qt Designer a program writes, with nothing in them: run in a
#  process with a home of its own, as a QDesignerIntegration writes a file
#  there as it goes.
DESIGNER = """
from cutienator.QtCore import QObject, QVariant
from cutienator.QtDesigner import *
from cutienator.QtWidgets import QApplication
app = QApplication(['x'])

def refuses(call, *args):
  try:
    call(*args)
  except RuntimeError:
    return
  raise SystemExit('%r was not refused' % (call,))

core = QDesignerFormEditorInterface()
refuses(core.pluginInstances)
made = QDesignerIntegration(core)
assert core.integration() is made and made.core() is core
watcher = QDesignerIntegration.ResourceFileWatcherBehaviour
refuses(made.setResourceFileWatcherBehaviour,
        watcher.ReloadResourceFileSilently)
made.setResourceFileWatcherBehaviour(made.resourceFileWatcherBehaviour())
for call, args in ((made.updateSelection, ()), (made.contextHelpId, ()),
                   (made.updateActiveFormWindow, (None,)),
                   (made.resetProperty, ('a',)),
                   (made.removeDynamicProperty, ('a',)),
                   (made.addDynamicProperty, ('a', QVariant(1))),
                   (made.updateProperty, ('a', QVariant(1))),
                   (made.updateProperty, ('a', QVariant(1), True))):
  refuses(call, *args)
refuses(QDesignerNewFormWidgetInterface.createNewFormWidget, core)
QDesignerIntegration.initializePlugins(core)
made.setFeatures(made.features())
print('SEEN', flush=True)
"""


def _whole(
    base: type,
    word: str,
    written: Optional[Dict[str, Callable]] = None,
) -> type:
  """A class built on one of Qt that writes each abstract method of it: as
  given here, or doing nothing."""
  missing = type.__getattribute__(base, '__missing_implementations__')

  def body(space: Any) -> None:
    """Writes the functions into the body of the class."""
    for one in sorted({name.partition('(')[0] for name in missing}):
      function = (written or dict()).get(one, lambda self, *_: None)
      function.__name__ = one
      space[one] = function

  return types.new_class(word, (base,), exec_body=body)


class TestPlainArguments(TestCase):
  """What each says now, or does."""

  @classmethod
  def setUpClass(cls) -> None:
    """There is one application."""
    cls.app = QApplication.instance() or QApplication([])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _part(self, name: str) -> Any:
    """A part of Qt; the test is over where it is not here."""
    if name not in Rituals.getInstalledParts():
      self.skipTest('%s is not here' % name)
    return __import__('cutienator.%s' % name, fromlist=['x'])

  def _refuse(self, call: Callable, *args: Any) -> None:
    """The call is refused for what it is handed."""
    with self.subTest(call=str(call), args=str(args)):
      with self.assertRaises(TypeError):
        call(*args)

  def _unready(self, call: Callable, *args: Any) -> None:
    """The call is refused for what the object has not got."""
    with self.subTest(call=str(call), args=str(args)):
      with self.assertRaises(RuntimeError):
        call(*args)

  @staticmethod
  def _open(data: bytes) -> QBuffer:
    """A device with these bytes, open for reading."""
    device = QBuffer()
    device.setData(QByteArray(data))
    device.open(QIODevice.OpenModeFlag.ReadOnly)
    return device

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  TESTS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_designer_forms(self) -> None:
    """No widget to save, to look in, and no resources."""
    package = self._part('QtDesigner')
    builder, device = package.QFormBuilder(), QBuffer()
    device.open(QIODevice.OpenModeFlag.ReadWrite)
    self._refuse(builder.save, device, None)
    top = QWidget()
    top.setObjectName('top')
    button = QPushButton(top)
    button.setObjectName('press')
    builder.save(device, top)
    self.assertIn(b'press', bytes(device.data()))
    self._refuse(package.QFormBuilder.widgetByName, None, 'press')
    self.assertIs(package.QFormBuilder.widgetByName(top, 'press'), button)
    self._refuse(package.QDesignerIntegration, None)
    self._refuse(package.QDesignerIntegration.initializePlugins, None)
    self._refuse(package.QDesignerIntegrationInterface, None)
    editor = package.QDesignerFormEditorInterface()
    self._refuse(editor.setSettingsManager, None)
    with self.assertRaises(ValueError):
      editor.setGradientManager(300)
    editor.setGradientManager(None)
    self._refuse(
        package.QDesignerNewFormWidgetInterface.createNewFormWidget, None)
    manager = package.QExtensionManager()
    self._refuse(manager.registerExtensions, None, 'a')
    manager.registerExtensions(package.QExtensionFactory(manager), 'a')
    self.assertIsNone(manager.extension(top, 'a'))

  def test_designer_editor(self) -> None:
    """An editor with nothing in it, and what works on it."""
    self._part('QtDesigner')
    with tempfile.TemporaryDirectory() as home:
      environment = dict(
          os.environ, HOME=home, XDG_DATA_HOME=home, XDG_CONFIG_HOME=home,
          PYTHONPATH=os.pathsep.join(map(os.path.abspath, sys.path)))
      ran = subprocess.run(
          [sys.executable, '-B', '-c', DESIGNER], capture_output=True,
          env=environment, cwd=home, timeout=100)
    said = ran.stderr.decode('utf-8', 'replace')[-2000:]
    self.assertIn(b'SEEN', ran.stdout, said)
    self.assertEqual(ran.returncode, 0, said)

  def test_designer_widget_database(self) -> None:
    """Entries at their places alone, and none that is none."""
    package = self._part('QtDesigner')
    Entry = _whole(
        package.QDesignerWidgetDataBaseItemInterface, 'Entry',
        dict(name=lambda self: 'QObject', isCustom=lambda self: True,
             isContainer=lambda self: False))
    entries = [Entry() for _ in range(3)]
    held = package.QDesignerWidgetDataBaseInterface()
    self._refuse(held.append, None)
    self._refuse(held.insert, 0, None)
    for place in (1, -1, 300, -300):
      with self.assertRaises(IndexError):
        held.insert(place, entries[0])
    self.assertEqual(held.count(), 0)
    self.assertFalse(held.isCustom(QObject()))
    held.insert(0, entries[0])
    held.insert(1, entries[1])
    held.append(entries[2])
    self.assertEqual(held.count(), 3)
    self.assertIs(held.item(1), entries[1])
    self.assertEqual(held.indexOfClassName('QObject'), 0)
    self.assertEqual(held.indexOfClassName('a'), -1)
    self.assertEqual(held.indexOfObject(QObject()), 0)
    self.assertTrue(held.isCustom(QObject()))
    self.assertFalse(held.isContainer(QObject()))
    with self.assertRaises(IndexError):
      held.item(3)

  def test_http_headers(self) -> None:
    """Headers that hold nothing have no value of any kind."""
    package = self._part('QtNetwork')
    headers = package.QHttpHeaders()
    known = package.QHttpHeaders.WellKnownHeader
    for name in ('age', '', known.Age):  # type: Any
      self.assertIsNone(headers.intValue(name))
      self.assertIsNone(headers.dateTimeValue(name))
    headers.append(known.Age, '12')
    headers.append(known.Date, 'Tue, 15 Nov 1994 08:12:31 GMT')
    self.assertEqual(headers.intValue('age'), 12)
    self.assertEqual(headers.intValue(known.Age), 12)
    self.assertIsInstance(headers.dateTimeValue(known.Date), QDateTime)
    self.assertEqual(headers.dateTimeValue('date').date().year(), 1994)

  def test_proxy_headers(self) -> None:
    """A proxy just made has no headers, as any that is not of HTTP."""
    package = self._part('QtNetwork')
    known = package.QNetworkRequest.KnownHeaders.UserAgentHeader
    name = QByteArray(b'X-One')
    proxy = package.QNetworkProxy()
    for kind in (None, package.QNetworkProxy.ProxyType.Socks5Proxy,
                 package.QNetworkProxy.ProxyType.HttpProxy):
      if kind is not None:
        proxy.setType(kind)
      self.assertFalse(proxy.hasRawHeader(name))
      self.assertEqual(bytes(proxy.rawHeader(name)), b'')
      self.assertEqual(len(proxy.rawHeaderList()), 0)
      self.assertFalse(proxy.header(known).isValid())
      self.assertTrue(proxy.headers().isEmpty())
    proxy.setRawHeader(name, QByteArray(b'yes'))
    proxy.setHeader(known, QVariant('me'))
    self.assertTrue(proxy.hasRawHeader(name))
    self.assertEqual(bytes(proxy.rawHeader(name)), b'yes')
    self.assertEqual(len(proxy.rawHeaderList()), 2)
    self.assertEqual(proxy.header(known).value(), 'me')
    self.assertEqual(proxy.headers().size(), 2)

  def test_a_part_of_no_form(self) -> None:
    """A part writes into the builder that gave it, which lives as long."""
    package = self._part('QtNetwork')
    lone, headers = package.QFormDataPartBuilder(), package.QHttpHeaders()
    device, data = self._open(b'abc'), QByteArrayView(QByteArray(b'abc'))
    for part in (lone, package.QFormDataPartBuilder(lone)):
      self._unready(part.setBody, data)
      self._unready(part.setBodyDevice, device)
      self._unready(part.setHeaders, headers)
    builder = package.QFormDataBuilder()
    part = builder.part('one')
    self._refuse(part.setBodyDevice, None)
    self._refuse(part.setBodyDevice, None, 'a', 'text/plain')
    part.setBody(data, 'a.txt', 'text/plain').setHeaders(headers)
    builder.part('two').setBodyDevice(device, 'b.txt')
    other = package.QFormDataBuilder()
    builder.swap(other)
    self.assertIsNotNone(other.buildMultiPart())
    lone.swap(part)
    self._unready(part.setBody, data)
    del builder, other, part
    gc.collect()
    lone.setBody(data, 'c.txt').setHeaders(headers)

  def test_servers_and_dtls(self) -> None:
    """A server that does not listen, and a handshake not begun."""
    package = self._part('QtNetwork')
    server = package.QTcpServer()
    self._unready(server.pauseAccepting)
    self._unready(server.resumeAccepting)
    self.assertTrue(server.listen(
        package.QHostAddress(package.QHostAddress.SpecialAddress.LocalHost)))
    server.pauseAccepting()
    server.resumeAccepting()
    server.close()
    self._unready(server.pauseAccepting)
    local, waiting = package.QLocalServer(), package.QLocalSocket()
    self.assertIsNone(local.nextPendingConnection())
    local.addPendingConnection(waiting)
    self._unready(local.nextPendingConnection)
    dtls = package.QDtls(package.QSslSocket.SslMode.SslClientMode)
    self.assertFalse(dtls.handleTimeout(package.QUdpSocket()))
    self.assertFalse(dtls.handleTimeout(None))

  def test_a_key_of_no_address(self) -> None:
    """The handle of a key is an address."""
    package = self._part('QtNetwork')
    for wrong in (1, -1, 300):
      with self.assertRaises(ValueError):
        package.QSslKey(wrong)
    self._refuse(package.QSslKey, bytearray(b'abc'))
    self.assertTrue(package.QSslKey(None).isNull())
    self.assertTrue(package.QSslKey(0).isNull())

  def test_authorization(self) -> None:
    """No request, no reply and no parts."""
    package = self._part('QtNetworkAuth')
    network = self._part('QtNetwork')
    verb, request = QByteArray(b'GET'), network.QNetworkRequest(
        QUrl('http://localhost/a'))
    first = package.QOAuth1()
    self._refuse(first.prepareRequest, None, verb)
    self._refuse(first.setup, None, {}, verb)
    self._refuse(first.setup, None, {},
                 network.QNetworkAccessManager.Operation.GetOperation)
    first.setup(request, {}, verb)
    self.assertTrue(request.hasRawHeader('Authorization'))
    second = package.QOAuth2AuthorizationCodeFlow()
    self._refuse(second.prepareRequest, None, verb)
    self._refuse(second.post, QUrl(), None)
    self._refuse(second.put, QUrl(), None)
    second.setToken('abc')
    second.prepareRequest(request, verb)
    self.assertEqual(
        bytes(request.rawHeader('Authorization')), b'Bearer abc')
    self._refuse(package.QOAuthOobReplyHandler().networkReplyFinished, None)

  def test_qml(self) -> None:
    """No engine, no module, no document."""
    package = self._part('QtQml')
    engine = package.QJSEngine()
    for name in ('', 'a', 'none.mjs'):
      self.assertTrue(engine.importModule(name).isError())
    with tempfile.TemporaryDirectory() as folder:
      path = os.path.join(folder, 'm.mjs')
      with open(path, 'w', encoding='utf-8') as file:
        file.write('export const x = 5;\n')
      self.assertEqual(engine.importModule(path).property('x').toInt(), 5)
    for value in (package.QJSValue(1), QVariant(1),
                  package.QJSPrimitiveValue(1)):  # type: Any
      self._refuse(package.QJSManagedValue, value, None)
      self.assertEqual(
          package.QJSManagedValue(value, engine).toInteger(), 1)
    qml = package.QQmlEngine()
    self._refuse(package.QQmlFile, None, QUrl())
    self._refuse(package.QQmlFile().load, None, QUrl())
    self.assertTrue(package.QQmlFile(
        qml, QUrl.fromLocalFile('/none')).isError())
    self._unready(package.QQmlComponent().loadFromModule, 'QtQml', 'Timer')
    self._unready(package.QQmlComponent().create, package.QQmlIncubator())
    self._refuse(package.QQmlComponent, None, QUrl('a.qml'))
    self._unready(package.QQmlComponent().loadUrl, QUrl('a.qml'))
    self.assertIsNone(package.QQmlComponent(None).engine())
    component = package.QQmlComponent(qml)
    component.loadFromModule('QtQml', 'QtObject')
    self.assertTrue(component.isReady(), component.errorString())
    self._refuse(qml.addUrlInterceptor, None)
    qml.rootContext().setContextProperty('a', QVariant(5))
    for context in (package.QQmlContext(None), package.QQmlContext(qml),
                    qml.rootContext()):
      self.assertTrue(context.importedScript('a').isUndefined())
      self.assertEqual(
          context.contextProperty('a').value(),
          5 if context.isValid() else None)
      self.assertIsNone(context.objectForName('b'))
      self.assertIsNone(context.findObjectRecursively('b'))
      self.assertEqual(len(context.findObjectsRecursively('b')), 0)

  def test_a_component_that_goes(self) -> None:
    """It goes while it loads, and Qt is done with it."""
    package = self._part('QtQml')
    engine, above = package.QQmlEngine(), QObject()
    kind = package.QQmlComponent.CompilationMode.Asynchronous
    for _ in range(3):
      component = package.QQmlComponent(engine, 'none', 'Such', kind)
      child = package.QQmlComponent(engine, 'none', 'Such', kind, above)
      component.deleteLater()
      QCoreApplication.sendPostedEvents(
          None, QEvent.Type.DeferredDelete.value)
    self.assertIs(child.parent(), above)
    above.deleteLater()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete.value)
    timer = QElapsedTimer()
    timer.start()
    while timer.elapsed() < 100:
      self.app.processEvents()

  def test_an_imported_script(self) -> None:
    """The context of a document gives the scripts it imports."""
    package = self._part('QtQml')
    engine = package.QQmlEngine()
    with tempfile.TemporaryDirectory() as folder:
      for name, text in (
          ('one.js', 'var x = 7;\n'),
          ('One.qml', 'import QtQml\nimport "one.js" as One\n'
                      'QtObject { property int y: One.x }\n')):
        with open(os.path.join(folder, name), 'w', encoding='utf-8') as file:
          file.write(text)
      component = package.QQmlComponent(
          engine, QUrl.fromLocalFile(os.path.join(folder, 'One.qml')))
      made = component.create()
      self.assertIsNotNone(made, component.errorString())
      context = package.QQmlEngine.contextForObject(made)
      script = context.importedScript('One')
      self.assertEqual(script.property('x').toInt(), 7)
      self.assertTrue(context.importedScript('None').isUndefined())

  def test_quick(self) -> None:
    """An item in no window, an item that is no text, and nodes and
    materials of other classes."""
    package = self._part('QtQuick')
    item = package.QQuickItem()
    item.grabTouchPoints([1])
    self._refuse(package.QQuickTextDocument, item)

    class Drawn(package.QQuickPaintedItem):
      """Paints nothing."""

      def paint(self, painter: Any) -> None:
        """Nothing."""

    class Framed(package.QQuickFramebufferObject):
      """Draws nothing."""

      def createRenderer(self) -> Any:
        """Nothing."""

    class Rhi(package.QQuickRhiItem):
      """Draws nothing."""

      def createRenderer(self) -> Any:
        """Nothing."""

    for cls in (Drawn, Framed, Rhi):
      one = cls()
      self.assertIsNone(one.updatePaintNode(None, None))
      self._refuse(one.updatePaintNode, package.QSGNode(), None)
      one.setSize(QSizeF(10.0, 10.0))
      self._unready(one.updatePaintNode, None, None)
    flat, other = package.QSGFlatColorMaterial(), \
        package.QSGFlatColorMaterial()
    self.assertEqual(flat.compare(other), 0)
    other.setColor(QColor(1, 2, 3))
    self.assertNotEqual(flat.compare(other), 0)
    self._refuse(flat.compare, package.QSGVertexColorMaterial())
    texture = package.QSGOpaqueTextureMaterial()
    self._refuse(texture.compare, flat)
    self._unready(texture.compare, package.QSGOpaqueTextureMaterial())
    self._unready(texture.compare, package.QSGTextureMaterial())
    window = package.QQuickWindow()
    self._refuse(
        window.scheduleRenderJob, None,
        package.QQuickWindow.RenderStage.NoStage)
    native = package.QNativeInterface.QSGOpenGLTexture
    self._refuse(native.fromNative, 1, None, QSize(1, 1))
    self._refuse(native.fromNativeExternalOES, 1, None, QSize(1, 1))

  def test_text_document(self) -> None:
    """That of a TextEdit."""
    package, qml = self._part('QtQuick'), self._part('QtQml')
    engine = qml.QQmlEngine()
    component = qml.QQmlComponent(engine)
    component.setData(QByteArray(
        b'import QtQuick\nTextEdit { text: "abc" }'), QUrl())
    edit = component.create()
    if edit is None:
      self.skipTest(component.errorString())
    document = package.QQuickTextDocument(edit)
    self.assertEqual(document.textDocument().toPlainText(), 'abc')
    self._refuse(document.setTextDocument, None)
    text = QTextDocument('other')
    document.setTextDocument(text)
    self.assertIs(document.textDocument(), text)

  def test_replicas(self) -> None:
    """A replica holds what it was handed, and has a node or none."""
    package = self._part('QtRemoteObjects')
    replica = package.QRemoteObjectReplica()
    for place in (0, 1, -1, 300, -300):
      with self.assertRaises(IndexError):
        replica.propAsVariant(place)
      with self.assertRaises(IndexError):
        replica.setChild(place, QVariant(1))
    self._refuse(replica.setNode, None)
    self._refuse(replica.initializeNode, None)
    self._refuse(replica.initializeNode, None, 'a')
    replica.setProperties([QVariant(1), QVariant('b')])
    replica.setChild(0, QVariant(5))
    self.assertEqual(replica.propAsVariant(0).value(), 5)
    self.assertEqual(replica.propAsVariant(1).value(), 'b')
    with self.assertRaises(IndexError):
      replica.propAsVariant(2)
    kind = package.QRemoteObjectReplica.ConstructorType.ConstructWithNode
    bare = package.QRemoteObjectReplica(kind)
    self.assertFalse(bare.isReplicaValid() or bare.isInitialized())
    self.assertEqual(
        bare.state(), package.QRemoteObjectReplica.State.Uninitialized)
    self.assertIsNone(bare.node())
    self.assertFalse(bare.waitForSource(0))
    self._unready(bare.propAsVariant, 0)
    self._unready(bare.setChild, 0, QVariant())
    self._unready(
        bare.send, QMetaObject.Call.InvokeMetaMethod, 0, [])
    self._unready(bare.persistProperties, 'a', QByteArray(), [])
    self._unready(bare.retrieveProperties, 'a', QByteArray())

  def test_remote_hosts(self) -> None:
    """A host that hosts nothing yet, and one that does."""
    package = self._part('QtRemoteObjects')
    model, host = QStringListModel(['a', 'b']), package.QRemoteObjectHost()
    errors = package.QRemoteObjectNode.ErrorCode
    self.assertFalse(host.enableRemoting(model, 'm', [0]))
    self.assertEqual(
        host.lastError(), errors.OperationNotValidOnClientNode)
    self._refuse(host.enableRemoting, None, 'm', [0])
    self._refuse(host.enableRemoting, None)
    url = QUrl('local:p247_others_%d' % os.getpid())
    host = package.QRemoteObjectHost(url)
    self._refuse(host.enableRemoting, None, 'm')
    self.assertTrue(host.enableRemoting(model, 'm', [0]))
    source = QObject()
    source.setObjectName('source')
    self.assertTrue(host.enableRemoting(source))
    self.assertTrue(host.disableRemoting(model))
    self._unready(host.acquireDynamic, 'source')
    node = package.QRemoteObjectNode()
    self.assertTrue(node.connectToNode(url))
    replica = node.acquireDynamic('source')
    self.assertIsNotNone(replica)
    with self.assertRaises(IndexError):
      replica.propAsVariant(0)
    if replica.waitForSource(3000):
      self.assertEqual(replica.propAsVariant(0).value(), 'source')
      index = replica.metaObject().propertyCount()
      with self.assertRaises(ValueError):
        replica.send(QMetaObject.Call.WriteProperty, index, [QVariant(1)])
      with self.assertRaises(ValueError):
        replica.send(QMetaObject.Call.ReadProperty, 0, [])
      with self.assertRaises(IndexError):
        replica.propAsVariant(300)
    self.assertTrue(host.enableRemoting(model, 'm', [0]))
    items = node.acquireModel('m')
    across = Qt.Orientation.Horizontal
    timer = QElapsedTimer()
    timer.start()
    while not items.isInitialized() and timer.elapsed() < 3000:
      self.app.processEvents()
    for section in (-1, -300, 300):
      self.assertFalse(items.headerData(section, across).isValid())
      self.assertFalse(items.headerData(section, across, 0).isValid())

  def test_remote_devices(self) -> None:
    """A device with no connection, and a server with none waiting."""
    package = self._part('QtRemoteObjects')
    network = self._part('QtNetwork')

    class Device(package.QtROClientIoDevice):
      """A device of the program."""

      __held__ = None

      def connection(self) -> Any:
        """What it reads and writes by."""
        return self.__held__

      def doClose(self) -> None:
        """Nothing to close."""

      def connectToServer(self) -> None:
        """Nowhere."""

      def doDisconnectFromServer(self) -> None:
        """Nowhere."""

      def isOpen(self) -> bool:
        """It is."""
        return True

    class Server(package.QConnectionAbstractServer):
      """A server of the program, to which nothing connects."""

      def hasPendingConnections(self) -> bool:
        """None waits."""
        return False

      def configureNewConnection(self) -> Any:
        """So there is none."""
        return None

      def address(self) -> QUrl:
        """Nowhere."""
        return QUrl()

      def listen(self, address: QUrl) -> bool:
        """It does not."""
        return False

      def serverError(self) -> Any:
        """None."""
        return network.QAbstractSocket.SocketError.UnknownSocketError

      def close(self) -> None:
        """Nothing to close."""

    self.assertIsNone(Server().nextPendingConnection())
    device, data = Device(), QByteArray(b'abc')
    self._unready(device.bytesAvailable)
    self._unready(device.read)
    self._unready(device.write, data)
    self._unready(device.write, data, 2)
    for size in (-1, 4, 300):
      with self.assertRaises(ValueError):
        device.write(data, size)
    self.assertTrue(device.url().isEmpty())
    device.__held__ = QBuffer()
    device.__held__.open(QIODevice.OpenModeFlag.ReadWrite)
    device.write(data, 2)
    self.assertEqual(bytes(device.__held__.data()), b'ab')
    self.assertEqual(device.bytesAvailable(), 0)
    #  Qt closed it as it went, by a function no class wrote any more.
    device.deleteLater()
    del device
    self.app.processEvents()
    gc.collect()

  def test_scxml(self) -> None:
    """A model with no machine, a machine with no table, and the numbers of a
    table Qt compiled."""
    package = self._part('QtScxml')
    model = package.QScxmlNullDataModel()
    calls = [
        model.evaluateToBool, model.evaluateToString,
        model.evaluateToVariant, model.evaluateToVoid,
        model.evaluateAssignment, model.evaluateInitialization]
    for call in calls:
      for one in (0, 1, -1, 300):
        self._unready(call, one)
    self._unready(
        _whole(package.QScxmlCppDataModel, 'Model')().inState, 'red')
    machine = package.QScxmlStateMachine.fromData(self._open(SCXML))
    self.assertEqual(len(machine.parseErrors()), 0)
    held = machine.dataModel()
    self.assertIsInstance(held, package.QScxmlNullDataModel)
    self.assertFalse(held.evaluateToVoid(0))
    table = machine.tableData()
    self.assertEqual(table.string(-1), '')
    for call in (held.evaluateToBool, held.evaluateToString,
                 table.evaluatorInfo, table.assignmentInfo,
                 table.foreachInfo, table.serviceFactory):
      for one in (0, 1, -1, 300):
        with self.subTest(call=str(call), one=one):
          with self.assertRaises(ValueError):
            call(one)
    self.assertRaises(ValueError, table.string, 300)
    bare = package.QScxmlStateMachine(None)
    for call in (bare.name, bare.stateNames, bare.start):
      self._unready(call)
    self._unready(bare.setRunning, True)
    bare.setRunning(False)
    self.assertEqual(list(machine.stateNames()), ['red'])
    machine.start()
    self.assertTrue(machine.isRunning())
    self._unready(package.QScxmlCompiler(None).compile)
    self.assertIsNotNone(package.QScxmlCompiler(
        QXmlStreamReader(SCXML.decode())).compile())
    info = package.QScxmlExecutableContent.InvokeInfo()
    info.expr = info.id = -1
    factory = package.QScxmlDynamicScxmlServiceFactory(info, [], [])
    self._refuse(factory.invoke, None)
    self._unready(factory.invoke, package.QScxmlStateMachine(None))
    self._refuse(
        package.QScxmlStaticScxmlServiceFactory, None, info, [], [])

  def test_the_numbers_of_a_scxml_table(self) -> None:
    """Every number Qt itself hands out is good: a model asks the table by
    it, and the table answers."""
    package = self._part('QtScxml')
    document = SCXML.replace(b'<state id="red"/>', b"""<state id="red">
        <transition event="go" cond="In(red)" target="green"/></state>
        <state id="green"/>""")
    machine = package.QScxmlStateMachine.fromData(self._open(document))
    self.assertEqual(len(machine.parseErrors()), 0)
    table, model = machine.tableData(), machine.dataModel()
    info = table.evaluatorInfo(0)
    self.assertEqual(table.string(info.expr), 'In(red)')
    self.assertRaises(ValueError, table.evaluatorInfo, 1)
    machine.start()
    self.app.processEvents()
    self.assertEqual(model.evaluateToBool(0), (True, True))
    self.assertRaises(ValueError, model.evaluateToBool, 1)
    machine.submitEvent('go')
    self.app.processEvents()
    self.assertEqual(list(machine.activeStateNames()), ['green'])

  def test_sensors(self) -> None:
    """A reading of another sensor, and a backend with none."""
    package = self._part('QtSensors')
    names = [name for name in package.__all__
             if name.endswith('Reading') and name != 'QSensorReading']
    self.assertEqual(len(names), 16)
    tap, light = package.QTapReading(), package.QLightReading()
    for name in names:
      cls = getattr(package, name)
      one, other = cls(), cls()
      self._refuse(one.copyValuesFrom, None)
      self._refuse(one.copyValuesFrom, light if cls is not type(
          light) else tap)
      other.setTimestamp(9)
      one.copyValuesFrom(other)
      self.assertEqual(one.timestamp(), 9)
    other = package.QLightReading()
    other.setLux(5.0)
    light.copyValuesFrom(other)
    self.assertEqual(light.lux(), 5.0)
    manager = package.QSensorManager
    self._refuse(manager.createBackend, None)
    self._refuse(
        manager.registerBackend, QByteArray(b'a'), QByteArray(b'b'), None)
    self._refuse(package.QSensorBackend, None)

    class Backend(package.QSensorBackend):
      """A backend of the program."""

      def start(self) -> None:
        """Nothing to start."""

      def stop(self) -> None:
        """Nothing to stop."""

    sensor = package.QTiltSensor()
    self.assertIsNone(manager.createBackend(package.QSensor(
        QByteArray(b'none of these'))))
    backend = Backend(sensor)
    self._unready(backend.newReadingAvailable)
    reading = backend.setReading(None, package.QTiltReading)
    reading.setXRotation(3.0)
    backend.newReadingAvailable()
    self.assertEqual(sensor.reading().xRotation(), 3.0)

  def test_spatial_audio(self) -> None:
    """A rate the engine cannot have, and a sound with nothing in it."""
    package = self._part('QtSpatialAudio')
    for rate in (1, 7, 40, 301):
      with self.assertRaises(ValueError):
        package.QAudioEngine(rate)
    engine = package.QAudioEngine(300)
    self.assertEqual(engine.sampleRate(), 300)
    for cls in (package.QAmbientSound, package.QSpatialSound):
      sound = cls(engine)
      sound.pause()
      sound.pause()
      sound.play()
      sound.pause()
      sound.stop()
      sound.pause()
      sound.play()
      self.assertTrue(sound.source().isEmpty())

  def test_what_a_program_puts_on_itself(self) -> None:
    """'self.engine = engine' is found where a check would ask Qt: none asks
    by the name on the object."""
    qml = self._part('QtQml')

    class Loader(qml.QQmlComponent):
      """Keeps its engine under the name of a function of Qt."""

      def __init__(self, engine: Any) -> None:
        super().__init__(engine)
        self.engine = engine

    loader = Loader(qml.QQmlEngine())
    with tempfile.TemporaryDirectory() as folder:
      path = os.path.join(folder, 'a.qml')
      with open(path, 'w') as file:
        file.write('import QtQml\nQtObject { objectName: "k" }')
      loader.loadUrl(QUrl.fromLocalFile(path))
      self.assertEqual(loader.create().objectName(), 'k')
    network = self._part('QtNetwork')

    class Server(network.QTcpServer):
      """The same with 'isListening'."""

      def __init__(self) -> None:
        super().__init__()
        self.isListening = self.listen(network.QHostAddress('127.0.0.1'), 0)

    server = Server()
    server.pauseAccepting()
    server.resumeAccepting()
    server.close()
    shapes = self._part('Qt3DExtras')

    class Cone(shapes.QConeMesh):
      """The same with 'view'."""

      def __init__(self, view: str) -> None:
        super().__init__()
        self.view = view
        self.setRings(5)

    self.assertEqual(Cone('main').rings(), 5)

  def test_databases(self) -> None:
    """No driver, a result of none, and a batch of lists that differ."""
    package = self._part('QtSql')
    self._refuse(package.QSqlDatabase, None)
    self.assertFalse(package.QSqlDatabase().isValid())
    result = _whole(package.QSqlResult, 'Result')(None)
    self._unready(result.prepare, 'a')
    self._unready(result.prepare, '')
    if 'QSQLITE' not in list(package.QSqlDatabase.drivers()):
      return
    name = 'p247_others'
    base = package.QSqlDatabase.addDatabase('QSQLITE', name)
    base.setDatabaseName(':memory:')
    self.assertTrue(base.open())
    query = package.QSqlQuery(base)
    self.assertTrue(query.exec('create table t (a int, b int)'))
    for second, good in (([1], False), ([], False), ([3, 4], True)):
      self.assertTrue(query.prepare('insert into t values (?, ?)'))
      query.addBindValue([1, 2])
      query.addBindValue(second)
      with self.subTest(second=second):
        if good:
          self.assertTrue(query.execBatch(), query.lastError().text())
        else:
          with self.assertRaises(ValueError):
            query.execBatch()
    self.assertTrue(query.exec('select count(*) from t') and query.next())
    self.assertEqual(query.value(0).value(), 2)
    #  Places counted from 1 are one too many; the first was never bound.
    self.assertTrue(query.prepare('insert into t values (?, ?)'))
    query.bindValue(1, 7)
    query.bindValue(2, 8)
    self.assertFalse(query.exec())
    self.assertIn('mismatch', query.lastError().text())
    self.assertTrue(query.prepare('insert into t values (?, ?)'))
    query.bindValue(1, 6)
    query.bindValue(0, 5)
    self.assertTrue(query.exec(), query.lastError().text())
    self.assertTrue(query.exec('select a, b from t where a = 5'))
    self.assertTrue(query.next())
    self.assertEqual([query.value(k).value() for k in (0, 1)], [5, 6])
    query.finish()
    base.close()
    del query, result, base
    gc.collect()
    package.QSqlDatabase.removeDatabase(name)
