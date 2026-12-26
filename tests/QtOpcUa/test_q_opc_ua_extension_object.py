"""
TestQOpcUaExtensionObject asks each function of QOpcUaExtensionObject what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtOpcUa import QOpcUaExtensionObject

from tests.charon_test import CharonTest


class TestQOpcUaExtensionObject(CharonTest):
  """The functions of QOpcUaExtensionObject."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaExtensionObject(
        'Hello World', QOpcUaExtensionObject.Encoding.ByteString)
    self.other = QOpcUaExtensionObject()

  def test_encoding_type_id(self) -> None:
    """What 'encodingTypeId' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaExtensionObject::encodingTypeId() const
    self.assertAnswer(one.encodingTypeId(), 'Hello World')
    self.assertAnswer(other.encodingTypeId(), '')

  def test_encoded_body(self) -> None:
    """What 'encodedBody' answers."""
    one, other = self.one, self.other
    #  QByteArray QOpcUaExtensionObject::encodedBody() const
    self.assertAnswer(one.encodedBody(), QByteArray(b''))
    self.assertAnswer(other.encodedBody(), QByteArray(b''))

  def test_encoding(self) -> None:
    """What 'encoding' answers."""
    one, other = self.one, self.other
    #  QOpcUaExtensionObject::Encoding QOpcUaExtensionObject::encoding()
    #      const
    self.assertAnswer(
        one.encoding(), QOpcUaExtensionObject.Encoding.ByteString)
    self.assertAnswer(
        other.encoding(), QOpcUaExtensionObject.Encoding.NoBody)

  def test_set_encoding_type_id(self) -> None:
    """What 'setEncodingTypeId' answers."""
    one, other = self.one, self.other
    #  void QOpcUaExtensionObject::setEncodingTypeId(const QString
    #      &encodingTypeId)
    one.setEncodingTypeId('Hello World')
    other.setEncodingTypeId('abcdefgh')
    self.assertAnswer(other.encodingTypeId(), 'abcdefgh')

  def test_set_encoded_body(self) -> None:
    """What 'setEncodedBody' answers."""
    one, other = self.one, self.other
    #  void QOpcUaExtensionObject::setEncodedBody(const QByteArray
    #      &encodedBody)
    one.setEncodedBody(QByteArray(b'Hello World'))
    self.assertAnswer(one.encodedBody(), QByteArray(b'Hello World'))
    other.setEncodedBody(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.encodedBody(), QByteArray(b'abcdefgh'))

  def test_set_binary_encoded_body(self) -> None:
    """What 'setBinaryEncodedBody' answers."""
    one, other = self.one, self.other
    #  void QOpcUaExtensionObject::setBinaryEncodedBody(const QByteArray
    #      &encodedBody, const QString &typeId)
    one.setBinaryEncodedBody(QByteArray(b'Hello World'), 'Hello World')
    self.assertAnswer(one.encodedBody(), QByteArray(b'Hello World'))
    other.setBinaryEncodedBody(QByteArray(b'abcdefgh'), 'abcdefgh')
    self.assertAnswer(other.encodingTypeId(), 'abcdefgh')
    self.assertAnswer(other.encodedBody(), QByteArray(b'abcdefgh'))
    self.assertAnswer(
        other.encoding(), QOpcUaExtensionObject.Encoding.ByteString)

  def test_set_xml_encoded_body(self) -> None:
    """What 'setXmlEncodedBody' answers."""
    one, other = self.one, self.other
    #  void QOpcUaExtensionObject::setXmlEncodedBody(const QByteArray
    #      &encodedBody, const QString &typeId)
    one.setXmlEncodedBody(QByteArray(b'Hello World'), 'Hello World')
    self.assertAnswer(one.encodedBody(), QByteArray(b'Hello World'))
    self.assertAnswer(one.encoding(), QOpcUaExtensionObject.Encoding.Xml)
    other.setXmlEncodedBody(QByteArray(b'abcdefgh'), 'abcdefgh')
    self.assertAnswer(other.encodingTypeId(), 'abcdefgh')
    self.assertAnswer(other.encodedBody(), QByteArray(b'abcdefgh'))
    self.assertAnswer(other.encoding(), QOpcUaExtensionObject.Encoding.Xml)

  def test_set_encoding(self) -> None:
    """What 'setEncoding' answers."""
    one, other = self.one, self.other
    #  void
    #      QOpcUaExtensionObject::setEncoding(QOpcUaExtensionObject::Encoding
    #      encoding)
    one.setEncoding(QOpcUaExtensionObject.Encoding.ByteString)
    other.setEncoding(QOpcUaExtensionObject.Encoding.Xml)
    self.assertAnswer(other.encoding(), QOpcUaExtensionObject.Encoding.Xml)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaExtensionObject::operator==(const QOpcUaExtensionObject
    #      &rhs) const
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QOpcUaExtensionObject(
            'Hello World', QOpcUaExtensionObject.Encoding.ByteString),
        False)

  def test_made(self) -> None:
    """What a new QOpcUaExtensionObject answers."""
    one, other = self.one, self.other
    #  QOpcUaExtensionObject::QOpcUaExtensionObject()
    made = QOpcUaExtensionObject()
    self.assertAnswer(made.encodingTypeId(), '')
    self.assertAnswer(made.encoding(), QOpcUaExtensionObject.Encoding.NoBody)
    #  QOpcUaExtensionObject::QOpcUaExtensionObject(const
    #      QOpcUaExtensionObject &a0)
    made = QOpcUaExtensionObject(other)
    self.assertAnswer(made.encodingTypeId(), '')
    self.assertAnswer(made.encoding(), QOpcUaExtensionObject.Encoding.NoBody)
    made = QOpcUaExtensionObject(one)
    #  QOpcUaExtensionObject::QOpcUaExtensionObject(const QString &typeId,
    #      Encoding encoding)
    made = QOpcUaExtensionObject(
        'Hello World', QOpcUaExtensionObject.Encoding.ByteString)
    made = QOpcUaExtensionObject(
        'abcdefgh', QOpcUaExtensionObject.Encoding.Xml)
    self.assertAnswer(made.encodingTypeId(), 'abcdefgh')
    self.assertAnswer(made.encoding(), QOpcUaExtensionObject.Encoding.Xml)
    made = QOpcUaExtensionObject('Hello World')

  def test_encoded_body_ref(self) -> None:
    """What 'encodedBodyRef' answers."""
    one, other = self.one, self.other
    #  QByteArray &QOpcUaExtensionObject::encodedBodyRef()
    self.assertAnswer(one.encodedBodyRef(), QByteArray(b''))
    self.assertAnswer(other.encodedBodyRef(), QByteArray(b''))
