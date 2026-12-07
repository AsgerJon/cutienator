"""
TestLedgerByHandQtOpcUa tests the functions of QtOpcUa written by hand on
2026-12-07 in the place of their stubs: the references Qt gives to the
lists and the map a value holds ('discoveryUrlsRef', 'axisStepsRef',
'fieldsRef' and the others), the list of the enum 'QOpcUa.UaStatusCode'
('operandStatusCodes', 'selectClauseResults' and their setters), the map
'QHash<quint32, QOpcUa::UaStatusCode>' of
QOpcUaMonitoringParameters.failedTriggeredItemsStatus, and
QOpcUaNode.callMethod and writeAttributes. They run against the real
target files. A check that calls into Qt is skipped where the Qt of the
machine has no QtOpcUa, or the target file of QtOpcUa lacks the rituals
written by hand on 2026-12-07, saying so: the four horsemen build them.
What Python refuses before C++ is checked everywhere.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import sys
import weakref
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest
from worktoy.waitaminute.dispatch import DispatchException

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable


def _app() -> Any:
  """Gives the QCoreApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


class TestLedgerByHandQtOpcUa(BaseTest):
  """The items of group qtopcua, written by hand."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QObject wants."""
    cls.app = _app()

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet, or on a QtOpcUa the
    Qt of this machine does not have."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs QtOpcUa and the target files of the next four '
                    'horsemen run: %s' % str(missing)[:120])

  #  The references to a list a value holds

  def test_discovery_urls_ref(self) -> None:
    """A change made through the reference is a change of the object."""
    from cutienator.QtCore import QStringList
    from cutienator.QtOpcUa import QOpcUaApplicationDescription

    def run() -> None:
      """Sets two urls, adds one through the reference."""
      description = QOpcUaApplicationDescription()
      description.setDiscoveryUrls(['opc.tcp://a:4840', 'opc.tcp://b:4840'])
      urls = description.discoveryUrlsRef()
      self.assertIsInstance(urls, QStringList)
      self.assertEqual(len(urls), 2)
      urls.append('opc.tcp://c:4840')
      self.assertEqual(
          list(description.discoveryUrls()),
          ['opc.tcp://a:4840', 'opc.tcp://b:4840', 'opc.tcp://c:4840'])

    def held() -> Any:
      """Gives the reference and a weak reference to its holder, which
      nothing else holds."""
      description = QOpcUaApplicationDescription()
      description.setDiscoveryUrls(['opc.tcp://d:4840'])
      return description.discoveryUrlsRef(), weakref.ref(description)

    self._orSkip(run)
    urls, watched = self._orSkip(held)
    gc.collect()
    self.assertIsNotNone(watched())
    self.assertEqual(list(urls), ['opc.tcp://d:4840'])
    del urls
    gc.collect()
    self.assertIsNone(watched())

  def test_array_dimensions_ref(self) -> None:
    """The dimensions of an argument, changed in place."""
    from cutienator.QtCore import QList
    from cutienator.QtOpcUa import QOpcUaArgument

    def run() -> None:
      """Two dimensions, a third added through the reference."""
      argument = QOpcUaArgument()
      argument.setArrayDimensions([2, 3])
      dimensions = argument.arrayDimensionsRef()
      self.assertIsInstance(dimensions, QList['quint32'])
      dimensions.append(4294967295)
      self.assertEqual(
          list(argument.arrayDimensions()), [2, 3, 4294967295])

    self._orSkip(run)

  def test_axis_steps_ref(self) -> None:
    """The steps of an axis, changed in place."""
    from cutienator.QtCore import QList
    from cutienator.QtOpcUa import QOpcUaAxisInformation

    def run() -> None:
      """Two steps, a third added through the reference."""
      axis = QOpcUaAxisInformation()
      axis.setAxisSteps([0.5, 1.5])
      steps = axis.axisStepsRef()
      self.assertIsInstance(steps, QList[float])
      steps.append(-2.25)
      self.assertEqual(list(axis.axisSteps()), [0.5, 1.5, -2.25])

    self._orSkip(run)

  def test_attribute_operand_browse_path_ref(self) -> None:
    """The browse path of an attribute operand, changed in place."""
    from cutienator.QtCore import QList
    from cutienator.QtOpcUa import QOpcUaAttributeOperand
    from cutienator.QtOpcUa import QOpcUaRelativePathElement

    def run() -> None:
      """An empty path, an element added through the reference."""
      operand = QOpcUaAttributeOperand()
      path = operand.browsePathRef()
      self.assertIsInstance(path, QList[QOpcUaRelativePathElement])
      self.assertEqual(len(path), 0)
      element = QOpcUaRelativePathElement()
      element.setIsInverse(True)
      path.append(element)
      self.assertEqual(len(operand.browsePath()), 1)
      self.assertTrue(operand.browsePath()[0].isInverse())

    self._orSkip(run)

  def test_simple_attribute_operand_browse_path_ref(self) -> None:
    """The browse path of a simple attribute operand, changed in place."""
    from cutienator.QtCore import QList
    from cutienator.QtOpcUa import QOpcUaQualifiedName
    from cutienator.QtOpcUa import QOpcUaSimpleAttributeOperand

    def run() -> None:
      """An empty path, a name added through the reference."""
      operand = QOpcUaSimpleAttributeOperand()
      path = operand.browsePathRef()
      self.assertIsInstance(path, QList[QOpcUaQualifiedName])
      name = QOpcUaQualifiedName()
      name.setName('Temperature')
      name.setNamespaceIndex(2)
      path.append(name)
      self.assertEqual(operand.browsePath()[0].name(), 'Temperature')
      self.assertEqual(operand.browsePath()[0].namespaceIndex(), 2)

    self._orSkip(run)

  def test_filter_operands_ref(self) -> None:
    """The operands of a content filter element, changed in place."""
    from cutienator.QtCore import QList, QVariant
    from cutienator.QtOpcUa import QOpcUaContentFilterElement

    def run() -> None:
      """An operand added through the reference."""
      element = QOpcUaContentFilterElement()
      operands = element.filterOperandsRef()
      self.assertIsInstance(operands, QList[QVariant])
      operands.append(QVariant(17))
      self.assertEqual(len(element.filterOperands()), 1)
      self.assertEqual(element.filterOperands()[0].value(), 17)

    self._orSkip(run)

  def test_value_array_ref(self) -> None:
    """The values of a multi dimensional array, changed in place."""
    from cutienator.QtCore import QList, QVariant
    from cutienator.QtOpcUa import QOpcUaMultiDimensionalArray

    def run() -> None:
      """A value added through the reference."""
      array = QOpcUaMultiDimensionalArray()
      values = array.valueArrayRef()
      self.assertIsInstance(values, QList[QVariant])
      values.append(QVariant('x'))
      self.assertEqual(array.valueArray()[0].value(), 'x')

    self._orSkip(run)

  def test_user_identity_tokens_ref(self) -> None:
    """The token policies of an endpoint, changed in place."""
    from cutienator.QtCore import QList
    from cutienator.QtOpcUa import QOpcUaEndpointDescription
    from cutienator.QtOpcUa import QOpcUaUserTokenPolicy

    def run() -> None:
      """A policy added through the reference."""
      endpoint = QOpcUaEndpointDescription()
      tokens = endpoint.userIdentityTokensRef()
      self.assertIsInstance(tokens, QList[QOpcUaUserTokenPolicy])
      policy = QOpcUaUserTokenPolicy()
      policy.setPolicyId('anonymous')
      tokens.append(policy)
      self.assertEqual(
          endpoint.userIdentityTokens()[0].policyId(), 'anonymous')

    self._orSkip(run)

  def test_where_clause_results_ref(self) -> None:
    """The where clause results of an event filter, changed in place."""
    from cutienator.QtCore import QList
    from cutienator.QtOpcUa import QOpcUa, QOpcUaEventFilterResult
    from cutienator.QtOpcUa import QOpcUaContentFilterElementResult

    def run() -> None:
      """A result added through the reference."""
      result = QOpcUaEventFilterResult()
      where = result.whereClauseResultsRef()
      self.assertIsInstance(where, QList[QOpcUaContentFilterElementResult])
      one = QOpcUaContentFilterElementResult()
      one.setStatusCode(QOpcUa.UaStatusCode.BadFilterOperandInvalid)
      where.append(one)
      self.assertEqual(
          result.whereClauseResults()[0].statusCode(),
          QOpcUa.UaStatusCode.BadFilterOperandInvalid)

    self._orSkip(run)

  def test_fields_ref(self) -> None:
    """The fields of a generic struct value, changed in place."""
    from cutienator.QtCore import QHash, QVariant
    from cutienator.QtOpcUa import QOpcUaGenericStructValue

    def run() -> None:
      """A field put in through the reference."""
      value = QOpcUaGenericStructValue()
      fields = value.fieldsRef()
      self.assertIsInstance(fields, QHash[str, QVariant])
      fields.insert('speed', QVariant(3.5))
      self.assertEqual(value.fields()['speed'].value(), 3.5)
      self.assertEqual(len(value.fieldsRef()), 1)

    self._orSkip(run)

  #  The list of QOpcUa::UaStatusCode

  def test_status_code_list_class(self) -> None:
    """The list of the enum exists once a class giving it is brought in,
    and holds members alone."""
    from cutienator.QtCore import QList
    from cutienator.QtOpcUa import QOpcUa, QOpcUaEventFilterResult
    from cutienator.QtOpcUa import QOpcUaContentFilterElementResult
    kind = QList[QOpcUa.UaStatusCode]
    self.assertIs(kind, QOpcUaEventFilterResult._createUaStatusCodeList())
    self.assertIs(
        kind, QOpcUaContentFilterElementResult._createUaStatusCodeList())
    kind([QOpcUa.UaStatusCode.Good, QOpcUa.UaStatusCode.Bad])
    with self.assertRaises(TypeError):
      kind([QOpcUa.UaStatusCode.Good, 0])

  def test_operand_status_codes(self) -> None:
    """Set, read back, and changed through the reference."""
    from cutienator.QtCore import QList
    from cutienator.QtOpcUa import QOpcUa
    from cutienator.QtOpcUa import QOpcUaContentFilterElementResult
    codes = QOpcUa.UaStatusCode

    def run() -> None:
      """The largest code Qt names and the smallest, both ways in."""
      result = QOpcUaContentFilterElementResult()
      result.setOperandStatusCodes([codes.Good, codes.BadInternalError])
      found = result.operandStatusCodes()
      self.assertIsInstance(found, QList[codes])
      self.assertEqual(list(found), [codes.Good, codes.BadInternalError])
      result.setOperandStatusCodes((codes.Uncertain,))
      self.assertEqual(list(result.operandStatusCodes()), [codes.Uncertain])
      result.setOperandStatusCodes(QList[codes]([codes.Bad]))
      result.operandStatusCodesRef().append(codes.BadTimeout)
      self.assertEqual(
          list(result.operandStatusCodes()), [codes.Bad, codes.BadTimeout])

    self._orSkip(run)

  def test_select_clause_results(self) -> None:
    """Set, read back, and changed through the reference."""
    from cutienator.QtCore import QList
    from cutienator.QtOpcUa import QOpcUa, QOpcUaEventFilterResult
    codes = QOpcUa.UaStatusCode

    def run() -> None:
      """Two codes, a third added through the reference."""
      result = QOpcUaEventFilterResult()
      result.setSelectClauseResults([codes.Good, codes.BadNodeIdUnknown])
      self.assertEqual(
          list(result.selectClauseResults()),
          [codes.Good, codes.BadNodeIdUnknown])
      result.selectClauseResultsRef().append(codes.Good)
      self.assertEqual(len(result.selectClauseResults()), 3)
      self.assertIsInstance(result.selectClauseResults(), QList[codes])

    self._orSkip(run)

  def test_status_code_list_refusals(self) -> None:
    """A number, text or a list of another kind never reaches C++."""
    from cutienator.QtCore import QList
    from cutienator.QtOpcUa import QOpcUa, QOpcUaEventFilterResult
    from cutienator.QtOpcUa import QOpcUaContentFilterElementResult
    result = QOpcUaContentFilterElementResult()
    with self.assertRaises(TypeError):
      result.setOperandStatusCodes([0])
    with self.assertRaises(TypeError):
      result.setOperandStatusCodes(QList[int]([0]))
    events = QOpcUaEventFilterResult()
    with self.assertRaises(TypeError):
      events.setSelectClauseResults(('Good',))
    with self.assertRaises(TypeError):
      events.setSelectClauseResults([QOpcUa.Types.Double])
    with self.assertRaises(DispatchException):
      events.setSelectClauseResults(QOpcUa.UaStatusCode.Good)

  #  The map QHash<quint32, QOpcUa::UaStatusCode>

  def test_failed_triggered_items_status(self) -> None:
    """Set and read back, the largest id a quint32 holds among them."""
    from cutienator.QtCore import QHash
    from cutienator.QtOpcUa import QOpcUa, QOpcUaMonitoringParameters
    codes = QOpcUa.UaStatusCode
    kind = QHash['quint32', codes]
    self.assertIs(
        kind, QOpcUaMonitoringParameters._createUaStatusCodeHash())

    def run() -> None:
      """A dict in, a map out."""
      parameters = QOpcUaMonitoringParameters()
      wanted = {0: codes.BadMonitoredItemIdInvalid,
                4294967295: codes.BadTooManyMonitoredItems}
      parameters.setFailedTriggeredItemsStatus(wanted)
      found = parameters.failedTriggeredItemsStatus()
      self.assertIsInstance(found, kind)
      self.assertEqual(dict(found.items()), wanted)
      parameters.setFailedTriggeredItemsStatus(kind({7: codes.Good}))
      self.assertEqual(
          dict(parameters.failedTriggeredItemsStatus().items()),
          {7: codes.Good})

    self._orSkip(run)

  def test_failed_triggered_items_status_refusals(self) -> None:
    """A key a quint32 cannot hold, or a wrong key or value."""
    from cutienator.QtCore import QHash, QVariant
    from cutienator.QtOpcUa import QOpcUa, QOpcUaMonitoringParameters
    good = QOpcUa.UaStatusCode.Good
    parameters = QOpcUaMonitoringParameters()
    with self.assertRaises(OverflowError):
      parameters.setFailedTriggeredItemsStatus({-1: good})
    with self.assertRaises(OverflowError):
      parameters.setFailedTriggeredItemsStatus({4294967296: good})
    with self.assertRaises(TypeError):
      parameters.setFailedTriggeredItemsStatus({1: 0})
    with self.assertRaises(TypeError):
      parameters.setFailedTriggeredItemsStatus({'1': good})
    with self.assertRaises(TypeError):
      parameters.setFailedTriggeredItemsStatus({True: good})
    with self.assertRaises(TypeError):
      parameters.setFailedTriggeredItemsStatus(QHash[str, QVariant]())

  #  QOpcUaNode.callMethod and writeAttributes

  def _nodeAlone(self) -> Any:
    """Gives a cute QOpcUaNode standing for no C++ object, for the
    checks below, which stop before C++ and so run where the Qt of the
    machine has no QtOpcUa."""
    from cutienator.QtOpcUa import QOpcUaNode
    return QOpcUaNode.__new__(QOpcUaNode)

  def test_typed_variant_pairs(self) -> None:
    """A value is made a QVariant, as C++ makes the pair."""
    from cutienator.QtCore import QVariant
    from cutienator.QtOpcUa import QOpcUa, QOpcUaNode
    types = QOpcUa.Types
    pairs = QOpcUaNode._makeTypedVariantPairs(
        [(4, types.Int32), (QVariant(2.5), types.Double),
         ['text', types.String]])
    self.assertEqual(len(pairs), 3)
    for value, valueType in pairs:
      self.assertIsInstance(value, QVariant)
    self.assertEqual(pairs[0][0].value(), 4)
    self.assertEqual(pairs[1][0].value(), 2.5)
    self.assertEqual(pairs[2][0].value(), 'text')
    self.assertEqual(pairs[0][1], types.Int32)
    self.assertEqual(QOpcUaNode._makeTypedVariantPairs(()), [])
    #  A type is taken as every signature naming the enum takes it: the
    #  number or the name Qt gives a member.
    named = QOpcUaNode._makeTypedVariantPairs(
        [(1, 11), (1, 'Double'), (1, 4294967295)])
    self.assertEqual([pair[1] for pair in named],
                     [types.Int64, types.Double, types.Undefined])

  def test_call_method_refusals(self) -> None:
    """No pair, a value no QVariant is made of, or a type that is no
    member, nor a number or a name Qt gives one."""
    from cutienator.QtOpcUa import QOpcUa
    node = self._nodeAlone()
    double = QOpcUa.Types.Double
    with self.assertRaises(TypeError):
      node.callMethod('ns=3;s=Multiply', [(2.0,)])
    with self.assertRaises(TypeError):
      node.callMethod('ns=3;s=Multiply', [(2.0, double, 1)])
    with self.assertRaises(TypeError):
      node.callMethod('ns=3;s=Multiply', [(object(), double)])
    with self.assertRaises(TypeError):
      node.callMethod('ns=3;s=Multiply', [(2.0, 99)])
    with self.assertRaises(TypeError):
      node.callMethod('ns=3;s=Multiply', [(2.0, True)])
    with self.assertRaises(TypeError):
      node.callMethod('ns=3;s=Multiply', [(2.0, 'Nothing')])
    with self.assertRaises(TypeError):
      node.callMethod('ns=3;s=Multiply', [None])
    with self.assertRaises(DispatchException):
      node.callMethod(5, [])

  def test_call_method_and_write_attributes_unconnected(self) -> None:
    """A node of no client: Qt gives False for both, having been handed
    the list and the map, as for a client that is not connected."""
    from cutienator.QtCore import QMap, QVariant
    from cutienator.QtOpcUa import QOpcUa, QOpcUaNode
    types = QOpcUa.Types
    attribute = QOpcUa.NodeAttribute

    def run() -> None:
      """Both functions, each form, on a node Qt made with no client."""
      node = QOpcUaNode(None, None)
      self.assertIs(node.callMethod('ns=3;s=Reset'), False)
      self.assertIs(node.callMethod(
          'ns=3;s=Multiply',
          [(4, types.Int32), (QVariant(2.5), types.Double),
           ('text', 'String')]), False)
      self.assertIs(node.callMethod(
          'ns=3;s=Many', tuple((i, types.Int64) for i in range(200))),
          False)
      self.assertIs(node.writeAttributes({attribute.Value: 42}), False)
      self.assertIs(node.writeAttributes(
          {attribute.Value: 42, attribute.DisplayName: 'x'}, types.Int32),
          False)
      self.assertIs(node.writeAttributes(
          QMap[attribute, QVariant]({attribute.Value: QVariant(1)}),
          types.Int32), False)

    self._orSkip(run)

  def test_attribute_map_class(self) -> None:
    """Qt's 'QOpcUaNode::AttributeMap' exists, keyed by members."""
    from cutienator.QtCore import QMap, QVariant
    from cutienator.QtOpcUa import QOpcUa, QOpcUaNode
    kind = QMap[QOpcUa.NodeAttribute, QVariant]
    self.assertIs(kind, QOpcUaNode._createAttributeMap())
    kind({QOpcUa.NodeAttribute.Value: QVariant(1)})
    with self.assertRaises(TypeError):
      kind({4096: QVariant(1)})

  def test_write_attributes_refusals(self) -> None:
    """A join for a key, a number for a key, a value no QVariant is made
    of, or a map of another kind."""
    from cutienator.QtCore import QHash, QVariant
    from cutienator.QtOpcUa import QOpcUa
    node = self._nodeAlone()
    attribute = QOpcUa.NodeAttribute
    with self.assertRaises(TypeError):
      node.writeAttributes({attribute.Value | attribute.DisplayName: 1})
    with self.assertRaises(TypeError):
      node.writeAttributes({4096: 1})
    with self.assertRaises(TypeError):
      node.writeAttributes({attribute.Value: object()})
    with self.assertRaises(DispatchException):
      node.writeAttributes(QHash[str, QVariant]())
