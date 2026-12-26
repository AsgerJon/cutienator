"""
TestWithAServer has a QOpcUaClient talk to a server: it finds the way there,
reads, writes, watches, looks around, calls and changes what there is. By
hand: without a server a client answers nothing; see 'OpcUaTest'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import Any

from cutienator.QtCore import QCoreApplication, QDateTime, QString, QUrl
from cutienator.QtCore import QVariant

from tests.opc_ua_test import GOOD, OpcUaTest, WHERE

from cutienator.QtOpcUa import QOpcUa, QOpcUaAddNodeItem, QOpcUaClient
from cutienator.QtOpcUa import QOpcUaErrorState, QOpcUaExpandedNodeId
from cutienator.QtOpcUa import QOpcUaLocalizedText
from cutienator.QtOpcUa import QOpcUaMonitoringParameters
from cutienator.QtOpcUa import QOpcUaNodeCreationAttributes, QOpcUaProvider
from cutienator.QtOpcUa import QOpcUaQualifiedName, QOpcUaReadItem
from cutienator.QtOpcUa import QOpcUaRelativePathElement, QOpcUaWriteItem

VALUE = QOpcUa.NodeAttribute.Value
FOLDER, NODE = 'ns=3;s=TestFolder', 'ns=3;s=TestNode.ReadWrite'


class TestWithAServer(OpcUaTest):
  """QOpcUaClient and QOpcUaNode at work."""

  def test_the_way_there(self) -> None:
    """What the server says of itself, and that the client is in."""
    self.assertGreater(len(self.points), 0)
    point = self.client.endpoint()
    self.assertTrue(point.securityPolicy().endswith('#None'))
    self.assertTrue(point.endpointUrl().startswith('opc.tcp://'))
    self.assertEqual(self.client.error(), QOpcUaClient.ClientError.NoError)
    servers, status, _ = self.told(
        self.client.findServersFinished,
        lambda: self.client.findServers(QUrl(WHERE)))
    self.assertEqual((len(servers), status), (1, GOOD))
    self.assertNotEqual(servers[0].applicationUri(), '')
    names, = self.told(self.client.namespaceArrayUpdated,
                       self.client.updateNamespaceArray)
    self.assertIn('Test Namespace', [*names])
    self.assertEqual([*self.client.namespaceArray()], [*names])
    name, isFine = self.client.qualifiedNameFromNamespaceUri(
        'Test Namespace', 'x')
    self.assertEqual(
        (name.namespaceIndex(), name.name(), isFine),
        ([*names].index('Test Namespace'), 'x', True))

  def test_one_value(self) -> None:
    """Read, written and read again."""
    node, kinds = self.client.node(NODE), QOpcUa.NodeAttribute
    self.assertEqual((node.nodeId(), node.client()), (NODE, self.client))
    read, = self.told(node.attributeRead, lambda: node.readAttributes(
        kinds.Value | kinds.DisplayName | kinds.BrowseName))
    self.assertEqual(
        read, kinds.Value | kinds.DisplayName | kinds.BrowseName)
    self.assertEqual(node.attributeError(VALUE), GOOD)
    self.assertEqual(node.attribute(
        kinds.DisplayName).value().text(), 'TestNode.ReadWrite')
    for wanted in (23.5, 0.1):
      which, status = self.told(
          node.attributeWritten,
          lambda: node.writeAttribute(
              VALUE, QVariant(wanted), QOpcUa.Types.Double))
      self.assertEqual((which, status), (VALUE, GOOD))
      self.told(node.attributeRead, node.readValueAttribute)
      self.assertEqual(node.valueAttribute(), wanted)
    self.assertEqual(node.valueAttributeError(), GOOD)
    self.assertTrue(node.serverTimestamp(VALUE).isValid())
    self.assertLess(abs(node.serverTimestamp(VALUE).secsTo(
        QDateTime.currentDateTimeUtc())), 3600)

  def test_many_at_once(self) -> None:
    """Values of several nodes in one go, one of them of none."""
    names = ['ns=2;s=Demo.Static.Scalar.' + kind for kind in (
        'Int32', 'String', 'Boolean')]
    given, status = self.told(
        self.client.readNodeAttributesFinished,
        lambda: self.client.readNodeAttributes(
            [QOpcUaReadItem(name) for name in [*names, 'ns=2;s=None']]))
    self.assertEqual(status, GOOD)
    self.assertEqual([each.nodeId() for each in given][:3], names)
    self.assertEqual([each.value().value() for each in given][:3],
                     [1, 'Value', False])
    self.assertEqual(
        [each.statusCode() for each in given],
        [GOOD] * 3 + [QOpcUa.UaStatusCode.BadNodeIdUnknown])
    for word in ('Other', 'Value'):
      done, status = self.told(
          self.client.writeNodeAttributesFinished,
          lambda: self.client.writeNodeAttributes([QOpcUaWriteItem(
              names[1], VALUE, QVariant(word), QOpcUa.Types.String)]))
      self.assertEqual((status, done[0].statusCode()), (GOOD, GOOD))
      given, _ = self.told(
          self.client.readNodeAttributesFinished,
          lambda: self.client.readNodeAttributes(
              [QOpcUaReadItem(names[1])]))
      self.assertEqual(given[0].value(), word)

  def test_watched(self) -> None:
    """Each change of a value is told, until nobody wants to know."""
    node, news = self.client.node(NODE), []  # type: Any
    node.dataChangeOccurred.connect(
        lambda which, value: news.append((which, value.value())))
    which, status = self.told(
        node.enableMonitoringFinished, lambda: node.enableMonitoring(
            VALUE, QOpcUaMonitoringParameters(50.)))
    self.assertEqual((which, status), (VALUE, GOOD))
    self.until(lambda: news)
    self.told(node.attributeWritten, lambda: node.writeValueAttribute(
        QVariant(7.25), QOpcUa.Types.Double))
    self.until(lambda: news[-1] == (VALUE, 7.25))
    about = node.monitoringStatus(VALUE)
    self.assertEqual(about.statusCode(), GOOD)
    self.assertGreater(about.subscriptionId(), 0)
    self.assertGreater(about.monitoredItemId(), 0)
    parts = QOpcUaMonitoringParameters.Parameter
    which, changed, status = self.told(
        node.monitoringStatusChanged, lambda: node.modifyMonitoring(
            VALUE, parts.PublishingInterval, QVariant(200.)))
    self.assertEqual((which, status), (VALUE, GOOD))
    self.assertTrue(changed & parts.PublishingInterval)
    self.assertEqual(
        node.monitoringStatus(VALUE).publishingInterval(), 200.)
    which, status = self.told(
        node.disableMonitoringFinished,
        lambda: node.disableMonitoring(VALUE))
    self.assertEqual((which, status), (VALUE, GOOD))
    self.told(node.attributeWritten, lambda: node.writeValueAttribute(
        QVariant(.1), QOpcUa.Types.Double))

  def test_looks_around(self) -> None:
    """What is in a folder, and a way through it by names."""
    node = self.client.node(FOLDER)
    things, status = self.told(node.browseFinished, node.browseChildren)
    self.assertEqual(status, GOOD)
    names = {each.browseName().name(): each for each in things}
    self.assertIn('TestNode.ReadWrite', names)
    one = names['TestNode.ReadWrite']
    self.assertEqual(one.targetNodeId().nodeId(), NODE)
    self.assertEqual(one.nodeClass(), QOpcUa.NodeClass.Variable)
    self.assertTrue(one.isForwardReference())
    way = [QOpcUaRelativePathElement(
        one.browseName(), QOpcUa.ReferenceTypeId.Organizes)]
    found, path, status = self.told(
        node.resolveBrowsePathFinished,
        lambda: node.resolveBrowsePath(way))
    self.assertEqual((status, len(path)), (GOOD, 1))
    self.assertEqual(
        [each.targetId().nodeId() for each in found], [NODE])

  def test_calls(self) -> None:
    """A method of the server, with two numbers."""
    node, name = self.client.node(FOLDER), 'ns=3;s=Test.Method.Multiply'
    double = QOpcUa.Types.Double
    which, given, status = self.told(
        node.methodCallFinished, lambda: node.callMethod(
            name, [(QVariant(4.), double), (QVariant(.5), double)]))
    self.assertEqual((which, given.value(), status), (name, 2., GOOD))

  def test_changes_what_there_is(self) -> None:
    """A node of the program, added and taken out."""
    about = QOpcUaNodeCreationAttributes()
    about.setDisplayName(QOpcUaLocalizedText('en', 'Mine'))
    about.setValue(QVariant(5), QOpcUa.Types.Int32)
    about.setDataTypeId('ns=0;i=6')
    about.setAccessLevel(QOpcUa.AccessLevelBit.CurrentRead)
    item = QOpcUaAddNodeItem()
    item.setParentNodeId(QOpcUaExpandedNodeId(FOLDER))
    item.setReferenceTypeId('ns=0;i=35')
    item.setRequestedNewNodeId(QOpcUaExpandedNodeId('ns=3;s=mine'))
    item.setBrowseName(QOpcUaQualifiedName(3, 'mine'))
    item.setNodeClass(QOpcUa.NodeClass.Variable)
    item.setNodeAttributes(about)
    _, name, status = self.told(
        self.client.addNodeFinished, lambda: self.client.addNode(item))
    self.assertEqual((name, status), ('ns=3;s=mine', GOOD))
    node = self.client.node(name)
    self.told(node.attributeRead, node.readValueAttribute)
    self.assertEqual(node.valueAttribute(), 5)
    name, status = self.told(
        self.client.deleteNodeFinished,
        lambda: self.client.deleteNode('ns=3;s=mine'))
    self.assertEqual((name, status), ('ns=3;s=mine', GOOD))
    asked, given, status = self.told(
        self.client.registerNodesFinished,
        lambda: self.client.registerNodes([NODE]))
    self.assertEqual(([*asked], len(given), status), ([NODE], 1, GOOD))
    asked, status = self.told(
        self.client.unregisterNodesFinished,
        lambda: self.client.unregisterNodes(given))
    self.assertEqual(([*asked], status), ([*given], GOOD))

  def test_asked_by_a_signal(self) -> None:
    """What Qt asks a program for: the word of a key, and whether a fault
    is to be passed over (the ledger's P371)."""
    client, seen = self.client, []  # type: Any

    def tell(name: str, text: Any, wasWrong: bool) -> None:
      """Puts the word into the text."""
      seen.append((name, wasWrong))
      text.append('word')

    client.passwordForPrivateKeyRequired.connect(tell)
    text = QString()
    client.passwordForPrivateKeyRequired.emit('key.pem', text, True)
    self.assertEqual((text, seen), ('word', [('key.pem', True)]))
    client.connectError.connect(lambda each: each.setIgnoreError(True))
    fault = QOpcUaErrorState()
    self.assertFalse(fault.ignoreError())
    client.connectError.emit(fault)
    self.assertTrue(fault.ignoreError())

  def test_two_providers(self) -> None:
    """Each goes when it likes: they share the plugin, which C++ would
    remove twice (the ledger's P370)."""
    one, two = QOpcUaProvider(), QOpcUaProvider()
    kept = [one.createClient('open62541'), two.createClient('open62541')]
    one.deleteLater()
    QCoreApplication.sendPostedEvents(None, 52)
    kept.append(two.createClient('open62541'))
    two.deleteLater()
    QCoreApplication.sendPostedEvents(None, 52)
    self.assertEqual(
        [each.backend() for each in kept], ['open62541'] * 3)
    self.assertIsNone(QOpcUaProvider().createClient('none'))
