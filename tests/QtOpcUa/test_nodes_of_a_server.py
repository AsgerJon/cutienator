"""
TestNodesOfAServer asks the nodes of an OPC UA server for what is less
common: a part of a list, only the changes that are large enough, events,
what was before, references, and structures. By hand; see 'OpcUaTest'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import Any

from cutienator.QtCore import QDateTime, QVariant

from tests.opc_ua_test import GOOD, OpcUaTest

from cutienator.QtOpcUa import QOpcUa, QOpcUaAddReferenceItem
from cutienator.QtOpcUa import QOpcUaBrowseRequest
from cutienator.QtOpcUa import QOpcUaContentFilterElement
from cutienator.QtOpcUa import QOpcUaDeleteReferenceItem
from cutienator.QtOpcUa import QOpcUaExpandedNodeId
from cutienator.QtOpcUa import QOpcUaGenericStructHandler
from cutienator.QtOpcUa import QOpcUaHistoryReadEventRequest
from cutienator.QtOpcUa import QOpcUaHistoryReadResponse
from cutienator.QtOpcUa import QOpcUaLiteralOperand
from cutienator.QtOpcUa import QOpcUaMonitoringParameters, QOpcUaReadItem
from cutienator.QtOpcUa import QOpcUaSimpleAttributeOperand
from cutienator.QtOpcUa import QOpcUaStructureDefinition
from cutienator.QtOpcUa import QOpcUaStructureField

KINDS, TYPES = QOpcUa.NodeAttribute, QOpcUa.Types
WATCH = QOpcUaMonitoringParameters
FOLDER, NODE = 'ns=3;s=TestFolder', 'ns=3;s=TestNode.ReadWrite'
LIST = 'ns=2;s=Demo.Static.Arrays.Int32'
#  The history of the server, in milliseconds: three events, an hour apart.
LAST = 1694153836000


class TestNodesOfAServer(OpcUaTest):
  """QOpcUaNode and what comes back from it."""

  def test_part_of_a_list(self) -> None:
    """One of the numbers read, and written, by its place."""
    node = self.client.node(LIST)
    self.told(node.attributeRead, node.readValueAttribute)
    self.assertEqual([*node.valueAttribute().value()], [1, 2])
    self.told(node.attributeRead,
              lambda: node.readAttributeRange(KINDS.Value, '1'))
    self.assertEqual(node.valueAttribute(), 2)
    for value in (7, 2):
      which, status = self.told(
          node.attributeWritten, lambda: node.writeAttributeRange(
              KINDS.Value, QVariant([value]), '1', TYPES.Int32))
      self.assertEqual((which, status), (KINDS.Value, GOOD))
      self.told(node.attributeRead, node.readValueAttribute)
      self.assertEqual([*node.valueAttribute().value()], [1, value])

  def test_several_attributes(self) -> None:
    """Two written in one go: of each is told, though with Qt 6.12 the server
    takes neither, as in C++. And one that is not to be written."""
    node = self.client.node('ns=3;s=Demo.Static.Scalar.FullyWritable')
    heard = []  # type: Any
    node.attributeWritten.connect(lambda which, _: heard.append(which))
    self.assertTrue(node.writeAttributes(
        {KINDS.Value: 1., KINDS.MinimumSamplingInterval: 1.}, TYPES.Double))
    self.until(lambda: len(heard) == 2)
    self.assertEqual(
        {each.name for each in heard}, {'Value', 'MinimumSamplingInterval'})
    other = self.client.node(NODE)
    which, status = self.told(
        other.attributeWritten, lambda: other.writeAttribute(
            KINDS.MinimumSamplingInterval, QVariant(3.), TYPES.Double))
    self.assertEqual(which, KINDS.MinimumSamplingInterval)
    self.assertNotEqual(status, GOOD)

  def test_large_changes_alone(self) -> None:
    """A filter that lets no small change through, changed as it runs."""
    node, news = self.client.node(NODE), []  # type: Any
    node.dataChangeOccurred.connect(
        lambda _, value: news.append(value.value()))
    about = WATCH(50.)
    filter_ = WATCH.DataChangeFilter
    large = filter_(filter_.DataChangeTrigger.StatusOrValue,
                    filter_.DeadbandType.Absolute, 5.)
    about.setFilter(large)
    self.told(node.enableMonitoringFinished,
              lambda: node.enableMonitoring(KINDS.Value, about))
    self.until(lambda: news)
    self.assertTrue(
        node.monitoringStatus(KINDS.Value).filter().value() == large)
    for value in (1., 20., 22., 40.):
      self.told(node.attributeWritten, lambda: node.writeValueAttribute(
          QVariant(value), TYPES.Double))
      self.app.processEvents()
      if value in (20., 40.):
        self.until(lambda: news[-1] == value)
    self.assertNotIn(1., news)
    self.assertNotIn(22., news)
    every = filter_(filter_.DataChangeTrigger.StatusOrValue,
                    filter_.DeadbandType.NULL, 0.)
    _, changed, status = self.told(
        node.monitoringStatusChanged,
        lambda: node.modifyDataChangeFilter(KINDS.Value, every))
    self.assertEqual(status, GOOD)
    self.assertTrue(changed & WATCH.Parameter.Filter)
    self.told(node.attributeWritten, lambda: node.writeValueAttribute(
        QVariant(.1), TYPES.Double))
    self.until(lambda: news[-1] == .1)
    self.told(node.disableMonitoringFinished,
              lambda: node.disableMonitoring(KINDS.Value))

  def test_events(self) -> None:
    """What happens in the server, and of that only what matters."""
    words = (QOpcUaSimpleAttributeOperand('Severity'),
             QOpcUaSimpleAttributeOperand('Message'))
    every = WATCH.EventFilter()
    every << words[0] << words[1]
    grave, element = WATCH.EventFilter(every), QOpcUaContentFilterElement()
    element << QOpcUaContentFilterElement.FilterOperator.GreaterThanOrEqual
    element << words[0]
    element << QOpcUaLiteralOperand(QVariant(700), TYPES.UInt16)
    grave << element
    nodes = [self.client.node('ns=0;i=2253') for _ in range(2)]
    heard = [[], []]  # type: Any
    for node, rule, own in zip(nodes, (every, grave), heard):
      about = WATCH(0.)
      about.setQueueSize(10)
      about.setFilter(rule)
      node.eventOccurred.connect(lambda each, own=own: own.append(
          [part.value() for part in each]))
      which, status = self.told(
          node.enableMonitoringFinished,
          lambda: node.enableMonitoring(KINDS.EventNotifier, about))
      self.assertEqual((which, status), (KINDS.EventNotifier, GOOD))
    folder = self.client.node(FOLDER)

    def happen(severity: int) -> None:
      """Has the server tell of something."""
      _, _, status = self.told(
          folder.methodCallFinished, lambda: folder.callMethod(
              'ns=2;s=TriggerEvent', [(QVariant(severity), TYPES.UInt16)]))
      self.assertEqual(status, GOOD)

    happen(100)
    happen(700)
    self.until(lambda: len(heard[0]) == 2 and heard[1])
    self.assertEqual([each[0] for each in heard[0]], [100, 700])
    self.assertEqual([each[0] for each in heard[1]], [700])
    self.assertNotEqual(heard[1][0][1].text(), '')
    _, _, status = self.told(
        nodes[1].monitoringStatusChanged,
        lambda: nodes[1].modifyEventFilter(every))
    self.assertEqual(status, GOOD)
    happen(100)
    self.until(lambda: len(heard[1]) == 2)
    self.assertEqual(heard[1][1][0], 100)

  def test_what_was(self) -> None:
    """Three events of the past, at once and one after the other."""
    rule = WATCH.EventFilter()
    rule << QOpcUaSimpleAttributeOperand('Message')
    rule << QOpcUaSimpleAttributeOperand('Time')
    first, last = (QDateTime.fromMSecsSinceEpoch(LAST - each)
                   for each in (7200000, 0))
    node = self.client.node('ns=2;s=EventHistorian')
    states = QOpcUaHistoryReadResponse.State
    answer = node.readHistoryEvents(first, last, rule, 10)
    found, status = self.told(answer.readHistoryEventsFinished, lambda: 1)
    self.assertEqual((status, answer.state()), (GOOD, states.Finished))
    self.assertFalse(answer.hasMoreData())
    self.assertEqual([
        [each[0].value().text(), each[1].value().toMSecsSinceEpoch()]
        for each in found[0].events()], [
        ['Message %d' % (3 - each), LAST - each * 3600000]
        for each in (2, 1, 0)])
    asked = QOpcUaHistoryReadEventRequest()
    asked.setStartTimestamp(first)
    asked.setEndTimestamp(last)
    asked.setNumValuesPerNode(1)
    asked.setFilter(rule)
    asked.setNodesToRead([QOpcUaReadItem('ns=2;s=EventHistorian')])
    answer, counts = self.client.readHistoryEvents(asked), []
    self.told(answer.readHistoryEventsFinished, lambda: 1)
    while answer.hasMoreData() and len(counts) < 5:
      counts.append(answer.events()[0].count())
      self.told(answer.readHistoryEventsFinished, answer.readMoreData)
    self.assertEqual(counts, [1, 2])
    self.assertEqual(answer.events()[0].count(), 3)

  def test_references(self) -> None:
    """One node is shown in another folder as well, and no more."""
    other, organizes = 'ns=3;s=TestFolder2', 'ns=0;i=35'
    item = QOpcUaAddReferenceItem()
    item.setSourceNodeId(other)
    item.setReferenceTypeId(organizes)
    item.setIsForwardReference(True)
    item.setTargetNodeId(QOpcUaExpandedNodeId(NODE))
    item.setTargetNodeClass(QOpcUa.NodeClass.Variable)
    source, kind, target, isForward, status = self.told(
        self.client.addReferenceFinished,
        lambda: self.client.addReference(item))
    self.assertEqual(
        (source, kind, target.nodeId(), isForward, status),
        (other, organizes, NODE, True, GOOD))
    self.assertIn(NODE, self.below(other))
    out = QOpcUaDeleteReferenceItem()
    out.setSourceNodeId(other)
    out.setReferenceTypeId(organizes)
    out.setIsForwardReference(True)
    out.setTargetNodeId(QOpcUaExpandedNodeId(NODE))
    out.setDeleteBidirectional(True)
    *_, status = self.told(self.client.deleteReferenceFinished,
                           lambda: self.client.deleteReference(out))
    self.assertEqual(status, GOOD)
    self.assertNotIn(NODE, self.below(other))

  def below(self, name: str) -> Any:
    """The ids of what a folder holds."""
    asked, node = QOpcUaBrowseRequest(), self.client.node(name)
    asked.setBrowseDirection(QOpcUaBrowseRequest.BrowseDirection.Forward)
    asked.setReferenceTypeId(QOpcUa.ReferenceTypeId.Organizes)
    asked.setIncludeSubtypes(False)
    asked.setNodeClassMask(QOpcUa.NodeClass.Variable)
    found, status = self.told(
        node.browseFinished, lambda: node.browse(asked))
    self.assertEqual(status, GOOD)
    return [each.targetNodeId().nodeId() for each in found]

  def test_structures(self) -> None:
    """The structures the server has, asked by their ids, and one of the
    program's own beside them."""
    handler = QOpcUaGenericStructHandler(self.client)
    good, = self.told(handler.initializedChanged, handler.initialize)
    self.assertTrue(good)
    self.assertTrue(handler.initialized())
    number, kind = 'ns=0;i=296', QOpcUaGenericStructHandler.DataTypeKind
    self.assertEqual(handler.typeNameForTypeId(number), 'Argument')
    self.assertEqual(handler.dataTypeKindForTypeId(number), kind.Struct)
    self.assertFalse(handler.isAbstractTypeId(number))
    about = handler.structureDefinitionForTypeId(number)
    self.assertEqual(
        [each.name() for each in about.fields()][:2], ['Name', 'DataType'])
    coded = about.defaultEncodingId()
    self.assertEqual(handler.typeIdForBinaryEncodingId(coded), number)
    self.assertEqual(
        handler.typeNameForBinaryEncodingId(coded), 'Argument')
    self.assertEqual(
        handler.dataTypeKindForTypeId('ns=9;i=1'), kind.Unknown)
    field, own = QOpcUaStructureField(), QOpcUaStructureDefinition()
    field.setName('needle')
    field.setDataType('ns=0;i=6')
    field.setValueRank(-1)
    own.setDefaultEncodingId('ns=3;i=77')
    own.setFields([field])
    self.assertTrue(handler.addCustomStructureDefinition(
        own, 'ns=3;i=76', 'Hay'))
    value = handler.createGenericStructValueForTypeId('ns=3;i=76')
    self.assertEqual(value.typeName(), 'Hay')
    value.setFields({'needle': QVariant(5)})
    packed = handler.encode(value)
    self.assertEqual(packed.encodingTypeId(), 'ns=3;i=77')
    self.assertEqual(bytes(packed.encodedBody()), b'\x05\x00\x00\x00')
    back = handler.decode(packed)
    self.assertEqual((back.typeName(), dict(back.fields())['needle']),
                     ('Hay', 5))
