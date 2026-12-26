"""
TestNoTag asks what there is to ask where no tag is near: a target that is
none, an adapter that is none, and what the program tells in their place. It
filters messages by the records in them as well. By hand: Charon opens no
device, and has no second object for the rest.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from copy import copy
from typing import Any, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QByteArray, QCoreApplication

from tests.kept_test import KeptTest

if 'QtNfc' not in Rituals.getInstalledParts():
  raise SkipTest('QtNfc is not installed here')

from cutienator.QtNfc import QNdefFilter, QNdefMessage  # noqa: E402
from cutienator.QtNfc import QNdefNfcIconRecord  # noqa: E402
from cutienator.QtNfc import QNdefNfcSmartPosterRecord  # noqa: E402
from cutienator.QtNfc import QNdefNfcTextRecord, QNdefRecord  # noqa: E402
from cutienator.QtNfc import QNearFieldManager  # noqa: E402
from cutienator.QtNfc import QNearFieldTarget  # noqa: E402

TARGET, FORM = QNearFieldTarget, QNdefRecord.TypeNameFormat
ACCESS, ERROR = TARGET.AccessMethod, TARGET.Error


class TestNoTag(KeptTest):
  """QNearFieldTarget, QNearFieldManager and QNdefFilter."""

  @classmethod
  def setUpClass(cls) -> None:
    """Signals need an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def test_target(self) -> None:
    """A target that is none can nothing, and begins nothing."""
    one = QNearFieldTarget()
    self.assertEqual(bytes(one.uid()), b'')
    self.assertEqual(one.type(), TARGET.Type.ProprietaryTag)
    self.assertEqual(one.accessMethods(), ACCESS.UnknownAccess)
    self.assertFalse(one.hasNdefMessage())
    self.assertEqual(one.maxCommandLength(), 0)
    self.assertFalse(one.disconnect())
    for name, args in (
        ('readNdefMessages', ()), ('writeNdefMessages', ([QNdefMessage()],)),
        ('sendCommand', (QByteArray(b'\x30\x00'),))):
      with self.subTest(name=name):
        one, told = QNearFieldTarget(), []
        one.error.connect(lambda why, which: told.append(why))
        begun = getattr(one, name)(*args)
        self.assertFalse(begun.isValid())
        self.assertEqual(told, [ERROR.UnsupportedError])
        self.assertFalse(one.requestResponse(begun).isValid())
        #  It waits all the same, and tells afterwards that it did.
        self.assertFalse(one.waitForRequestCompleted(begun, 10))
        self.until(lambda: len(told) == 2)
        self.assertEqual(told[1], ERROR.TimeoutError)

  def test_told_by_the_program(self) -> None:
    """What a tag would tell, told by the program."""
    one, told = QNearFieldTarget(), []
    number = TARGET.RequestId()
    record = QNdefRecord()
    record.setTypeNameFormat(FORM.Mime)
    record.setType(QByteArray(b'text/hay'))
    record.setPayload(QByteArray(b'needle'))
    one.disconnected.connect(lambda: told.append('gone'))
    one.ndefMessageRead.connect(lambda message: told.append(
        [bytes(each.payload()) for each in message]))
    one.requestCompleted.connect(
        lambda which: told.append(which == number))
    one.error.connect(lambda why, which: told.append(
        (why, which == number)))
    one.disconnected.emit()
    one.ndefMessageRead.emit(QNdefMessage(record))
    one.requestCompleted.emit(number)
    one.error.emit(ERROR.NdefReadError, number)
    self.assertEqual(told, [
        'gone', [b'needle'], True, (ERROR.NdefReadError, True)])

  def test_number(self) -> None:
    """The number of a request, here of none: only a tag gives others."""
    kind = TARGET.RequestId
    one, other = kind(), kind()
    self.assertFalse(one.isValid())
    self.assertEqual(one.refCount(), 0)
    for same in (other, kind(one), copy(one)):
      self.assertTrue(one == same)
      self.assertFalse(one != same)
      self.assertFalse(one < same)
      self.assertFalse(same < one)

  def test_manager(self) -> None:
    """The manager looks for tags where it says it can, and nowhere else.
    With PC/SC, on Linux, Qt says so whether there is a reader or not."""
    one = QNearFieldManager()
    one.setUserInformation('needle')
    self.assertFalse(one.isSupported(ACCESS.UnknownAccess))
    isAble = one.isEnabled() and one.isSupported(ACCESS.NdefAccess)
    #  It may be begun, ended and begun again, with a word or without one.
    for words in (('no more',), ()):
      self.assertEqual(
          one.startTargetDetection(ACCESS.NdefAccess), isAble)
      one.stopTargetDetection(*words)

  def test_manager_told_by_the_program(self) -> None:
    """What an adapter would tell, told by the program: a target that comes
    is the one that goes."""
    one, target, told = QNearFieldManager(), QNearFieldTarget(), []
    state = QNearFieldManager.AdapterState
    one.adapterStateChanged.connect(told.append)
    one.targetDetectionStopped.connect(lambda: told.append('stopped'))
    one.targetDetected.connect(lambda each: told.append(('came', each)))
    one.targetLost.connect(lambda each: told.append(('went', each)))
    one.adapterStateChanged.emit(state.TurningOn)
    one.adapterStateChanged.emit(state.Online)
    one.targetDetected.emit(target)
    one.targetLost.emit(target)
    one.targetDetectionStopped.emit()
    self.assertEqual(told, [
        state.TurningOn, state.Online, ('came', target), ('went', target),
        'stopped'])

  @staticmethod
  def rule(kind: bytes, least: int, most: int) -> Any:
    """Gives what a filter wants of one type of record."""
    one = QNdefFilter.Record()
    one.typeNameFormat = FORM.Mime
    one.type = QByteArray(kind)
    one.minimum, one.maximum = least, most
    return one

  @staticmethod
  def message(*kinds: bytes) -> QNdefMessage:
    """Gives a message with a record of each type."""
    found = []  # type: List[QNdefRecord]
    for kind in kinds:
      one = QNdefRecord()
      one.setTypeNameFormat(FORM.Mime)
      one.setType(QByteArray(kind))
      found.append(one)
    return QNdefMessage(found)

  def test_rule(self) -> None:
    """A rule keeps its four parts, and a copy keeps its own."""
    one = self.rule(b'text/hay', 1, 3)
    same = QNdefFilter.Record(one)
    one.type, one.maximum = QByteArray(b'other'), 9
    self.assertEqual(
        (same.typeNameFormat, bytes(same.type), same.minimum, same.maximum),
        (FORM.Mime, b'text/hay', 1, 3))
    self.assertEqual((bytes(one.type), one.maximum), (b'other', 9))

  def test_filter(self) -> None:
    """Only a message with the right number of each record goes through."""
    one = QNdefFilter()
    self.assertTrue(one.appendRecord(self.rule(b'a/a', 1, 2)))
    self.assertTrue(one.appendRecord(self.rule(b'b/b', 0, 1)))
    #  At least 3 and at most 2 is no rule.
    self.assertFalse(one.appendRecord(self.rule(b'c/c', 3, 2)))
    self.assertEqual(one.recordCount(), 2)
    self.assertEqual(
        [(bytes(each.type), each.minimum, each.maximum)
         for each in (one.recordAt(0), one.recordAt(1))],
        [(b'a/a', 1, 2), (b'b/b', 0, 1)])
    for kinds, isThrough in (
        ((b'a/a',), True), ((b'a/a', b'b/b'), True),
        ((b'b/b', b'a/a', b'a/a'), True), ((b'b/b',), False),
        ((b'a/a',) * 3, False), ((b'a/a', b'c/c'), False)):
      with self.subTest(kinds=kinds):
        self.assertEqual(one.match(self.message(*kinds)), isThrough)
    for at in (-1, 2):
      with self.subTest(at=at):
        with self.assertRaises(IndexError):
          one.recordAt(at)

  def test_poster(self) -> None:
    """The title in one language and the picture of one type go, and the
    others stay."""
    one = QNdefNfcSmartPosterRecord()
    plain = QNdefNfcTextRecord.Encoding.Utf8
    for text, language in (('needle', 'en'), ('naal', 'da')):
      self.assertTrue(one.addTitle(text, language, plain))
    one.addIcon(QByteArray(b'image/png'), QByteArray(b'one'))
    one.addIcon(QByteArray(b'image/gif'), QByteArray(b'two'))
    self.assertFalse(one.removeTitle('fr'))
    self.assertTrue(one.removeTitle('en'))
    self.assertFalse(one.removeTitle('en'))
    self.assertEqual(
        [each.text() for each in one.titleRecords()], ['naal'])
    self.assertFalse(one.removeIcon(QByteArray(b'image/bmp')))
    self.assertTrue(one.removeIcon(QByteArray(b'image/png')))
    found = [*one.iconRecords()]
    self.assertEqual([type(each) for each in found], [QNdefNfcIconRecord])
    self.assertEqual(bytes(found[0].data()), b'two')
    self.assertEqual((one.titleCount(), one.iconCount()), (1, 1))
