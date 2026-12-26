"""
TestSettingsAndSignals asks a client of an OPC UA server for what it is set
to, has it read the values a node had before, and emits each signal a server
seldom gives. By hand; see 'OpcUaTest'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import Any, Callable, List

from cutienator.QtCore import QDateTime, QUrl, QVariant

from tests.opc_ua_test import GOOD, OpcUaTest

from cutienator.QtOpcUa import QOpcUa, QOpcUaApplicationDescription
from cutienator.QtOpcUa import QOpcUaApplicationIdentity
from cutienator.QtOpcUa import QOpcUaAuthenticationInformation
from cutienator.QtOpcUa import QOpcUaBrowsePathTarget, QOpcUaClient
from cutienator.QtOpcUa import QOpcUaConnectionSettings
from cutienator.QtOpcUa import QOpcUaEndpointDescription
from cutienator.QtOpcUa import QOpcUaEnumDefinition, QOpcUaEnumField
from cutienator.QtOpcUa import QOpcUaExpandedNodeId
from cutienator.QtOpcUa import QOpcUaGenericStructHandler
from cutienator.QtOpcUa import QOpcUaHistoryData, QOpcUaHistoryEvent
from cutienator.QtOpcUa import QOpcUaHistoryReadRawRequest
from cutienator.QtOpcUa import QOpcUaHistoryReadResponse
from cutienator.QtOpcUa import QOpcUaMonitoringParameters
from cutienator.QtOpcUa import QOpcUaPkiConfiguration, QOpcUaReadItem
from cutienator.QtOpcUa import QOpcUaReadResult
from cutienator.QtOpcUa import QOpcUaReferenceDescription
from cutienator.QtOpcUa import QOpcUaRelativePathElement
from cutienator.QtOpcUa import QOpcUaUserTokenPolicy, QOpcUaWriteResult

KINDS, BAD = QOpcUa.NodeAttribute, QOpcUa.UaStatusCode.BadNotFound
NODE = 'ns=3;s=TestNode.ReadWrite'
#  Keeps what it held, and hands out five values at a time at most.
KEEPS = 'ns=2;s=Demo.Static.Historizing1.ContinuationPoint'


def made(cls: Any, **settings: Any) -> Any:
  """An object with its settings, 'nodeId' by 'setNodeId'."""
  one = cls()
  for name, value in settings.items():
    getattr(one, 'set%s%s' % (name[0].upper(), name[1:]))(value)
  return one


class TestSettingsAndSignals(OpcUaTest):
  """What a client is set to, what was, and what a program is told."""

  def assertTells(self, signal: Any, *handed: Any,
                  say: Callable[[Any], Any] = lambda each: each) -> None:
    """
    Emits a signal, and compares what a function hears of it.

    Parameters
    ----------

    signal : Any
      The signal of an object.

    *handed : Any
      What it is emitted with. A list is compared one by one.

    say : Callable[[Any], Any]
      What is compared of an object of a list, where Qt has no '==' for it.
    """
    heard = []  # type: List[Any]

    def hear(*args: Any) -> None:
      """Notes it."""
      heard.append(args)

    def plain(values: Any) -> Any:
      """The arguments, with lists of Python."""
      return [[say(each) for each in value]
              if type(value).__name__.startswith(('QList', 'QStringList'))
              or isinstance(value, list) else value for value in values]

    signal.connect(hear)
    signal.emit(*handed)
    signal.disconnect(hear)
    self.assertEqual(len(heard), 1)
    self.assertEqual(plain(heard[0]), plain(handed))

  def test_who_it_is(self) -> None:
    """The settings of a client come back as they were given."""
    one = self.provider.createClient('open62541')
    identity = made(
        QOpcUaApplicationIdentity, applicationUri='urn:hay',
        applicationName='Hay', productUri='urn:needle',
        applicationType=(QOpcUaApplicationDescription.
                         ApplicationType.ClientAndServer))
    one.setApplicationIdentity(identity)
    back = one.applicationIdentity()
    self.assertEqual(
        (back.applicationUri(), back.applicationName(), back.productUri(),
         back.applicationType()),
        ('urn:hay', 'Hay', 'urn:needle', identity.applicationType()))
    one.setPkiConfiguration(made(
        QOpcUaPkiConfiguration, clientCertificateFile='/hay/own.der',
        privateKeyFile='/hay/own.pem'))
    back = one.pkiConfiguration()
    self.assertEqual((back.clientCertificateFile(), back.privateKeyFile(),
                      back.trustListDirectory()),
                     ('/hay/own.der', '/hay/own.pem', ''))
    word = QOpcUaAuthenticationInformation()
    word.setUsernameAuthentication('me', 'secret')
    self.assertKept(one, 'authenticationInformation', word,
                    QOpcUaAuthenticationInformation())
    self.assertKept(one, 'connectionSettings', made(
        QOpcUaConnectionSettings, sessionTimeout=1234,
        requestTimeout=567), QOpcUaConnectionSettings())
    policies = [*one.supportedSecurityPolicies()]
    self.assertTrue(policies[0].endswith('#None'))
    kinds = QOpcUaUserTokenPolicy.TokenType
    self.assertEqual(
        [*one.supportedUserTokenTypes()][:2],
        [kinds.Anonymous, kinds.Username])

  def test_names_kept_new(self) -> None:
    """The names of the server are watched, as often as it lets us."""
    client, heard = self.client, []  # type: Any
    self.assertFalse(client.isNamespaceAutoupdateEnabled())
    client.setNamespaceAutoupdateInterval(1)
    self.assertEqual(client.namespaceAutoupdateInterval(), 1)
    client.namespaceArrayUpdated.connect(
        lambda names: heard.append([*names]))
    client.setNamespaceAutoupdate(True)
    self.assertTrue(client.isNamespaceAutoupdateEnabled())
    #  The server goes no faster than it can, and the client says so.
    self.until(lambda: heard and client.namespaceAutoupdateInterval() > 1)
    self.assertIn('Test Namespace', heard[-1])
    client.setNamespaceAutoupdate(False)
    self.assertFalse(client.isNamespaceAutoupdateEnabled())

  def test_a_node_by_the_name_of_its_space(self) -> None:
    """The number of the space is looked up, if it is of this server."""
    self.told(self.client.namespaceArrayUpdated,
              self.client.updateNamespaceArray)
    place = [*self.client.namespaceArray()].index('Test Namespace')
    wanted = 'ns=%d;s=hay' % place
    #  A whole id is wanted, whose own number counts for nothing.
    whole = QOpcUaExpandedNodeId('Test Namespace', 'ns=0;s=hay')
    self.assertEqual(
        self.client.resolveExpandedNodeId(whole), (wanted, True))
    self.assertEqual(self.client.node(whole).nodeId(), wanted)
    for words in (('No such', 'ns=0;s=hay'), ('Test Namespace', 's=hay'),
                  ('Test Namespace', 'ns=0;s=hay', 4)):
      with self.subTest(words=words):
        one = QOpcUaExpandedNodeId(*words)
        self.assertEqual(
            self.client.resolveExpandedNodeId(one), ('', False))
        self.assertIsNone(self.client.node(one))

  def filled(self) -> Any:
    """Has a node hold 0 to 6, one after the other, and gives the time
    before and after."""
    node = self.client.node(KEEPS)
    before = QDateTime.currentDateTimeUtc()
    for value in range(7):
      _, status = self.told(
          node.attributeWritten, lambda: node.writeValueAttribute(
              QVariant(value), QOpcUa.Types.Int32))
      self.assertEqual(status, GOOD)
      #  The server tells values apart by the time they came.
      start = QDateTime.currentDateTimeUtc()
      self.until(lambda: start.msecsTo(
          QDateTime.currentDateTimeUtc()) > 1)
    self.told(node.attributeRead, node.readValueAttribute)
    self.assertTrue(node.sourceTimestamp(KINDS.Value).isValid())
    self.assertGreaterEqual(node.sourceTimestamp(KINDS.Value), before)
    return node, before, QDateTime.currentDateTimeUtc().addSecs(1)

  @staticmethod
  def values(found: Any) -> Any:
    """The numbers of the one node that was asked for."""
    return [each.value().value() for each in found[0].result()]

  def test_what_it_held(self) -> None:
    """Five values, the two after them, and an answer nobody goes on
    with."""
    node, first, last = self.filled()
    states = QOpcUaHistoryReadResponse.State
    answer, told = node.readHistoryRaw(first, last, 9, False), []
    answer.stateChanged.connect(told.append)
    self.assertEqual(answer.state(), states.Reading)
    found, status = self.told(answer.readHistoryDataFinished, lambda: 1)
    self.assertEqual((status, answer.serviceResult()), (GOOD, GOOD))
    self.assertEqual(self.values(found), [0, 1, 2, 3, 4])
    self.assertEqual((found[0].nodeId(), found[0].count()), (KEEPS, 5))
    self.assertTrue(answer.hasMoreData())
    self.told(answer.readHistoryDataFinished, answer.readMoreData)
    self.assertEqual(self.values(answer.data()), [*range(7)])
    self.assertFalse(answer.hasMoreData() or answer.readMoreData())
    self.assertEqual(told, [states.MoreDataAvailable, states.Finished])
    stamp = QOpcUa.TimestampsToReturn
    for which in (stamp.Source, stamp.Server):
      with self.subTest(which=which.name):
        answer = node.readHistoryRaw(first, last, 5, False, which)
        found, _ = self.told(answer.readHistoryDataFinished, lambda: 1)
        self.assertEqual(self.values(found), [0, 1, 2, 3, 4])
        one = found[0].result()[0]
        #  This server gives both, whichever is asked for.
        self.assertTrue(one.sourceTimestamp().isValid())
        self.assertTrue(one.serverTimestamp().isValid())
        self.assertTrue(answer.releaseContinuationPoints())
        self.until(lambda: answer.state() == states.Finished)
        self.assertFalse(answer.hasMoreData())
    answer = node.readHistoryRaw(first, last, 5, False, stamp.Neither)
    found, _ = self.told(answer.readHistoryDataFinished, lambda: 1)
    self.assertEqual((self.values(found), found[0].statusCode() == GOOD),
                     ([], False))
    asked = QOpcUaHistoryReadRawRequest(
        [QOpcUaReadItem(KEEPS)], last, first, 3)
    answer = self.client.readHistoryData(asked)
    found, status = self.told(answer.readHistoryDataFinished, lambda: 1)
    #  From the last to the first, as the times are the other way round.
    self.assertEqual((self.values(found), status), ([6, 5, 4], GOOD))

  def test_kinds_of_the_program(self) -> None:
    """An enumerating class and a structure the program tells the client
    of, beside those of the server."""
    handler = QOpcUaGenericStructHandler(self.client)
    self.told(handler.initializedChanged, handler.initialize)
    own = made(QOpcUaEnumDefinition, fields=[
        made(QOpcUaEnumField, name=name, value=value)
        for name, value in (('Hay', 3), ('Needle', 8))])
    self.assertTrue(handler.addCustomEnumDefinition(
        own, 'ns=3;i=90', 'Stack', QOpcUa.IsAbstract.NotAbstract))
    back = handler.enumDefinitionForTypeId('ns=3;i=90')
    self.assertEqual([(each.name(), each.value()) for each in back.fields()],
                     [('Hay', 3), ('Needle', 8)])
    self.assertEqual(handler.typeNameForTypeId('ns=3;i=90'), 'Stack')
    self.assertEqual(handler.dataTypeKindForTypeId('ns=3;i=90'),
                     handler.DataTypeKind.Enum)
    self.assertFalse(
        handler.addCustomEnumDefinition(own, '', 'Stack'))
    self.assertEqual(len(
        handler.enumDefinitionForTypeId('ns=3;i=91').fields()), 0)
    coded = handler.structureDefinitionForTypeId(
        'ns=0;i=296').defaultEncodingId()
    about = handler.structureDefinitionForBinaryEncodingId(coded)
    self.assertEqual(about.defaultEncodingId(), coded)
    self.assertEqual([each.name() for each in about.fields()][:2],
                     ['Name', 'DataType'])
    self.assertTells(handler.initializedChanged, False)

  def test_signals_of_a_client(self) -> None:
    """Each hands on what it is emitted with."""
    one, near = self.provider.createClient('open62541'), QUrl('opc.tcp://a')
    far = QOpcUaExpandedNodeId('Hay', 's=needle')
    self.assertTells(one.connected)
    self.assertTells(one.disconnected)
    self.assertTells(one.stateChanged, QOpcUaClient.ClientState.Closing)
    self.assertTells(
        one.errorChanged, QOpcUaClient.ClientError.AccessDenied)
    self.assertTells(one.namespaceArrayUpdated, ['a', 'b'])
    self.assertTells(one.namespaceArrayChanged, ['c'])
    self.assertTells(
        one.endpointsRequestFinished,
        [made(QOpcUaEndpointDescription, endpointUrl=word)
         for word in ('x', 'y')],
        BAD, near, say=lambda each: each.endpointUrl())
    self.assertTells(
        one.findServersFinished,
        [made(QOpcUaApplicationDescription, applicationUri='urn:x')],
        GOOD, near, say=lambda each: each.applicationUri())
    self.assertTells(
        one.readNodeAttributesFinished,
        [made(QOpcUaReadResult, nodeId='ns=1;i=%d' % each)
         for each in (1, 2)], BAD, say=lambda each: each.nodeId())
    self.assertTells(
        one.writeNodeAttributesFinished,
        [made(QOpcUaWriteResult, nodeId='ns=1;i=7')], GOOD,
        say=lambda each: each.nodeId())
    self.assertTells(one.addNodeFinished, far, 'ns=2;s=own', BAD)
    self.assertTells(one.deleteNodeFinished, 'ns=2;s=own', GOOD)
    self.assertTells(
        one.addReferenceFinished, 'ns=1;i=1', 'ns=0;i=35', far, True, BAD)
    self.assertTells(one.deleteReferenceFinished, 'ns=1;i=2', 'ns=0;i=36',
                     far, False, GOOD)
    self.assertTells(
        one.registerNodesFinished, ['ns=1;i=1'], ['ns=1;i=2', 'x'], GOOD)
    self.assertTells(one.unregisterNodesFinished, ['ns=1;i=3'], BAD)

  def test_signals_of_a_node(self) -> None:
    """Each hands on what it is emitted with."""
    node = self.client.node(NODE)
    parts = QOpcUaMonitoringParameters.Parameter
    name = QOpcUaReferenceDescription()
    name.setTargetNodeId(QOpcUaExpandedNodeId('ns=1;i=5'))
    self.assertTells(node.attributeRead, KINDS.Value | KINDS.BrowseName)
    self.assertTells(node.attributeWritten, KINDS.DisplayName, BAD)
    for signal in (node.dataChangeOccurred, node.attributeUpdated):
      self.assertTells(signal, KINDS.Description, QVariant('word'))
    self.assertTells(node.valueAttributeUpdated, QVariant(2.5))
    self.assertTells(node.eventOccurred, [QVariant(1), QVariant('two')])
    self.assertTells(node.monitoringStatusChanged, KINDS.Value,
                     parts.Priority | parts.QueueSize, GOOD)
    self.assertTells(node.enableMonitoringFinished, KINDS.Value, BAD)
    self.assertTells(node.disableMonitoringFinished, KINDS.NodeId, GOOD)
    self.assertTells(
        node.methodCallFinished, 'ns=3;s=do', QVariant(9), GOOD)
    self.assertTells(node.browseFinished, [name], GOOD,
                     say=lambda each: each.targetNodeId().nodeId())
    target = made(QOpcUaBrowsePathTarget, remainingPathIndex=3)
    way = made(QOpcUaRelativePathElement, isInverse=True)
    self.assertTells(node.resolveBrowsePathFinished, [target], [way], BAD)

  def test_signals_of_an_answer(self) -> None:
    """Those of what was, with lists of the program."""
    now = QDateTime.currentDateTimeUtc()
    answer = self.client.node(KEEPS).readHistoryRaw(now, now, 1, False)
    self.until(lambda: answer.state() != answer.State.Reading)
    for signal, kind in (
        (answer.readHistoryDataFinished, QOpcUaHistoryData),
        (answer.readHistoryEventsFinished, QOpcUaHistoryEvent)):
      with self.subTest(kind=kind.__name__):
        self.assertTells(signal, [kind('ns=1;i=1'), kind('ns=1;i=2')], BAD,
                         say=lambda each: each.nodeId())
    self.assertTells(answer.stateChanged, answer.State.Error)
