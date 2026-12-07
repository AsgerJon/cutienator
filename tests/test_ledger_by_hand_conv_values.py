"""
TestLedgerByHandConvValues tests the items of the ledger of group
"conv-values" written by hand on 2026-12-07: Qt's conversion operators
of QCborError to its 'Code', of QCborValueConstRef and QCborValueRef to
QCborValue, of QJsonValueConstRef and QJsonValueRef to QJsonValue and of
QPersistentModelIndex to QModelIndex; the tags of CBOR, Qt's 'QCborTag',
of QCborValue, QCborValueConstRef, QCborValueRef and QCborStreamReader,
and QCborStreamReader.toNegativeInteger; and the roles of
QModelIndex.data and QPersistentModelIndex.data given as members of
'Qt.ItemDataRole'. They run against the real target files. Where a check
stands on a ritual the target files here do not have, it is skipped,
saying so.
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


def _cbor(text: bytes) -> Any:
  """Gives the QByteArray of CBOR written in hexadecimal in 'text'."""
  from cutienator.QtCore import QByteArray
  return QByteArray.fromHex(QByteArray(text))


class TestLedgerByHandConvValues(BaseTest):
  """The items of group conv-values, written by hand."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a model wants."""
    cls.app = _app()

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])

  #  QCborError

  def test_cbor_error_code(self) -> None:
    """The code a QCborError holds, by Qt's 'operator Code()'."""
    from cutienator.QtCore import QCborError
    error = QCborError()
    code = self._orSkip(lambda: QCborError.Code(error))
    self.assertIs(code, QCborError.Code.NoError)
    error.c = QCborError.Code.IllegalType
    self.assertIs(QCborError.Code(error), QCborError.Code.IllegalType)
    #  What a signature naming the enum asks of what it is given.
    self.assertIs(QCborError.Code.__cast_as__(error),
                  QCborError.Code.IllegalType)
    self.assertIs(QCborError.Code.__cast_as__(object()), NotImplemented)
    #  A code Qt gave no name is a member without a name.
    error.c = QCborError.Code(9999)
    self.assertEqual(QCborError.Code(error).value, 9999)

  def test_cbor_error_equal(self) -> None:
    """'==' and '!=' with a member, a number and another QCborError."""
    from cutienator.QtCore import QCborError
    error = QCborError()
    self._orSkip(lambda: QCborError.Code(error))
    self.assertTrue(error == QCborError.NoError)
    self.assertTrue(QCborError.NoError == error)
    self.assertFalse(error != QCborError.Code.NoError)
    self.assertTrue(error == 0)
    self.assertTrue(error != 260)
    self.assertFalse(error == False)
    other = QCborError()
    self.assertTrue(error == other)
    other.c = QCborError.Code.IllegalType
    self.assertTrue(error != other)
    self.assertTrue(other == 260)
    #  As for the members: a name, and a member of another enum of the
    #  same number, are not equal.
    from cutienator.QtCore import Qt
    self.assertFalse(error == 'NoError')
    self.assertTrue(error != 'NoError')
    self.assertFalse(error == Qt.DisplayRole)
    self.assertTrue(error != Qt.DisplayRole)
    with self.assertRaises(TypeError):
      hash(error)

  def test_cbor_error_code_written(self) -> None:
    """'error.c = other' writes the code of 'other', as C++ does through
    Qt's 'operator Code()'; what is no code and no QCborError is
    refused."""
    from worktoy.waitaminute import TypeException
    from cutienator.QtCore import QCborError
    error, other = QCborError(), QCborError()
    other.c = QCborError.Code.IllegalType
    self._orSkip(lambda: QCborError.Code(other))
    error.c = other
    self.assertIs(error.c, QCborError.Code.IllegalType)
    with self.assertRaises(TypeException):
      error.c = 260
    with self.assertRaises(TypeException):
      error.c = None

  #  QCborValue and its references

  def test_cbor_value_of_references(self) -> None:
    """QCborValue(ref) copies the value a reference stands for, at once,
    and a function taking a QCborValue takes a reference."""
    from cutienator.QtCore import QCborArray, QCborValue
    array = QCborArray()
    array.append(QCborValue(7))
    array.append(QCborValue('seven'))
    ref = array.begin()[0]
    constRef = array.constBegin()[1]
    self.assertEqual(type(ref).__name__, 'QCborValueRef')
    self.assertEqual(type(constRef).__name__, 'QCborValueConstRef')
    copy = self._orSkip(lambda: QCborValue(ref))
    self.assertEqual(copy.toInteger(), 7)
    self.assertEqual(QCborValue(constRef).toString(), 'seven')
    #  Made at once: a later change of the array is not seen in the copy.
    array.removeAt(0)
    array.prepend(QCborValue(8))
    self.assertEqual(copy.toInteger(), 7)
    #  Taken where a QCborValue is taken.
    array.append(array.begin()[0])
    self.assertEqual(array.size(), 3)
    self.assertEqual(array.at(2).toInteger(), 8)
    self.assertTrue(array.contains(array.constBegin()[1]))

  def test_cbor_value_tag(self) -> None:
    """QCborValue.tag gives the tag as an int, the default where none."""
    from cutienator.QtCore import QCborKnownTags, QCborValue
    tagged = QCborValue.fromCbor(_cbor(b'd82a05'))
    self.assertEqual(self._orSkip(lambda: tagged.tag()), 42)
    self.assertEqual(tagged.taggedValue().toInteger(), 5)
    wide = QCborValue.fromCbor(_cbor(b'dbffffffffffffffff05'))
    self.assertEqual(wide.tag(), 2 ** 64 - 1)
    signed = QCborValue(QCborKnownTags.Signature, QCborValue(5))
    self.assertEqual(signed.tag(), 55799)
    self.assertTrue(signed.tag() == QCborKnownTags.Signature)
    plain = QCborValue(3)
    self.assertEqual(plain.tag(), 2 ** 64 - 1)
    self.assertEqual(plain.tag(0), 0)
    self.assertEqual(plain.tag(2 ** 64 - 2), 2 ** 64 - 2)

  def test_cbor_value_tag_refused(self) -> None:
    """What C++ takes for no 'QCborTag' is refused before C++."""
    from cutienator.QtCore import QCborKnownTags, QCborValue
    plain = QCborValue(3)
    with self.assertRaises(TypeError):
      plain.tag(True)
    with self.assertRaises(TypeError):
      plain.tag(QCborKnownTags.Signature)
    with self.assertRaises(OverflowError):
      plain.tag(-1)
    with self.assertRaises(OverflowError):
      plain.tag(2 ** 64)
    with self.assertRaises(Exception):
      plain.tag(1.5)

  def test_cbor_references_tag(self) -> None:
    """The tag through QCborValueConstRef and QCborValueRef."""
    from cutienator.QtCore import QCborArray, QCborValue
    array = QCborArray()
    array.append(QCborValue.fromCbor(_cbor(b'd82a05')))
    array.append(QCborValue(1))
    constRef = array.constBegin()[0]
    self.assertEqual(self._orSkip(lambda: constRef.tag()), 42)
    self.assertEqual(array.constBegin()[1].tag(), 2 ** 64 - 1)
    self.assertEqual(array.constBegin()[1].tag(17), 17)
    ref = array.begin()[0]
    self.assertEqual(self._orSkip(lambda: ref.tag()), 42)
    self.assertEqual(array.begin()[1].tag(3), 3)
    with self.assertRaises(OverflowError):
      ref.tag(-5)
    with self.assertRaises(TypeError):
      constRef.tag(False)

  #  QCborStreamReader

  def test_stream_reader_tag_and_negative(self) -> None:
    """toTag and toNegativeInteger give Qt's numbers; another element is
    refused with ValueError."""
    from cutienator.QtCore import QCborKnownTags, QCborStreamReader
    reader = QCborStreamReader(_cbor(b'd82a3903e7'))
    self.assertTrue(reader.isTag())
    self.assertEqual(self._orSkip(lambda: reader.toTag()), 42)
    with self.assertRaises(ValueError):
      reader.toNegativeInteger()
    reader.next()
    self.assertTrue(reader.isNegativeInteger())
    self.assertEqual(reader.toNegativeInteger(), 1000)
    self.assertEqual(reader.toInteger(), -1000)
    with self.assertRaises(ValueError):
      reader.toTag()
    #  -2 ** 64, whose absolute value Qt holds as 0.
    widest = QCborStreamReader(_cbor(b'3bffffffffffffffff'))
    self.assertEqual(widest.toNegativeInteger(), 0)
    signature = QCborStreamReader(_cbor(b'd9d9f700'))
    self.assertTrue(signature.toTag() == QCborKnownTags.Signature)

  #  QJsonValue and its references

  def test_json_value_of_references(self) -> None:
    """QJsonValue(ref) copies the value a reference stands for, at once,
    and a function taking a QJsonValue takes a reference."""
    from cutienator.QtCore import QJsonArray, QJsonValue
    from cutienator.QtCore import QJsonValueConstRef
    array = QJsonArray()
    array.append(QJsonValue(3.5))
    array.append(QJsonValue('text'))
    ref = array[0]
    self.assertEqual(type(ref).__name__, 'QJsonValueRef')
    copy = self._orSkip(lambda: QJsonValue(ref))
    self.assertEqual(copy.toDouble(), 3.5)
    constRef = QJsonValueConstRef(array, 1)
    self.assertEqual(QJsonValue(constRef).toString(), 'text')
    array.replace(0, QJsonValue(9.0))
    self.assertEqual(copy.toDouble(), 3.5)
    array.append(array[0])
    self.assertEqual(array.size(), 3)
    self.assertEqual(array.at(2).toDouble(), 9.0)

  #  QModelIndex and QPersistentModelIndex

  def test_model_index_of_persistent(self) -> None:
    """QModelIndex(persistent) is the index now, made at once, and a
    function taking a QModelIndex takes a QPersistentModelIndex."""
    from cutienator.QtCore import (QModelIndex, QPersistentModelIndex,
                                   QStringListModel)
    model = QStringListModel(['a', 'b'])
    index = model.index(1, 0)
    persistent = QPersistentModelIndex(index)
    now = self._orSkip(lambda: QModelIndex(persistent))
    self.assertEqual(now.row(), 1)
    self.assertTrue(now == index)
    self.assertEqual(model.data(persistent).toString(), 'b')
    self.assertEqual(model.data(persistent, 0).toString(), 'b')
    model.insertRows(0, 1)
    self.assertEqual(persistent.row(), 2)
    self.assertEqual(now.row(), 1)
    self.assertFalse(QModelIndex(QPersistentModelIndex()).isValid())

  def test_data_with_roles(self) -> None:
    """data takes a member of Qt.ItemDataRole, a number, or nothing."""
    from cutienator.QtCore import (QPersistentModelIndex, QStringListModel,
                                   Qt)
    model = QStringListModel(['a', 'b'])
    index = model.index(1, 0)
    persistent = QPersistentModelIndex(index)
    for found in (index, persistent):
      self.assertEqual(found.data().toString(), 'b')
      self.assertEqual(found.data(Qt.DisplayRole).toString(), 'b')
      self.assertEqual(
          found.data(Qt.ItemDataRole.EditRole).toString(), 'b')
      self.assertEqual(found.data(0).toString(), 'b')
      self.assertFalse(found.data(Qt.ToolTipRole).isValid())
      self.assertFalse(found.data(Qt.UserRole + 1).isValid())
      with self.assertRaises(Exception):
        found.data('DisplayRole', 1)
      #  A number Qt's 'int' cannot hold is refused, never cut to a
      #  role: 2 ** 32 would be cut to 0, the DisplayRole.
      with self.assertRaises(OverflowError):
        found.data(2 ** 32)
      with self.assertRaises(OverflowError):
        found.data(-2 ** 31 - 1)
      self.assertFalse(found.data(2 ** 31 - 1).isValid())
      self.assertFalse(found.data(-2 ** 31).isValid())

  def test_data_role_by_number(self) -> None:
    """A member of Qt.ItemDataRole goes to Qt as Qt's number for it, not
    as its place in the enum: 'Qt.UserRole' is 256, the 23rd member."""
    from cutienator.QtCore import QPersistentModelIndex, Qt, QVariant
    from cutienator.QtGui import QStandardItem, QStandardItemModel
    model = QStandardItemModel()
    item = QStandardItem('a')
    item.setData(QVariant('user'), 256)
    item.setData(QVariant('property'), 27)
    model.appendRow(item)
    index = model.index(0, 0)
    persistent = QPersistentModelIndex(index)
    self.assertNotEqual(list(Qt.ItemDataRole).index(Qt.UserRole), 256)
    for found in (index, persistent):
      self.assertEqual(found.data(Qt.UserRole).toString(), 'user')
      self.assertEqual(
          found.data(Qt.DisplayPropertyRole).toString(), 'property')
      self.assertEqual(found.data(Qt.ItemDataRole(256)).toString(), 'user')
      self.assertEqual(found.data().toString(), 'a')
