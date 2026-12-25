"""
TestQVariant asks each function of QVariant what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QBitArray, QByteArray, QChar, QDate, QDateTime
from cutienator.QtCore import QEasingCurve, QHash, QJsonDocument, QJsonValue
from cutienator.QtCore import QLatin1String, QLine, QLineF, QList, QMap
from cutienator.QtCore import QMetaType, QModelIndex, QPartialOrdering
from cutienator.QtCore import QPersistentModelIndex, QPoint, QPointF, QRect
from cutienator.QtCore import QRectF, QRegularExpression, QSize, QSizeF
from cutienator.QtCore import QStringList, QTime, QTimeZone, QUrl, QUuid
from cutienator.QtCore import QVariant

from tests.charon_test import CharonTest


class TestQVariant(CharonTest):
  """The functions of QVariant."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QVariant(5)
    self.other = QVariant('12')
    self.empty = QVariant()

  def test_type_to_name(self) -> None:
    """What 'typeToName' answers."""
    #  const char *QVariant::typeToName(int typeId)
    self.assertAnswer(QVariant.typeToName(2), 'int')
    self.assertAnswer(QVariant.typeToName(3), 'uint')

  def test_name_to_type(self) -> None:
    """What 'nameToType' answers."""
    #  Type QVariant::nameToType(const char *name)
    self.assertAnswer(
        QVariant.nameToType('Hello World'), QVariant.Type.Invalid)
    self.assertAnswer(QVariant.nameToType('abcdefgh'), QVariant.Type.Invalid)

  def test_compare(self) -> None:
    """What 'compare' answers."""
    #  QPartialOrdering QVariant::compare(const QVariant &lhs, const QVariant
    #      &rhs)
    given = QVariant.compare(QVariant('12'), QVariant(2.5))
    self.assertIs(type(given), QPartialOrdering)
    given = QVariant.compare(QVariant(2.5), QVariant(5))
    self.assertIs(type(given), QPartialOrdering)

  def test_user_type(self) -> None:
    """What 'userType' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QVariant::userType() const
    self.assertAnswer(one.userType(), 2)
    self.assertAnswer(other.userType(), 10)
    self.assertAnswer(empty.userType(), 0)

  def test_type_id(self) -> None:
    """What 'typeId' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QVariant::typeId() const
    self.assertAnswer(one.typeId(), 2)
    self.assertAnswer(other.typeId(), 10)
    self.assertAnswer(empty.typeId(), 0)

  def test_type_name(self) -> None:
    """What 'typeName' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  const char *QVariant::typeName() const
    self.assertAnswer(one.typeName(), 'int')
    self.assertAnswer(other.typeName(), 'QString')
    empty.typeName()

  def test_meta_type(self) -> None:
    """What 'metaType' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QMetaType QVariant::metaType() const
    self.assertAnswer(one.metaType(), QMetaType.fromName(b'int'))
    self.assertAnswer(other.metaType(), QMetaType.fromName(b'QString'))
    self.assertAnswer(empty.metaType(), QMetaType())

  def test_can_convert(self) -> None:
    """What 'canConvert' answers."""
    one, other = self.one, self.other
    #  bool QVariant::canConvert(QMetaType targetType) const
    self.assertAnswer(one.canConvert(QMetaType.fromName(b'QString')), True)
    self.assertAnswer(other.canConvert(QMetaType.fromName(b'int')), True)
    self.assertAnswer(one.canConvert(QMetaType.fromName(b'double')), True)
    self.assertAnswer(other.canConvert(QMetaType.fromName(b'QString')), True)
    #  bool QVariant::canConvert(int targetTypeId) const
    self.assertAnswer(one.canConvert(2), True)
    self.assertAnswer(other.canConvert(3), True)
    self.assertAnswer(one.canConvert(5), True)
    self.assertAnswer(other.canConvert(7), False)

  def test_can_view(self) -> None:
    """What 'canView' answers."""
    one, other = self.one, self.other
    #  bool QVariant::canView(QMetaType targetType) const
    self.assertAnswer(one.canView(QMetaType.fromName(b'QString')), False)
    self.assertAnswer(other.canView(QMetaType.fromName(b'int')), False)
    self.assertAnswer(one.canView(QMetaType.fromName(b'double')), False)
    self.assertAnswer(other.canView(QMetaType.fromName(b'QString')), False)

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QVariant::isValid() const
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(other.isValid(), True)
    self.assertAnswer(empty.isValid(), False)

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QVariant::isNull() const
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(other.isNull(), False)
    self.assertAnswer(empty.isNull(), True)

  def test_is_detached(self) -> None:
    """What 'isDetached' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QVariant::isDetached() const
    self.assertAnswer(one.isDetached(), True)
    self.assertAnswer(other.isDetached(), True)
    self.assertAnswer(empty.isDetached(), True)

  def test_to_int(self) -> None:
    """What 'toInt' answers."""
    one, other = self.one, self.other
    #  int QVariant::toInt(bool *ok) const
    self.assertAnswer(one.toInt(), (5, True))
    self.assertAnswer(other.toInt(), (12, True))

  def test_to_uint(self) -> None:
    """What 'toUInt' answers."""
    one, other = self.one, self.other
    #  uint QVariant::toUInt(bool *ok) const
    self.assertAnswer(one.toUInt(), (5, True))
    self.assertAnswer(other.toUInt(), (12, True))

  def test_to_long_long(self) -> None:
    """What 'toLongLong' answers."""
    one, other = self.one, self.other
    #  qlonglong QVariant::toLongLong(bool *ok) const
    self.assertAnswer(one.toLongLong(), (5, True))
    self.assertAnswer(other.toLongLong(), (12, True))

  def test_to_ulong_long(self) -> None:
    """What 'toULongLong' answers."""
    one, other = self.one, self.other
    #  qulonglong QVariant::toULongLong(bool *ok) const
    self.assertAnswer(one.toULongLong(), (5, True))
    self.assertAnswer(other.toULongLong(), (12, True))

  def test_to_bool(self) -> None:
    """What 'toBool' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QVariant::toBool() const
    self.assertAnswer(one.toBool(), True)
    self.assertAnswer(other.toBool(), True)
    self.assertAnswer(empty.toBool(), False)

  def test_to_double(self) -> None:
    """What 'toDouble' answers."""
    one, other = self.one, self.other
    #  double QVariant::toDouble(bool *ok) const
    self.assertAnswer(one.toDouble(), (5.0, True))
    self.assertAnswer(other.toDouble(), (12.0, True))

  def test_to_float(self) -> None:
    """What 'toFloat' answers."""
    one, other = self.one, self.other
    #  float QVariant::toFloat(bool *ok) const
    self.assertAnswer(one.toFloat(), (5.0, True))
    self.assertAnswer(other.toFloat(), (12.0, True))

  def test_to_real(self) -> None:
    """What 'toReal' answers."""
    one, other = self.one, self.other
    #  qreal QVariant::toReal(bool *ok) const
    self.assertAnswer(one.toReal(), (5.0, True))
    self.assertAnswer(other.toReal(), (12.0, True))

  def test_to_byte_array(self) -> None:
    """What 'toByteArray' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QByteArray QVariant::toByteArray() const
    self.assertAnswer(one.toByteArray(), QByteArray(b'5'))
    self.assertAnswer(other.toByteArray(), QByteArray(b'12'))
    self.assertAnswer(empty.toByteArray(), QByteArray(b''))

  def test_to_bit_array(self) -> None:
    """What 'toBitArray' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QBitArray QVariant::toBitArray() const
    self.assertAnswer(one.toBitArray(), QBitArray())
    self.assertAnswer(other.toBitArray(), QBitArray())
    self.assertAnswer(empty.toBitArray(), QBitArray())

  def test_to_string(self) -> None:
    """What 'toString' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QString QVariant::toString() const
    self.assertAnswer(one.toString(), '5')
    self.assertAnswer(other.toString(), '12')
    self.assertAnswer(empty.toString(), '')

  def test_to_string_list(self) -> None:
    """What 'toStringList' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QStringList QVariant::toStringList() const
    self.assertAnswer(one.toStringList(), QStringList([]))
    self.assertAnswer(other.toStringList(), QStringList(['12']))
    self.assertAnswer(empty.toStringList(), QStringList([]))

  def test_to_char(self) -> None:
    """What 'toChar' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QChar QVariant::toChar() const
    self.assertAnswer(one.toChar(), QChar('\x05'))
    self.assertAnswer(other.toChar(), QChar())
    self.assertAnswer(empty.toChar(), QChar())

  def test_to_date(self) -> None:
    """What 'toDate' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QDate QVariant::toDate() const
    self.assertAnswer(one.toDate(), QDate())
    self.assertAnswer(other.toDate(), QDate())
    self.assertAnswer(empty.toDate(), QDate())

  def test_to_time(self) -> None:
    """What 'toTime' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QTime QVariant::toTime() const
    self.assertAnswer(one.toTime(), QTime())
    self.assertAnswer(other.toTime(), QTime(12, 0, 0, 0))
    self.assertAnswer(empty.toTime(), QTime())

  def test_to_date_time(self) -> None:
    """What 'toDateTime' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QDateTime QVariant::toDateTime() const
    self.assertAnswer(one.toDateTime(), QDateTime())
    self.assertAnswer(other.toDateTime(), QDateTime())
    self.assertAnswer(empty.toDateTime(), QDateTime())

  def test_to_list(self) -> None:
    """What 'toList' answers."""
    one, empty = self.one, self.empty
    #  QList<QVariant> QVariant::toList() const
    self.assertAnswer(one.toList(), QList[QVariant]([]))
    self.assertAnswer(empty.toList(), QList[QVariant]([]))

  def test_to_map(self) -> None:
    """What 'toMap' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QMap<QString, QVariant> QVariant::toMap() const
    self.assertAnswer(one.toMap(), QMap[str, QVariant]({}))
    self.assertAnswer(other.toMap(), QMap[str, QVariant]({}))
    self.assertAnswer(empty.toMap(), QMap[str, QVariant]({}))

  def test_to_hash(self) -> None:
    """What 'toHash' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QHash<QString, QVariant> QVariant::toHash() const
    self.assertAnswer(one.toHash(), QHash[str, QVariant]({}))
    self.assertAnswer(other.toHash(), QHash[str, QVariant]({}))
    self.assertAnswer(empty.toHash(), QHash[str, QVariant]({}))

  def test_to_point(self) -> None:
    """What 'toPoint' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QPoint QVariant::toPoint() const
    self.assertAnswer(one.toPoint(), QPoint(0, 0))
    self.assertAnswer(other.toPoint(), QPoint(0, 0))
    self.assertAnswer(empty.toPoint(), QPoint(0, 0))

  def test_to_point_f(self) -> None:
    """What 'toPointF' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QPointF QVariant::toPointF() const
    self.assertAnswer(one.toPointF(), QPointF(0.0, 0.0))
    self.assertAnswer(other.toPointF(), QPointF(0.0, 0.0))
    self.assertAnswer(empty.toPointF(), QPointF(0.0, 0.0))

  def test_to_rect(self) -> None:
    """What 'toRect' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QRect QVariant::toRect() const
    self.assertAnswer(one.toRect(), QRect(0, 0, 0, 0))
    self.assertAnswer(other.toRect(), QRect(0, 0, 0, 0))
    self.assertAnswer(empty.toRect(), QRect(0, 0, 0, 0))

  def test_to_size(self) -> None:
    """What 'toSize' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QSize QVariant::toSize() const
    self.assertAnswer(one.toSize(), QSize(-1, -1))
    self.assertAnswer(other.toSize(), QSize(-1, -1))
    self.assertAnswer(empty.toSize(), QSize(-1, -1))

  def test_to_size_f(self) -> None:
    """What 'toSizeF' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QSizeF QVariant::toSizeF() const
    self.assertAnswer(one.toSizeF(), QSizeF(-1.0, -1.0))
    self.assertAnswer(other.toSizeF(), QSizeF(-1.0, -1.0))
    self.assertAnswer(empty.toSizeF(), QSizeF(-1.0, -1.0))

  def test_to_line(self) -> None:
    """What 'toLine' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QLine QVariant::toLine() const
    self.assertAnswer(one.toLine(), QLine(0, 0, 0, 0))
    self.assertAnswer(other.toLine(), QLine(0, 0, 0, 0))
    self.assertAnswer(empty.toLine(), QLine(0, 0, 0, 0))

  def test_to_line_f(self) -> None:
    """What 'toLineF' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QLineF QVariant::toLineF() const
    self.assertAnswer(one.toLineF(), QLineF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.toLineF(), QLineF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(empty.toLineF(), QLineF(0.0, 0.0, 0.0, 0.0))

  def test_to_rect_f(self) -> None:
    """What 'toRectF' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QRectF QVariant::toRectF() const
    self.assertAnswer(one.toRectF(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.toRectF(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(empty.toRectF(), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_to_regular_expression(self) -> None:
    """What 'toRegularExpression' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QRegularExpression QVariant::toRegularExpression() const
    self.assertAnswer(
        one.toRegularExpression(),
        QRegularExpression('', QRegularExpression.PatternOption(0)))
    self.assertAnswer(
        other.toRegularExpression(),
        QRegularExpression('', QRegularExpression.PatternOption(0)))
    self.assertAnswer(
        empty.toRegularExpression(),
        QRegularExpression('', QRegularExpression.PatternOption(0)))

  def test_to_easing_curve(self) -> None:
    """What 'toEasingCurve' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QEasingCurve QVariant::toEasingCurve() const
    self.assertAnswer(
        one.toEasingCurve(), QEasingCurve(QEasingCurve.Type(0)))
    self.assertAnswer(
        other.toEasingCurve(), QEasingCurve(QEasingCurve.Type(0)))
    self.assertAnswer(
        empty.toEasingCurve(), QEasingCurve(QEasingCurve.Type(0)))

  def test_to_uuid(self) -> None:
    """What 'toUuid' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QUuid QVariant::toUuid() const
    self.assertAnswer(one.toUuid(), QUuid())
    self.assertAnswer(other.toUuid(), QUuid())
    self.assertAnswer(empty.toUuid(), QUuid())

  def test_to_url(self) -> None:
    """What 'toUrl' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QUrl QVariant::toUrl() const
    self.assertAnswer(one.toUrl(), QUrl())
    self.assertAnswer(other.toUrl(), QUrl('12'))
    self.assertAnswer(empty.toUrl(), QUrl())

  def test_to_json_value(self) -> None:
    """What 'toJsonValue' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QJsonValue QVariant::toJsonValue() const
    self.assertAnswer(one.toJsonValue(), QJsonValue(5.0))
    self.assertAnswer(other.toJsonValue(), QJsonValue('12'))
    self.assertAnswer(empty.toJsonValue(), QJsonValue())

  def test_to_json_object(self) -> None:
    """What 'toJsonObject' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QJsonObject QVariant::toJsonObject() const
    self.assertAnswer(
        one.toJsonObject(), QJsonDocument.fromJson(b'{}').object())
    self.assertAnswer(
        other.toJsonObject(), QJsonDocument.fromJson(b'{}').object())
    self.assertAnswer(
        empty.toJsonObject(), QJsonDocument.fromJson(b'{}').object())

  def test_to_json_array(self) -> None:
    """What 'toJsonArray' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QJsonArray QVariant::toJsonArray() const
    self.assertAnswer(
        one.toJsonArray(), QJsonDocument.fromJson(b'[]').array())
    self.assertAnswer(
        other.toJsonArray(), QJsonDocument.fromJson(b'[]').array())
    self.assertAnswer(
        empty.toJsonArray(), QJsonDocument.fromJson(b'[]').array())

  def test_to_json_document(self) -> None:
    """What 'toJsonDocument' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QJsonDocument QVariant::toJsonDocument() const
    self.assertAnswer(one.toJsonDocument(), QJsonDocument.fromJson(b''))
    self.assertAnswer(other.toJsonDocument(), QJsonDocument.fromJson(b''))
    self.assertAnswer(empty.toJsonDocument(), QJsonDocument.fromJson(b''))

  def test_to_model_index(self) -> None:
    """What 'toModelIndex' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QModelIndex QVariant::toModelIndex() const
    self.assertAnswer(one.toModelIndex(), QModelIndex())
    self.assertAnswer(other.toModelIndex(), QModelIndex())
    self.assertAnswer(empty.toModelIndex(), QModelIndex())

  def test_to_persistent_model_index(self) -> None:
    """What 'toPersistentModelIndex' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QPersistentModelIndex QVariant::toPersistentModelIndex() const
    given = one.toPersistentModelIndex()
    self.assertIs(type(given), QPersistentModelIndex)
    given = other.toPersistentModelIndex()
    self.assertIs(type(given), QPersistentModelIndex)
    given = empty.toPersistentModelIndex()
    self.assertIs(type(given), QPersistentModelIndex)

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  Type QVariant::type() const
    self.assertAnswer(one.type(), QVariant.Type.Int)
    self.assertAnswer(other.type(), QVariant.Type.String)
    self.assertAnswer(empty.type(), QVariant.Type.Invalid)

  def test_equals(self) -> None:
    """What 'equals' answers."""
    one, other = self.one, self.other
    #  bool QVariant::equals(const QVariant &other) const
    self.assertAnswer(one.equals(other), False)
    self.assertAnswer(other.equals(one), False)
    self.assertAnswer(one.equals(one), True)
    self.assertAnswer(other.equals(QVariant('12')), True)

  def test_set_value(self) -> None:
    """What 'setValue' answers."""
    one, other = self.one, self.other
    #  void QVariant::setValue(const QVariant &avalue)
    one.setValue(other)
    self.assertAnswer(one, QVariant('12'))
    other.setValue(one)
    self.assertAnswer(other, QVariant('12'))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QVariant &lhs, const QVariant &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QVariant('12'), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QVariant &lhs, const QVariant &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QVariant('12'), False)

  def test_made(self) -> None:
    """What a new QVariant answers."""
    #  QVariant::QVariant()
    self.assertAnswer(QVariant(), QVariant())
    #  QVariant::QVariant(const QVariant &other)
    self.assertAnswer(QVariant(QVariant('12')), QVariant('12'))
    self.assertAnswer(QVariant(QVariant(2.5)), QVariant(2.5))
    #  QVariant::QVariant(int i)
    self.assertAnswer(QVariant(2), QVariant(2))
    self.assertAnswer(QVariant(3), QVariant(3))
    #  QVariant::QVariant(bool b)
    self.assertAnswer(QVariant(True), QVariant(True))
    self.assertAnswer(QVariant(False), QVariant(False))
    #  QVariant::QVariant(double d)
    self.assertAnswer(QVariant(1.5), QVariant(1.5))
    self.assertAnswer(QVariant(0.25), QVariant(0.25))
    #  QVariant::QVariant(QDate date)
    self.assertAnswer(
        QVariant(QDate(2024, 2, 29)), QVariant(QDate(2024, 2, 29)))
    self.assertAnswer(
        QVariant(QDate(1999, 12, 31)), QVariant(QDate(1999, 12, 31)))
    #  QVariant::QVariant(QTime time)
    self.assertAnswer(
        QVariant(QTime(13, 45, 30, 250)), QVariant(QTime(13, 45, 30, 250)))
    self.assertAnswer(
        QVariant(QTime(6, 5, 4, 3)), QVariant(QTime(6, 5, 4, 3)))
    #  QVariant::QVariant(const QByteArray &bytearray)
    self.assertAnswer(
        QVariant(QByteArray(b'Hello World')),
        QVariant(QByteArray(b'Hello World')))
    self.assertAnswer(
        QVariant(QByteArray(b'abcdefgh')), QVariant(QByteArray(b'abcdefgh')))
    #  QVariant::QVariant(const QDateTime &datetime)
    self.assertAnswer(
        QVariant(
            QDateTime(
                QDate(2024, 2, 29),
                QTime(13, 45, 30, 250),
                QTimeZone(QTimeZone.Initialization.UTC))),
        QVariant(
            QDateTime(
                QDate(2024, 2, 29),
                QTime(13, 45, 30, 250),
                QTimeZone(QTimeZone.Initialization.UTC))))
    self.assertAnswer(
        QVariant(
            QDateTime(
                QDate(1999, 12, 31),
                QTime(6, 5, 4, 3),
                QTimeZone.fromSecondsAheadOfUtc(3600))),
        QVariant(
            QDateTime(
                QDate(1999, 12, 31),
                QTime(6, 5, 4, 3),
                QTimeZone.fromSecondsAheadOfUtc(3600))))
    #  QVariant::QVariant(const QString &string)
    self.assertAnswer(QVariant('Hello World'), QVariant('Hello World'))
    self.assertAnswer(QVariant('abcdefgh'), QVariant('abcdefgh'))
    #  QVariant::QVariant(const QStringList &stringlist)
    self.assertAnswer(
        QVariant(
            QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op'])),
        QVariant(
            QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op'])))
    self.assertAnswer(
        QVariant(QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e'])),
        QVariant(QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e'])))
    #  QVariant::QVariant(const QUrl &url)
    self.assertAnswer(
        QVariant(QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top')),
        QVariant(QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top')))
    self.assertAnswer(
        QVariant(QUrl('file:///home/me/notes.txt')),
        QVariant(QUrl('file:///home/me/notes.txt')))
    #  QVariant::QVariant(QSize size)
    self.assertAnswer(QVariant(QSize(30, 20)), QVariant(QSize(30, 20)))
    self.assertAnswer(QVariant(QSize(7, 45)), QVariant(QSize(7, 45)))
    #  QVariant::QVariant(QSizeF size)
    self.assertAnswer(QVariant(QSizeF(2.5, 4.0)), QVariant(QSizeF(2.5, 4.0)))
    self.assertAnswer(
        QVariant(QSizeF(6.25, 1.5)), QVariant(QSizeF(6.25, 1.5)))
    #  QVariant::QVariant(QPoint pt)
    self.assertAnswer(QVariant(QPoint(3, -4)), QVariant(QPoint(3, -4)))
    self.assertAnswer(QVariant(QPoint(-7, 5)), QVariant(QPoint(-7, 5)))
    #  QVariant::QVariant(QPointF pt)
    self.assertAnswer(
        QVariant(QPointF(1.5, -2.0)), QVariant(QPointF(1.5, -2.0)))
    self.assertAnswer(
        QVariant(QPointF(-0.75, 3.25)), QVariant(QPointF(-0.75, 3.25)))
    #  QVariant::QVariant(QRect rect)
    self.assertAnswer(
        QVariant(QRect(2, 3, 40, 30)), QVariant(QRect(2, 3, 40, 30)))
    self.assertAnswer(
        QVariant(QRect(-5, 10, 25, 15)), QVariant(QRect(-5, 10, 25, 15)))
    #  QVariant::QVariant(QRectF rect)
    self.assertAnswer(
        QVariant(QRectF(1.5, 2.0, 40.0, 30.5)),
        QVariant(QRectF(1.5, 2.0, 40.0, 30.5)))
    self.assertAnswer(
        QVariant(QRectF(-5.25, 10.0, 25.0, 15.0)),
        QVariant(QRectF(-5.25, 10.0, 25.0, 15.0)))
    #  QVariant::QVariant(const char *str)
    self.assertAnswer(QVariant('Hello World'), QVariant('Hello World'))
    self.assertAnswer(QVariant('abcdefgh'), QVariant('abcdefgh'))
    #  QVariant::QVariant(QLatin1StringView string)
    self.assertAnswer(
        QVariant(QLatin1String('Hello World')), QVariant('Hello World'))
    self.assertAnswer(
        QVariant(QLatin1String('abcdefgh')), QVariant('abcdefgh'))
    #  QVariant::QVariant(Type type)
    self.assertAnswer(QVariant(QVariant.Type.Bool), QVariant(False))
    self.assertAnswer(QVariant(QVariant.Type.UserType), QVariant())

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QVariant::swap(QVariant &other)
    given = QVariant(5)
    one.swap(given)
    self.assertAnswer(one, QVariant(5))
    self.assertAnswer(given, QVariant(5))
    given = QVariant('12')
    other.swap(given)
    self.assertAnswer(other, QVariant('12'))
    self.assertAnswer(given, QVariant('12'))

  def test_convert(self) -> None:
    """What 'convert' answers."""
    one, other = self.one, self.other
    #  bool QVariant::convert(QMetaType type)
    self.assertAnswer(one.convert(QMetaType.fromName(b'QString')), True)
    self.assertAnswer(one, QVariant('5'))
    self.assertAnswer(other.convert(QMetaType.fromName(b'int')), True)
    self.assertAnswer(other, QVariant(12))
    self.assertAnswer(one.convert(QMetaType.fromName(b'double')), True)
    self.assertAnswer(one, QVariant(5.0))
    self.assertAnswer(other.convert(QMetaType.fromName(b'QString')), True)
    self.assertAnswer(other, QVariant('12'))
    #  bool QVariant::convert(int targetTypeId)
    self.assertAnswer(one.convert(2), True)
    self.assertAnswer(one, QVariant(5))
    self.assertAnswer(other.convert(3), True)
    self.assertAnswer(other, QVariant(12))
    self.assertAnswer(one.convert(5), True)
    self.assertAnswer(one, QVariant(5))
    self.assertAnswer(other.convert(7), True)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  void QVariant::clear()
    one.clear()
    self.assertAnswer(one, QVariant())
    other.clear()
    self.assertAnswer(other, QVariant())
    empty.clear()
    self.assertAnswer(empty, QVariant())

  def test_detach(self) -> None:
    """What 'detach' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  void QVariant::detach()
    one.detach()
    self.assertAnswer(one, QVariant(5))
    other.detach()
    self.assertAnswer(other, QVariant('12'))
    empty.detach()
    self.assertAnswer(empty, QVariant())

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  void *QVariant::data()
    one.data()
    self.assertAnswer(one, QVariant(5))
    other.data()
    self.assertAnswer(other, QVariant('12'))
    empty.data()
    self.assertAnswer(empty, QVariant())

  def test_data_ptr(self) -> None:
    """What 'data_ptr' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  DataPtr &QVariant::data_ptr()
    one.data_ptr()
    self.assertAnswer(one, QVariant(5))
    other.data_ptr()
    self.assertAnswer(other, QVariant('12'))
    empty.data_ptr()
    self.assertAnswer(empty, QVariant())
