"""
TestSmallThings asks the classes of QtOpcUa that hold a few values each for
what they were given, and the ones that ask the program for a word. No server
is needed. By hand: Charon has no words for a class inside another one, and
none to hand over for a list of them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import struct
from typing import Any
from unittest import SkipTest

from cutienator.QtCore import QByteArray, QDateTime, QDebug, QVariant
from cutienator.occult import Rituals

from tests.charon_test import CharonTest

if 'QtOpcUa' not in Rituals.getInstalledParts():
  raise SkipTest('QtOpcUa is not installed here')

from cutienator.QtOpcUa import QOpcUaApplicationDescription
from cutienator.QtOpcUa import QOpcUaApplicationRecordDataType
from cutienator.QtOpcUa import QOpcUaAuthenticationInformation
from cutienator.QtOpcUa import QOpcUaBinaryDataEncoding
from cutienator.QtOpcUa import QOpcUaContentFilterElement
from cutienator.QtOpcUa import QOpcUaExtensionObject, QOpcUaGdsClient
from cutienator.QtOpcUa import QOpcUaGenericStructValue
from cutienator.QtOpcUa import QOpcUaHistoryReadEventRequest
from cutienator.QtOpcUa import QOpcUaKeyPair, QOpcUaLocalizedText
from cutienator.QtOpcUa import QOpcUaMonitoringParameters
from cutienator.QtOpcUa import QOpcUaMultiDimensionalArray, QOpcUaPlugin
from cutienator.QtOpcUa import QOpcUaQualifiedName, QOpcUaReadItem
from cutienator.QtOpcUa import QOpcUaSimpleAttributeOperand
from cutienator.QtOpcUa import QOpcUaStructureDefinition
from cutienator.QtOpcUa import QOpcUaUserTokenPolicy, QOpcUaX509Extension

WATCH = QOpcUaMonitoringParameters
FILTER, EVENTS = WATCH.DataChangeFilter, WATCH.EventFilter


class OwnPlugin(QOpcUaPlugin):
  """A plugin of the program, that notes what it is asked for."""

  def createClient(self, about: Any) -> Any:
    """Has none to give."""
    self.asked = {name: value.value() for name, value in about.items()}
    return None


class TestSmallThings(CharonTest):
  """Values of QtOpcUa."""

  def test_only_large_changes(self) -> None:
    """When a change is told, and how large it has to be."""
    one = FILTER()
    self.assertEqual(
        (one.trigger(), one.deadbandType(), one.deadbandValue()),
        (FILTER.DataChangeTrigger.Status, FILTER.DeadbandType.NULL, 0.))
    one.setTrigger(FILTER.DataChangeTrigger.StatusOrValueOrTimestamp)
    one.setDeadbandType(FILTER.DeadbandType.Percent)
    one.setDeadbandValue(2.5)
    other = FILTER(one)
    one.setDeadbandValue(3.)
    self.assertEqual(
        (other.trigger(), other.deadbandType(), other.deadbandValue()),
        (FILTER.DataChangeTrigger.StatusOrValueOrTimestamp,
         FILTER.DeadbandType.Percent, 2.5))
    self.assertFalse(one == other)

  def test_which_events(self) -> None:
    """The parts of an event and its rules: set, and added to where they
    lie."""
    one, rule = EVENTS(), QOpcUaContentFilterElement()
    rule.setFilterOperator(rule.FilterOperator.IsNull)
    names = [QOpcUaSimpleAttributeOperand(word) for word in ('Hay', 'Cow')]
    one.setSelectClauses(names)
    one.setWhereClause([rule])
    self.assertEqual([each.browsePath()[0].name()
                      for each in one.selectClauses()], ['Hay', 'Cow'])
    self.assertEqual(
        [each.filterOperator() for each in one.whereClause()],
        [rule.FilterOperator.IsNull])
    one.selectClausesRef().append(QOpcUaSimpleAttributeOperand('Barn'))
    one.whereClauseRef().append(rule)
    self.assertEqual([each.browsePath()[0].name()
                      for each in one.selectClauses()],
                     ['Hay', 'Cow', 'Barn'])
    self.assertEqual(len(one.whereClause()), 2)
    first, last = (QDateTime.fromMSecsSinceEpoch(each) for each in (5, 9))
    asked = QOpcUaHistoryReadEventRequest(
        [QOpcUaReadItem('ns=1;i=4')], first, last, one)
    self.assertTrue(asked.filter() == one)
    self.assertFalse(asked.filter() == EVENTS())
    self.assertEqual(
        (asked.startTimestamp(), asked.endTimestamp(),
         [each.nodeId() for each in asked.nodesToRead()]),
        (first, last, ['ns=1;i=4']))

  def test_items_that_follow(self) -> None:
    """The numbers of the items one item sets going."""
    one = WATCH(100.)
    self.assertEqual({*one.triggeredItemIds()}, set())
    one.setTriggeredItemIds({7, 9, 4294967295})
    self.assertEqual({*one.triggeredItemIds()}, {7, 9, 4294967295})

  def test_record_of_a_program(self) -> None:
    """Where it is found and what it can do; two the same are equal."""
    one, other = (QOpcUaApplicationRecordDataType() for _ in range(2))
    #  Qt 6.12 leaves the type of a new one to chance.
    for each in (one, other):
      each.setApplicationType(
          QOpcUaApplicationDescription.ApplicationType.Server)
    self.assertTrue(one == other)
    one.setDiscoveryUrls(['opc.tcp://a', 'opc.tcp://b'])
    self.assertFalse(one == other)
    other.setDiscoveryUrls(one.discoveryUrls())
    self.assertTrue(one == other)
    one.setServerCapabilityIdentifiers(['NA', 'LDS'])
    self.assertFalse(one == other)
    self.assertEqual([*one.discoveryUrls()], ['opc.tcp://a', 'opc.tcp://b'])
    self.assertEqual([*one.serverCapabilityIdentifiers()], ['NA', 'LDS'])

  def test_bytes_as_the_wire_has_them(self) -> None:
    """Read and written one after the other, from a place on; and never
    from one in front of them (the ledger's P379)."""
    data = QByteArray(struct.pack('<iid', 5, -7, 2.5))
    one = QOpcUaBinaryDataEncoding(data)
    self.assertEqual((one.offset(), one.decode(int)), (0, (5, True)))
    self.assertEqual((one.offset(), one.decode(int)), (4, (-7, True)))
    copy = QOpcUaBinaryDataEncoding(one)
    self.assertEqual((copy.offset(), copy.decode(float)), (8, (2.5, True)))
    self.assertEqual((copy.offset(), one.offset()), (16, 8))
    self.assertEqual(copy.decode(int), (0, False))
    with self.assertRaises(ValueError):
      one.setOffset(-4)
    self.assertEqual(one.offset(), 8)
    one.setOffset(4)
    self.assertEqual(one.decode(int), (-7, True))
    #  Qt 6.12 keeps the byte at the place as well.
    one.setOffset(3)
    one.truncateBufferToOffset()
    self.assertEqual(bytes(data), struct.pack('<i', 5))
    held = QOpcUaExtensionObject()
    coder = QOpcUaBinaryDataEncoding(held)
    self.assertTrue(coder.encode(9))
    self.assertEqual(bytes(held.encodedBody()), struct.pack('<i', 9))

  def test_no_data_of_qt(self) -> None:
    """The data of an extension is Qt's own to hand over: C++ lets no
    program do it, and Python neither (the ledger's P378)."""
    for one in (None, 0, 5):
      with self.subTest(one=one), self.assertRaises(TypeError):
        QOpcUaX509Extension(one)
    self.assertFalse(QOpcUaX509Extension().critical())

  def test_numbers_in_rows(self) -> None:
    """Room for a table by its measures alone."""
    one = QOpcUaMultiDimensionalArray([2, 3])
    self.assertEqual([*one.arrayDimensions()], [2, 3])
    self.assertEqual(len(one.valueArray()), 6)
    self.assertTrue(one.isValid())
    self.assertTrue(one.setValue([1, 2], QVariant(8)))
    self.assertEqual(
        (one.value([1, 2]).value(), one.arrayIndex([1, 2])), (8, 5))
    self.assertFalse(one.setValue([2, 0], QVariant(8)))

  def test_in_words(self) -> None:
    """What QDebug writes."""
    self.assertEqual(
        self.debugged(QOpcUaLocalizedText('en', 'Hay')),
        'QOpcUaLocalizedText("en", "Hay") ')
    #  Qt 6.12 writes the name so.
    self.assertEqual(
        self.debugged(QOpcUaQualifiedName(3, 'needle')).lower(),
        'qopcuaqualifiedname(3, "needle") ')
    one = QOpcUaGenericStructValue(
        'Hay', 'ns=3;i=1', QOpcUaStructureDefinition())
    self.assertIn('Hay', self.debugged(one))
    self.assertEqual(self.debugged(one).strip(), one.toString())
    #  'debug << one' asks QDebug first; each class has a way of its own.
    for each in (one, QOpcUaLocalizedText('en', 'Hay'),
                 QOpcUaQualifiedName(3, 'needle')):
      with self.subTest(each=type(each).__name__):
        out = QByteArray()
        each.__rlshift__(QDebug(out))
        self.assertEqual(bytes(out).decode(), self.debugged(each))

  def test_the_program_is_asked(self) -> None:
    """Qt hands a value over to be filled in: who logs in, and the word of
    a key."""
    client = QOpcUaGdsClient()
    client.authenticationRequired.connect(
        lambda about: about.setUsernameAuthentication('me', 'secret'))
    about = QOpcUaAuthenticationInformation()
    client.authenticationRequired.emit(about)
    self.assertEqual(about.authenticationType(),
                     QOpcUaUserTokenPolicy.TokenType.Username)
    self.assertEqual(about.authenticationData().value(), ('me', 'secret'))
    pair, seen = QOpcUaKeyPair(), []  # type: Any

    def tell(text: Any, longest: int, isWriting: bool) -> None:
      """Puts the word into the text."""
      seen.append((longest, isWriting))
      text.append('word')

    pair.passphraseNeeded.connect(tell)
    self.assertEqual(pair.passphraseNeeded.emit('', 40, True), 'word')
    self.assertEqual(seen, [(40, True)])

  def test_plugin_of_the_program(self) -> None:
    """Qt asks it for a client, with what it was told."""
    one = OwnPlugin()
    self.takeForQts(one)
    self.assertIsNone(QOpcUaPlugin.createClient(
        one, {'hay': QVariant(3)}))
    self.assertEqual(one.asked, {'hay': 3})
