"""
TestFunctionTemplatesRestOpcuaSerialbus tests the templates of Qt's
QModbusPdu and QOpcUaBinaryDataEncoding, written by hand on 2026-12-06:
the type C++ writes in angle brackets is an argument, as
'decode<quint16>(success)' is 'decode(quint16)', a type C++ takes from
an argument is that of the value given, and any number of arguments is
Python's '*args'. They run against the real target files. Where a check
stands on a ritual this machine cannot run (one written by hand on
2026-12-06, or one of a part of Qt not installed here, as QtOpcUa on
gcheap and on his PC), it is skipped, saying so: the four horsemen build
them. What is refused before C++ is checked everywhere.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable


def _app() -> Any:
  """Gives the QCoreApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


class TestFunctionTemplatesRestOpcuaSerialbus(BaseTest):
  """The templates of QModbusPdu and of QOpcUaBinaryDataEncoding."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which QDataStream does without, made anyway as
    in the other tests."""
    cls.app = _app()

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual this machine cannot run."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs a ritual this machine cannot run yet: %s'
                    % str(missing)[:120])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QModbusPdu  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QOpcUaBinaryDataEncoding  # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_opc_ua_rituals_have_sigils(self) -> None:
    """Every ritual the cute functions pick is in the sigil file, taking
    what they hand it."""
    from cutienator.occult import Rituals
    from cutienator.QtOpcUa import QOpcUaBinaryDataEncoding as Coding
    sigils = Rituals.getSigils('QtOpcUa')
    keys = (('bool', 'bool'), ('qint32', 'whole'), ('double', 'fraction'),
            ('QString', 'text'), ('QByteArray', 'bytes'),
            ('qint8', 'whole'), ('quint8', 'whole'), ('qint16', 'whole'),
            ('quint16', 'whole'), ('quint32', 'whole'),
            ('qint64', 'whole'), ('quint64', 'whole'),
            ('float', 'fraction'), ('QOpcUa::UaStatusCode', 'code'),
            ('QString, QOpcUa::Types::NodeId', 'text'),
            ('QUuid', 'object'), ('QOpcUaRange', 'object'))
    for step in ('decode', 'encode'):
      for key, crossing in keys:
        ritual, told = Coding._findCodingRitual(step, key, crossing)
        self.assertIn(ritual, sigils)
        #  The encoding, what is told, and the bool or the value.
        self.assertEqual(len(sigils[ritual]) - 1, 2 + len(told))
    for name in ('bool', 'qint8', 'quint8', 'qint16', 'quint16',
                 'quint64', 'float', 'double'):
      self.assertIn('ritual_cute_opc_ua_upper_bound_%s' % name, sigils)
    for name, count in (('decode_array', 3), ('encode_array', 3),
                        ('decode_value_array_or_scalar', 4),
                        ('encode_value_array_or_scalar', 3)):
      self.assertEqual(len(sigils['ritual_cute_opc_ua_' + name]) - 1,
                       count)

  def test_opc_ua_refusals(self) -> None:
    """What C++ refuses as it compiles, a number too large and a list
    cutienator has no list of Qt of are refused before C++."""
    from worktoy.waitaminute import TypeException
    from cutienator.cute import quint8, quint64
    from cutienator.QtCore import QByteArray, QList, QUuid
    from cutienator.QtOpcUa import (QOpcUa, QOpcUaBinaryDataEncoding,
                                    QOpcUaDataValue, QOpcUaRange)
    buffer = QByteArray()
    coding = QOpcUaBinaryDataEncoding(buffer)
    for wrong in ((object,), ('int',), (complex,), (QList[int],),
                  (int, QOpcUa.Types.NodeId), (str, QOpcUa.Types.Guid),
                  (str, 16)):
      with self.assertRaises(TypeError):
        coding.decode(*wrong)
      with self.assertRaises(TypeError):
        coding.decodeArray(*wrong)
      with self.assertRaises(TypeError):
        coding.decodeValueArrayOrScalar(True, *wrong)
    for wrong in ((5.0, quint8), ('5', quint8), (1, bool), (True, quint8),
                  (False, float), (True, 'qint8'), (b'a', str),
                  ('a', bytes), (None,), (object(),), (1j,),
                  (QOpcUa.Types.NodeId, quint8), (0, QOpcUa.UaStatusCode),
                  (5, int, QOpcUa.Types.NodeId)):
      with self.assertRaises(TypeError):
        coding.encode(*wrong)
    for wrong in ((256, quint8), (-1, 'quint8'), (128, 'qint8'),
                  (2 ** 31,), (2 ** 31, int), (2 ** 64, quint64),
                  (1e39, 'float'), (10 ** 400, float)):
      with self.assertRaises(OverflowError):
        coding.encode(*wrong)
    for wrong in (([1, 2],), (5,), ([1.5], quint8), ([1], str),
                  (QList['quint16']([1]), quint8),
                  ([None], QOpcUaDataValue), ([True], quint8)):
      with self.assertRaises(TypeError):
        coding.encodeArray(*wrong)
    with self.assertRaises(OverflowError):
      coding.encodeArray([1, 256], quint8)
    for cls in (QUuid, QOpcUaRange, QOpcUa.UaStatusCode):
      with self.assertRaises(NotImplementedError):
        coding.decodeArray(cls)
      with self.assertRaises(NotImplementedError):
        coding.encodeArray([], cls)
    for wrong in (object, complex, 'bool', 'QString', 5, None):
      with self.assertRaises(TypeError):
        coding.upperBound(wrong)
    #  C++ gives T() for a type of no numbers, and so does Python.
    self.assertEqual(coding.upperBound(str), '')
    self.assertEqual(coding.upperBound(bytes), b'')
    self.assertIs(coding.upperBound(QOpcUa.UaStatusCode),
                  QOpcUa.UaStatusCode.Good)
    self.assertTrue(coding.upperBound(QUuid) == QUuid())
    self.assertIs(type(coding.upperBound(QOpcUaRange)), QOpcUaRange)
    with self.assertRaises(TypeException):
      coding.decodeValueArrayOrScalar(1, int)
    with self.assertRaises(TypeException):
      coding.encodeValueArrayOrScalar(5, int)

  def test_opc_ua_numbers(self) -> None:
    """Numbers of each type Qt has, written and read back as Qt writes
    them: little endian, a bool as one byte."""
    from cutienator.cute import qint16, qint64, quint8, quint16, quint64
    from cutienator.QtCore import QByteArray
    from cutienator.QtOpcUa import QOpcUaBinaryDataEncoding
    buffer = QByteArray()
    coding = QOpcUaBinaryDataEncoding(buffer)
    self.assertTrue(self._orSkip(lambda: coding.encode(5)))
    self.assertEqual(bytes(buffer), b'\x05\x00\x00\x00')
    values = ((True, None), (quint8(200), None), (qint16(-300), None),
              (quint16(65535), None), (qint64(-2 ** 63), None),
              (quint64(2 ** 64 - 1), None), (-128, 'qint8'),
              (7, 'quint32'), (1.5, 'float'), (2.5, None))
    for value, cls in values:
      if cls is None:
        self.assertTrue(coding.encode(value))
      else:
        self.assertTrue(coding.encode(value, cls))
    self.assertEqual(len(bytes(buffer)), 4 + 1 + 1 + 2 + 2 + 8 + 8 + 1
                     + 4 + 4 + 8)
    coding.setOffset(0)
    wanted = ((int, 5), (bool, True), (quint8, 200), (qint16, -300),
              (quint16, 65535), (qint64, -2 ** 63), (quint64, 2 ** 64 - 1),
              ('qint8', -128), ('quint32', 7), ('float', 1.5),
              (float, 2.5))
    for cls, value in wanted:
      found, success = coding.decode(cls)
      self.assertTrue(success)
      self.assertEqual(found, value)
      if isinstance(cls, type):
        self.assertIs(type(found), cls)
    found, success = coding.decode(quint16)
    self.assertFalse(success)
    self.assertEqual(coding.upperBound(quint8), 255)
    self.assertEqual(coding.upperBound('qint8'), 127)
    self.assertEqual(coding.upperBound(int), 2 ** 31 - 1)
    self.assertEqual(coding.upperBound(quint64), 2 ** 64 - 1)
    self.assertIs(coding.upperBound(bool), True)

  def test_opc_ua_text_bytes_and_objects(self) -> None:
    """Text, a node id, bytes, a status code and objects of Qt."""
    from cutienator.QtCore import QByteArray, QUuid
    from cutienator.QtOpcUa import (QOpcUa, QOpcUaBinaryDataEncoding,
                                    QOpcUaQualifiedName)
    buffer = QByteArray()
    coding = QOpcUaBinaryDataEncoding(buffer)
    self.assertTrue(self._orSkip(lambda: coding.encode('text æ')))
    nodeId = QOpcUa.Types.NodeId
    self.assertTrue(coding.encode('ns=1;i=5', str, nodeId))
    self.assertTrue(coding.encode(b'a\x00b'))
    self.assertTrue(coding.encode(QByteArray(b'qb')))
    bad = QOpcUa.UaStatusCode.BadUnexpectedError
    self.assertTrue(coding.encode(bad))
    uuid = QUuid.createUuid()
    self.assertTrue(coding.encode(uuid))
    name = QOpcUaQualifiedName(2, 'hej')
    self.assertTrue(coding.encode(name))
    coding.setOffset(0)
    self.assertEqual(coding.decode(str), ('text æ', True))
    self.assertEqual(coding.decode(str, nodeId), ('ns=1;i=5', True))
    self.assertEqual(coding.decode(bytes), (b'a\x00b', True))
    found, success = coding.decode(QByteArray)
    self.assertTrue(success)
    self.assertEqual(bytes(found), b'qb')
    self.assertEqual(coding.decode(QOpcUa.UaStatusCode), (bad, True))
    found, success = coding.decode(QUuid)
    self.assertTrue(success)
    self.assertTrue(found == uuid)
    found, success = coding.decode(QOpcUaQualifiedName)
    self.assertTrue(success)
    self.assertIs(type(found), QOpcUaQualifiedName)
    self.assertEqual(found.namespaceIndex(), 2)
    self.assertEqual(found.name(), 'hej')

  def test_opc_ua_arrays_and_variants(self) -> None:
    """Arrays as lists of Qt, and the two helpers on a QOpcUaVariant."""
    from cutienator.cute import quint16
    from cutienator.QtCore import QByteArray, QList, QStringList
    from cutienator.QtOpcUa import QOpcUaBinaryDataEncoding
    buffer = QByteArray()
    coding = QOpcUaBinaryDataEncoding(buffer)
    self.assertTrue(
        self._orSkip(lambda: coding.encodeArray([1, 2, 65535], quint16)))
    self.assertEqual(bytes(buffer), bytes.fromhex('0300000001000200ffff'))
    self.assertTrue(coding.encodeArray(QStringList(['a', 'b'])))
    self.assertTrue(coding.encodeArray(QList[int]([7, -7])))
    coding.setOffset(0)
    found, success = coding.decodeArray(quint16)
    self.assertTrue(success)
    self.assertIs(type(found), QList['quint16'])
    self.assertEqual(list(found), [1, 2, 65535])
    found, success = coding.decodeArray(str)
    self.assertEqual((list(found), success), (['a', 'b'], True))
    box, success = coding.decodeValueArrayOrScalar(True, int)
    self.assertTrue(success)
    self.assertEqual(box.metaType().name(), 'QList<int>')
    found, success = coding.decodeArray(int)
    self.assertFalse(success)
    self.assertEqual(list(found), [])
