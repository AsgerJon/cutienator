"""
TestQTextStream asks each function of QTextStream what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QChar, QLocale, QStringConverter, QTextStream

from tests.charon_test import CharonTest


class TestQTextStream(CharonTest):
  """The functions of QTextStream."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTextStream()
    self.other = QTextStream()

  def test_encoding(self) -> None:
    """What 'encoding' answers."""
    one, other = self.one, self.other
    #  QStringConverter::Encoding QTextStream::encoding() const
    self.assertAnswer(one.encoding(), QStringConverter.Encoding.Utf8)
    self.assertAnswer(other.encoding(), QStringConverter.Encoding.Utf8)

  def test_auto_detect_unicode(self) -> None:
    """What 'autoDetectUnicode' answers."""
    one, other = self.one, self.other
    #  bool QTextStream::autoDetectUnicode() const
    self.assertAnswer(one.autoDetectUnicode(), True)
    self.assertAnswer(other.autoDetectUnicode(), True)

  def test_generate_byte_order_mark(self) -> None:
    """What 'generateByteOrderMark' answers."""
    one, other = self.one, self.other
    #  bool QTextStream::generateByteOrderMark() const
    self.assertAnswer(one.generateByteOrderMark(), False)
    self.assertAnswer(other.generateByteOrderMark(), False)

  def test_locale(self) -> None:
    """What 'locale' answers."""
    one, other = self.one, self.other
    #  QLocale QTextStream::locale() const
    self.assertAnswer(one.locale(), QLocale('C'))
    self.assertAnswer(other.locale(), QLocale('C'))

  def test_status(self) -> None:
    """What 'status' answers."""
    one, other = self.one, self.other
    #  Status QTextStream::status() const
    self.assertAnswer(one.status(), QTextStream.Status.Ok)
    self.assertAnswer(other.status(), QTextStream.Status.Ok)

  def test_at_end(self) -> None:
    """What 'atEnd' answers."""
    one, other = self.one, self.other
    #  bool QTextStream::atEnd() const
    self.assertAnswer(one.atEnd(), True)
    self.assertAnswer(other.atEnd(), True)

  def test_pos(self) -> None:
    """What 'pos' answers."""
    one, other = self.one, self.other
    #  qint64 QTextStream::pos() const
    self.assertAnswer(one.pos(), -1)
    self.assertAnswer(other.pos(), -1)

  def test_field_alignment(self) -> None:
    """What 'fieldAlignment' answers."""
    one, other = self.one, self.other
    #  FieldAlignment QTextStream::fieldAlignment() const
    self.assertAnswer(
        one.fieldAlignment(), QTextStream.FieldAlignment.AlignRight)
    self.assertAnswer(
        other.fieldAlignment(), QTextStream.FieldAlignment.AlignRight)

  def test_pad_char(self) -> None:
    """What 'padChar' answers."""
    one, other = self.one, self.other
    #  QChar QTextStream::padChar() const
    self.assertAnswer(one.padChar(), QChar(' '))
    self.assertAnswer(other.padChar(), QChar(' '))

  def test_field_width(self) -> None:
    """What 'fieldWidth' answers."""
    one, other = self.one, self.other
    #  int QTextStream::fieldWidth() const
    self.assertAnswer(one.fieldWidth(), 0)
    self.assertAnswer(other.fieldWidth(), 0)

  def test_number_flags(self) -> None:
    """What 'numberFlags' answers."""
    one, other = self.one, self.other
    #  NumberFlags QTextStream::numberFlags() const
    self.assertAnswer(one.numberFlags(), QTextStream.NumberFlags(0))
    self.assertAnswer(other.numberFlags(), QTextStream.NumberFlags(0))

  def test_integer_base(self) -> None:
    """What 'integerBase' answers."""
    one, other = self.one, self.other
    #  int QTextStream::integerBase() const
    self.assertAnswer(one.integerBase(), 0)
    self.assertAnswer(other.integerBase(), 0)

  def test_real_number_notation(self) -> None:
    """What 'realNumberNotation' answers."""
    one, other = self.one, self.other
    #  RealNumberNotation QTextStream::realNumberNotation() const
    self.assertAnswer(
        one.realNumberNotation(),
        QTextStream.RealNumberNotation.SmartNotation)
    self.assertAnswer(
        other.realNumberNotation(),
        QTextStream.RealNumberNotation.SmartNotation)

  def test_real_number_precision(self) -> None:
    """What 'realNumberPrecision' answers."""
    one, other = self.one, self.other
    #  int QTextStream::realNumberPrecision() const
    self.assertAnswer(one.realNumberPrecision(), 6)
    self.assertAnswer(other.realNumberPrecision(), 6)

  def test_set_encoding(self) -> None:
    """What 'setEncoding' answers."""
    one, other = self.one, self.other
    #  void QTextStream::setEncoding(QStringConverter::Encoding encoding)
    one.setEncoding(QStringConverter.Encoding.Utf16)
    other.setEncoding(QStringConverter.Encoding.LastEncoding)

  def test_set_auto_detect_unicode(self) -> None:
    """What 'setAutoDetectUnicode' answers."""
    one, other = self.one, self.other
    #  void QTextStream::setAutoDetectUnicode(bool enabled)
    one.setAutoDetectUnicode(True)
    other.setAutoDetectUnicode(False)

  def test_set_generate_byte_order_mark(self) -> None:
    """What 'setGenerateByteOrderMark' answers."""
    one, other = self.one, self.other
    #  void QTextStream::setGenerateByteOrderMark(bool generate)
    one.setGenerateByteOrderMark(True)
    other.setGenerateByteOrderMark(False)

  def test_set_locale(self) -> None:
    """What 'setLocale' answers."""
    one, other = self.one, self.other
    #  void QTextStream::setLocale(const QLocale &locale)
    one.setLocale(QLocale(QLocale.Language.German, QLocale.Country.Germany))
    other.setLocale(
        QLocale(QLocale.Language.English, QLocale.Country.UnitedStates))

  def test_set_status(self) -> None:
    """What 'setStatus' answers."""
    one, other = self.one, self.other
    #  void QTextStream::setStatus(Status status)
    one.setStatus(QTextStream.Status.ReadPastEnd)
    other.setStatus(QTextStream.Status.WriteFailed)

  def test_set_field_alignment(self) -> None:
    """What 'setFieldAlignment' answers."""
    one, other = self.one, self.other
    #  void QTextStream::setFieldAlignment(FieldAlignment alignment)
    one.setFieldAlignment(QTextStream.FieldAlignment.AlignRight)
    other.setFieldAlignment(QTextStream.FieldAlignment.AlignAccountingStyle)

  def test_set_pad_char(self) -> None:
    """What 'setPadChar' answers."""
    one, other = self.one, self.other
    #  void QTextStream::setPadChar(QChar ch)
    one.setPadChar(QChar('l'))
    other.setPadChar(QChar('b'))

  def test_set_field_width(self) -> None:
    """What 'setFieldWidth' answers."""
    one, other = self.one, self.other
    #  void QTextStream::setFieldWidth(int width)
    one.setFieldWidth(2)
    other.setFieldWidth(3)

  def test_set_number_flags(self) -> None:
    """What 'setNumberFlags' answers."""
    one, other = self.one, self.other
    #  void QTextStream::setNumberFlags(NumberFlags flags)
    one.setNumberFlags(QTextStream.NumberFlags.ShowBase)
    other.setNumberFlags(QTextStream.NumberFlags.UppercaseDigits)

  def test_set_integer_base(self) -> None:
    """What 'setIntegerBase' answers."""
    one, other = self.one, self.other
    #  void QTextStream::setIntegerBase(int base)
    one.setIntegerBase(2)
    other.setIntegerBase(3)

  def test_set_real_number_notation(self) -> None:
    """What 'setRealNumberNotation' answers."""
    one, other = self.one, self.other
    #  void QTextStream::setRealNumberNotation(RealNumberNotation notation)
    one.setRealNumberNotation(QTextStream.RealNumberNotation.FixedNotation)
    other.setRealNumberNotation(
        QTextStream.RealNumberNotation.ScientificNotation)

  def test_set_real_number_precision(self) -> None:
    """What 'setRealNumberPrecision' answers."""
    one, other = self.one, self.other
    #  void QTextStream::setRealNumberPrecision(int precision)
    one.setRealNumberPrecision(2)
    other.setRealNumberPrecision(3)

  def test_made(self) -> None:
    """What a new QTextStream answers."""
    #  QTextStream::QTextStream()
    made = QTextStream()

  def test_reset_status(self) -> None:
    """What 'resetStatus' answers."""
    one, other = self.one, self.other
    #  void QTextStream::resetStatus()
    one.resetStatus()
    other.resetStatus()

  def test_reset(self) -> None:
    """What 'reset' answers."""
    one, other = self.one, self.other
    #  void QTextStream::reset()
    one.reset()
    other.reset()

  def test_flush(self) -> None:
    """What 'flush' answers."""
    one, other = self.one, self.other
    #  void QTextStream::flush()
    one.flush()
    other.flush()

  def test_seek(self) -> None:
    """What 'seek' answers."""
    one, other = self.one, self.other
    #  bool QTextStream::seek(qint64 pos)
    self.assertAnswer(one.seek(2), False)
    self.assertAnswer(other.seek(3), False)
    self.assertAnswer(one.seek(5), False)
    self.assertAnswer(other.seek(7), False)

  def test_skip_white_space(self) -> None:
    """What 'skipWhiteSpace' answers."""
    one, other = self.one, self.other
    #  void QTextStream::skipWhiteSpace()
    one.skipWhiteSpace()
    other.skipWhiteSpace()

  def test_read_line(self) -> None:
    """What 'readLine' answers."""
    one, other = self.one, self.other
    #  QString QTextStream::readLine(qint64 maxlen)
    self.assertAnswer(one.readLine(2), '')
    self.assertAnswer(other.readLine(3), '')
    self.assertAnswer(one.readLine(), '')

  def test_read_all(self) -> None:
    """What 'readAll' answers."""
    one, other = self.one, self.other
    #  QString QTextStream::readAll()
    self.assertAnswer(one.readAll(), '')
    self.assertAnswer(other.readAll(), '')

  def test_read(self) -> None:
    """What 'read' answers."""
    one, other = self.one, self.other
    #  QString QTextStream::read(qint64 maxlen)
    self.assertAnswer(one.read(2), '')
    self.assertAnswer(other.read(3), '')
