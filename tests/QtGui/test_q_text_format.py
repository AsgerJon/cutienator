"""
TestQTextFormat asks each function of QTextFormat what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QList, QMap, QVariant, Qt
from cutienator.QtGui import QBrush, QColor, QGuiApplication, QPen
from cutienator.QtGui import QTextBlockFormat, QTextCharFormat, QTextFormat
from cutienator.QtGui import QTextFrameFormat, QTextImageFormat, QTextLength
from cutienator.QtGui import QTextListFormat, QTextTableCellFormat
from cutienator.QtGui import QTextTableFormat

from tests.charon_test import CharonTest


class TestQTextFormat(CharonTest):
  """The functions of QTextFormat."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTextFormat(2)
    self.other = QTextFormat(1)

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QTextFormat::isValid() const
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(other.isValid(), True)

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other = self.one, self.other
    #  bool QTextFormat::isEmpty() const
    self.assertAnswer(one.isEmpty(), True)
    self.assertAnswer(other.isEmpty(), True)

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  int QTextFormat::type() const
    self.assertAnswer(one.type(), 2)
    self.assertAnswer(other.type(), 1)

  def test_object_index(self) -> None:
    """What 'objectIndex' answers."""
    one, other = self.one, self.other
    #  int QTextFormat::objectIndex() const
    self.assertAnswer(one.objectIndex(), -1)
    self.assertAnswer(other.objectIndex(), -1)

  def test_property(self) -> None:
    """What 'property' answers."""
    one, other = self.one, self.other
    #  QVariant QTextFormat::property(int propertyId) const
    self.assertAnswer(one.property(2), QVariant())
    self.assertAnswer(other.property(3), QVariant())

  def test_has_property(self) -> None:
    """What 'hasProperty' answers."""
    one, other = self.one, self.other
    #  bool QTextFormat::hasProperty(int propertyId) const
    self.assertAnswer(one.hasProperty(2), False)
    self.assertAnswer(other.hasProperty(3), False)
    self.assertAnswer(one.hasProperty(5), False)
    self.assertAnswer(other.hasProperty(7), False)

  def test_bool_property(self) -> None:
    """What 'boolProperty' answers."""
    one, other = self.one, self.other
    #  bool QTextFormat::boolProperty(int propertyId) const
    self.assertAnswer(one.boolProperty(2), False)
    self.assertAnswer(other.boolProperty(3), False)
    self.assertAnswer(one.boolProperty(5), False)
    self.assertAnswer(other.boolProperty(7), False)

  def test_int_property(self) -> None:
    """What 'intProperty' answers."""
    one, other = self.one, self.other
    #  int QTextFormat::intProperty(int propertyId) const
    self.assertAnswer(one.intProperty(2), 0)
    self.assertAnswer(other.intProperty(3), 0)

  def test_double_property(self) -> None:
    """What 'doubleProperty' answers."""
    one, other = self.one, self.other
    #  qreal QTextFormat::doubleProperty(int propertyId) const
    self.assertAnswer(one.doubleProperty(2), 0.0)
    self.assertAnswer(other.doubleProperty(3), 0.0)

  def test_string_property(self) -> None:
    """What 'stringProperty' answers."""
    one, other = self.one, self.other
    #  QString QTextFormat::stringProperty(int propertyId) const
    self.assertAnswer(one.stringProperty(2), '')
    self.assertAnswer(other.stringProperty(3), '')

  def test_color_property(self) -> None:
    """What 'colorProperty' answers."""
    one, other = self.one, self.other
    #  QColor QTextFormat::colorProperty(int propertyId) const
    self.assertAnswer(one.colorProperty(2), QColor())
    self.assertAnswer(other.colorProperty(3), QColor())

  def test_pen_property(self) -> None:
    """What 'penProperty' answers."""
    one, other = self.one, self.other
    #  QPen QTextFormat::penProperty(int propertyId) const
    self.assertAnswer(
        one.penProperty(2),
        QPen(
            QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(0),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    self.assertAnswer(
        other.penProperty(3),
        QPen(
            QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(0),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))

  def test_brush_property(self) -> None:
    """What 'brushProperty' answers."""
    one, other = self.one, self.other
    #  QBrush QTextFormat::brushProperty(int propertyId) const
    self.assertAnswer(
        one.brushProperty(2), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(
        other.brushProperty(3),
        QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))

  def test_length_property(self) -> None:
    """What 'lengthProperty' answers."""
    one, other = self.one, self.other
    #  QTextLength QTextFormat::lengthProperty(int propertyId) const
    self.assertAnswer(
        one.lengthProperty(2), QTextLength(QTextLength.Type(0), 0.0))
    self.assertAnswer(
        other.lengthProperty(3), QTextLength(QTextLength.Type(0), 0.0))

  def test_length_vector_property(self) -> None:
    """What 'lengthVectorProperty' answers."""
    one, other = self.one, self.other
    #  QList<QTextLength> QTextFormat::lengthVectorProperty(int propertyId)
    #      const
    self.assertAnswer(one.lengthVectorProperty(2), QList[QTextLength]([]))
    self.assertAnswer(other.lengthVectorProperty(3), QList[QTextLength]([]))

  def test_properties(self) -> None:
    """What 'properties' answers."""
    one, other = self.one, self.other
    #  QMap<int, QVariant> QTextFormat::properties() const
    self.assertAnswer(one.properties(), QMap[int, QVariant]({}))
    self.assertAnswer(other.properties(), QMap[int, QVariant]({}))

  def test_property_count(self) -> None:
    """What 'propertyCount' answers."""
    one, other = self.one, self.other
    #  int QTextFormat::propertyCount() const
    self.assertAnswer(one.propertyCount(), 0)
    self.assertAnswer(other.propertyCount(), 0)

  def test_object_type(self) -> None:
    """What 'objectType' answers."""
    one, other = self.one, self.other
    #  int QTextFormat::objectType() const
    self.assertAnswer(one.objectType(), 0)
    self.assertAnswer(other.objectType(), 0)

  def test_is_char_format(self) -> None:
    """What 'isCharFormat' answers."""
    one, other = self.one, self.other
    #  bool QTextFormat::isCharFormat() const
    self.assertAnswer(one.isCharFormat(), True)
    self.assertAnswer(other.isCharFormat(), False)

  def test_is_block_format(self) -> None:
    """What 'isBlockFormat' answers."""
    one, other = self.one, self.other
    #  bool QTextFormat::isBlockFormat() const
    self.assertAnswer(one.isBlockFormat(), False)
    self.assertAnswer(other.isBlockFormat(), True)

  def test_is_list_format(self) -> None:
    """What 'isListFormat' answers."""
    one, other = self.one, self.other
    #  bool QTextFormat::isListFormat() const
    self.assertAnswer(one.isListFormat(), False)
    self.assertAnswer(other.isListFormat(), False)

  def test_is_frame_format(self) -> None:
    """What 'isFrameFormat' answers."""
    one, other = self.one, self.other
    #  bool QTextFormat::isFrameFormat() const
    self.assertAnswer(one.isFrameFormat(), False)
    self.assertAnswer(other.isFrameFormat(), False)

  def test_is_image_format(self) -> None:
    """What 'isImageFormat' answers."""
    one, other = self.one, self.other
    #  bool QTextFormat::isImageFormat() const
    self.assertAnswer(one.isImageFormat(), False)
    self.assertAnswer(other.isImageFormat(), False)

  def test_is_table_format(self) -> None:
    """What 'isTableFormat' answers."""
    one, other = self.one, self.other
    #  bool QTextFormat::isTableFormat() const
    self.assertAnswer(one.isTableFormat(), False)
    self.assertAnswer(other.isTableFormat(), False)

  def test_is_table_cell_format(self) -> None:
    """What 'isTableCellFormat' answers."""
    one, other = self.one, self.other
    #  bool QTextFormat::isTableCellFormat() const
    self.assertAnswer(one.isTableCellFormat(), False)
    self.assertAnswer(other.isTableCellFormat(), False)

  def test_to_block_format(self) -> None:
    """What 'toBlockFormat' answers."""
    one, other = self.one, self.other
    #  QTextBlockFormat QTextFormat::toBlockFormat() const
    given = one.toBlockFormat()
    self.assertIs(type(given), QTextBlockFormat)
    self.assertAnswer(given.isValid(), False)
    self.assertAnswer(given.type(), 2)
    self.assertAnswer(given.isCharFormat(), True)
    self.assertAnswer(given.isBlockFormat(), False)
    given = other.toBlockFormat()
    self.assertIs(type(given), QTextBlockFormat)

  def test_to_char_format(self) -> None:
    """What 'toCharFormat' answers."""
    one, other = self.one, self.other
    #  QTextCharFormat QTextFormat::toCharFormat() const
    given = one.toCharFormat()
    self.assertIs(type(given), QTextCharFormat)
    given = other.toCharFormat()
    self.assertIs(type(given), QTextCharFormat)
    self.assertAnswer(given.isValid(), False)
    self.assertAnswer(given.type(), 1)
    self.assertAnswer(given.isCharFormat(), False)
    self.assertAnswer(given.isBlockFormat(), True)

  def test_to_list_format(self) -> None:
    """What 'toListFormat' answers."""
    one, other = self.one, self.other
    #  QTextListFormat QTextFormat::toListFormat() const
    given = one.toListFormat()
    self.assertIs(type(given), QTextListFormat)
    self.assertAnswer(given.isValid(), False)
    self.assertAnswer(given.indent(), 0)
    self.assertAnswer(given.start(), 0)
    self.assertAnswer(given.isEmpty(), True)
    self.assertAnswer(given.type(), 2)
    self.assertAnswer(given.properties(), QMap[int, QVariant]({}))
    self.assertAnswer(given.propertyCount(), 0)
    self.assertAnswer(given.isCharFormat(), True)
    self.assertAnswer(given.isListFormat(), False)
    given = other.toListFormat()
    self.assertIs(type(given), QTextListFormat)
    self.assertAnswer(given.isValid(), False)
    self.assertAnswer(given.indent(), 0)
    self.assertAnswer(given.start(), 0)
    self.assertAnswer(given.isEmpty(), True)
    self.assertAnswer(given.type(), 1)
    self.assertAnswer(given.properties(), QMap[int, QVariant]({}))
    self.assertAnswer(given.propertyCount(), 0)
    self.assertAnswer(given.isBlockFormat(), True)
    self.assertAnswer(given.isListFormat(), False)

  def test_to_table_format(self) -> None:
    """What 'toTableFormat' answers."""
    one, other = self.one, self.other
    #  QTextTableFormat QTextFormat::toTableFormat() const
    given = one.toTableFormat()
    self.assertIs(type(given), QTextTableFormat)
    self.assertAnswer(given.isValid(), False)
    self.assertAnswer(given.cellPadding(), 0.0)
    self.assertAnswer(given.borderCollapse(), False)
    self.assertAnswer(given.border(), 0.0)
    self.assertAnswer(
        given.borderBrush(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(
        given.borderStyle(), QTextFrameFormat.BorderStyle.BorderStyle_None)
    self.assertAnswer(given.isEmpty(), True)
    self.assertAnswer(given.type(), 2)
    self.assertAnswer(given.properties(), QMap[int, QVariant]({}))
    self.assertAnswer(given.propertyCount(), 0)
    self.assertAnswer(given.objectType(), 0)
    self.assertAnswer(given.isCharFormat(), True)
    self.assertAnswer(given.isFrameFormat(), False)
    self.assertAnswer(given.isTableFormat(), False)
    given = other.toTableFormat()
    self.assertIs(type(given), QTextTableFormat)
    self.assertAnswer(given.isValid(), False)
    self.assertAnswer(given.cellPadding(), 0.0)
    self.assertAnswer(given.borderCollapse(), False)
    self.assertAnswer(given.border(), 0.0)
    self.assertAnswer(
        given.borderBrush(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(
        given.borderStyle(), QTextFrameFormat.BorderStyle.BorderStyle_None)
    self.assertAnswer(given.isEmpty(), True)
    self.assertAnswer(given.type(), 1)
    self.assertAnswer(given.properties(), QMap[int, QVariant]({}))
    self.assertAnswer(given.propertyCount(), 0)
    self.assertAnswer(given.objectType(), 0)
    self.assertAnswer(given.isBlockFormat(), True)
    self.assertAnswer(given.isFrameFormat(), False)
    self.assertAnswer(given.isTableFormat(), False)

  def test_to_frame_format(self) -> None:
    """What 'toFrameFormat' answers."""
    one, other = self.one, self.other
    #  QTextFrameFormat QTextFormat::toFrameFormat() const
    given = one.toFrameFormat()
    self.assertIs(type(given), QTextFrameFormat)
    self.assertAnswer(given.isValid(), False)
    self.assertAnswer(
        given.borderBrush(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(
        given.borderStyle(), QTextFrameFormat.BorderStyle.BorderStyle_None)
    self.assertAnswer(given.isEmpty(), True)
    self.assertAnswer(given.type(), 2)
    self.assertAnswer(given.properties(), QMap[int, QVariant]({}))
    self.assertAnswer(given.propertyCount(), 0)
    self.assertAnswer(given.isCharFormat(), True)
    self.assertAnswer(given.isFrameFormat(), False)
    given = other.toFrameFormat()
    self.assertIs(type(given), QTextFrameFormat)
    self.assertAnswer(given.isValid(), False)
    self.assertAnswer(
        given.borderBrush(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(
        given.borderStyle(), QTextFrameFormat.BorderStyle.BorderStyle_None)
    self.assertAnswer(given.isEmpty(), True)
    self.assertAnswer(given.type(), 1)
    self.assertAnswer(given.properties(), QMap[int, QVariant]({}))
    self.assertAnswer(given.propertyCount(), 0)
    self.assertAnswer(given.isBlockFormat(), True)
    self.assertAnswer(given.isFrameFormat(), False)

  def test_to_image_format(self) -> None:
    """What 'toImageFormat' answers."""
    one, other = self.one, self.other
    #  QTextImageFormat QTextFormat::toImageFormat() const
    given = one.toImageFormat()
    self.assertIs(type(given), QTextImageFormat)
    self.assertAnswer(given.isValid(), False)
    self.assertAnswer(given.isEmpty(), True)
    self.assertAnswer(given.properties(), QMap[int, QVariant]({}))
    self.assertAnswer(given.propertyCount(), 0)
    self.assertAnswer(given.objectType(), 0)
    self.assertAnswer(given.isImageFormat(), False)
    given = other.toImageFormat()
    self.assertIs(type(given), QTextImageFormat)
    self.assertAnswer(given.isValid(), False)
    self.assertAnswer(given.isEmpty(), True)
    self.assertAnswer(given.type(), 1)
    self.assertAnswer(given.properties(), QMap[int, QVariant]({}))
    self.assertAnswer(given.propertyCount(), 0)
    self.assertAnswer(given.objectType(), 0)
    self.assertAnswer(given.isCharFormat(), False)
    self.assertAnswer(given.isBlockFormat(), True)
    self.assertAnswer(given.isImageFormat(), False)

  def test_to_table_cell_format(self) -> None:
    """What 'toTableCellFormat' answers."""
    one, other = self.one, self.other
    #  QTextTableCellFormat QTextFormat::toTableCellFormat() const
    given = one.toTableCellFormat()
    self.assertIs(type(given), QTextTableCellFormat)
    self.assertAnswer(given.isValid(), False)
    self.assertAnswer(given.isEmpty(), True)
    self.assertAnswer(given.properties(), QMap[int, QVariant]({}))
    self.assertAnswer(given.propertyCount(), 0)
    self.assertAnswer(given.objectType(), 0)
    self.assertAnswer(given.isTableCellFormat(), False)
    given = other.toTableCellFormat()
    self.assertIs(type(given), QTextTableCellFormat)
    self.assertAnswer(given.isValid(), False)
    self.assertAnswer(given.isEmpty(), True)
    self.assertAnswer(given.type(), 1)
    self.assertAnswer(given.properties(), QMap[int, QVariant]({}))
    self.assertAnswer(given.propertyCount(), 0)
    self.assertAnswer(given.objectType(), 0)
    self.assertAnswer(given.isCharFormat(), False)
    self.assertAnswer(given.isBlockFormat(), True)
    self.assertAnswer(given.isTableCellFormat(), False)

  def test_layout_direction(self) -> None:
    """What 'layoutDirection' answers."""
    one, other = self.one, self.other
    #  Qt::LayoutDirection QTextFormat::layoutDirection() const
    self.assertAnswer(
        one.layoutDirection(), Qt.LayoutDirection.LayoutDirectionAuto)
    self.assertAnswer(
        other.layoutDirection(), Qt.LayoutDirection.LayoutDirectionAuto)

  def test_background(self) -> None:
    """What 'background' answers."""
    one, other = self.one, self.other
    #  QBrush QTextFormat::background() const
    self.assertAnswer(
        one.background(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(
        other.background(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))

  def test_foreground(self) -> None:
    """What 'foreground' answers."""
    one, other = self.one, self.other
    #  QBrush QTextFormat::foreground() const
    self.assertAnswer(
        one.foreground(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(
        other.foreground(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))

  def test_set_object_index(self) -> None:
    """What 'setObjectIndex' answers."""
    one, other = self.one, self.other
    #  void QTextFormat::setObjectIndex(int object)
    one.setObjectIndex(2)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.objectIndex(), 2)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({0: QVariant(2)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setObjectIndex(3)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(other.objectIndex(), 3)
    self.assertAnswer(
        other.properties(), QMap[int, QVariant]({0: QVariant(3)}))
    self.assertAnswer(other.propertyCount(), 1)

  def test_set_property(self) -> None:
    """What 'setProperty' answers."""
    one, other = self.one, self.other
    #  void QTextFormat::setProperty(int propertyId, const QVariant &value)
    one.setProperty(2, QVariant(5))
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({2: QVariant(5)}))
    self.assertAnswer(one.propertyCount(), 1)
    other.setProperty(3, QVariant('12'))
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(
        other.properties(), QMap[int, QVariant]({3: QVariant('12')}))
    self.assertAnswer(other.propertyCount(), 1)
    #  void QTextFormat::setProperty(int propertyId, const QList<QTextLength>
    #      &lengths)
    one.setProperty(
        2,
        QList[QTextLength](
            [
                QTextLength(QTextLength.Type.FixedLength, 2.5),
                QTextLength(QTextLength.Type.PercentageLength, 40.0),
                QTextLength(QTextLength.Type.FixedLength, 2.5)]))
    other.setProperty(
        3,
        QList[QTextLength](
            [
                QTextLength(QTextLength.Type.PercentageLength, 40.0),
                QTextLength(QTextLength.Type.FixedLength, 2.5),
                QTextLength(QTextLength.Type.PercentageLength, 40.0)]))

  def test_set_object_type(self) -> None:
    """What 'setObjectType' answers."""
    one, other = self.one, self.other
    #  void QTextFormat::setObjectType(int type)
    one.setObjectType(2)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({12032: QVariant(2)}))
    self.assertAnswer(one.propertyCount(), 1)
    self.assertAnswer(one.objectType(), 2)
    other.setObjectType(3)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(
        other.properties(), QMap[int, QVariant]({12032: QVariant(3)}))
    self.assertAnswer(other.propertyCount(), 1)
    self.assertAnswer(other.objectType(), 3)

  def test_set_layout_direction(self) -> None:
    """What 'setLayoutDirection' answers."""
    one, other = self.one, self.other
    #  void QTextFormat::setLayoutDirection(Qt::LayoutDirection direction)
    one.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(
        one.properties(), QMap[int, QVariant]({2049: QVariant(1)}))
    self.assertAnswer(one.propertyCount(), 1)
    self.assertAnswer(one.layoutDirection(), Qt.LayoutDirection.RightToLeft)
    other.setLayoutDirection(Qt.LayoutDirection.LayoutDirectionAuto)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(
        other.properties(), QMap[int, QVariant]({2049: QVariant(2)}))
    self.assertAnswer(other.propertyCount(), 1)

  def test_set_background(self) -> None:
    """What 'setBackground' answers."""
    one, other = self.one, self.other
    #  void QTextFormat::setBackground(const QBrush &brush)
    one.setBackground(QBrush(QColor(12, 34, 56)))
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.propertyCount(), 1)
    self.assertAnswer(
        one.background(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    other.setBackground(
        QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern))
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(other.propertyCount(), 1)
    self.assertAnswer(
        other.background(),
        QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))

  def test_set_foreground(self) -> None:
    """What 'setForeground' answers."""
    one, other = self.one, self.other
    #  void QTextFormat::setForeground(const QBrush &brush)
    one.setForeground(QBrush(QColor(12, 34, 56)))
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.propertyCount(), 1)
    self.assertAnswer(
        one.foreground(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    other.setForeground(
        QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern))
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(other.propertyCount(), 1)
    self.assertAnswer(
        other.foreground(),
        QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QTextFormat::operator==(const QTextFormat &rhs) const
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QTextFormat(2), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QTextFormat::operator!=(const QTextFormat &rhs) const
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QTextFormat(2), True)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDataStream &operator<<(QDataStream &a0, const QTextFormat &a1)
    self.assertAnswer(
        self.written(one), QByteArray(b'\x00\x00\x00\x02\x00\x00\x00\x00'))
    self.assertAnswer(
        self.written(other), QByteArray(b'\x00\x00\x00\x01\x00\x00\x00\x00'))

  def test_made(self) -> None:
    """What a new QTextFormat answers."""
    one, other = self.one, self.other
    #  QTextFormat::QTextFormat()
    made = QTextFormat()
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(made.type(), -1)
    self.assertAnswer(made.isCharFormat(), False)
    #  QTextFormat::QTextFormat(int type)
    made = QTextFormat(2)
    made = QTextFormat(3)
    self.assertAnswer(made.type(), 3)
    self.assertAnswer(made.isCharFormat(), False)
    self.assertAnswer(made.isListFormat(), True)
    #  QTextFormat::QTextFormat(const QTextFormat &rhs)
    made = QTextFormat(other)
    self.assertAnswer(made.type(), 1)
    self.assertAnswer(made.isCharFormat(), False)
    self.assertAnswer(made.isBlockFormat(), True)
    made = QTextFormat(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QTextFormat::swap(QTextFormat &other)
    one.swap(other)
    self.assertAnswer(one.type(), 1)
    self.assertAnswer(one.isCharFormat(), False)
    self.assertAnswer(one.isBlockFormat(), True)
    other.swap(one)

  def test_merge(self) -> None:
    """What 'merge' answers."""
    one, other = self.one, self.other
    #  void QTextFormat::merge(const QTextFormat &other)
    one.merge(other)
    other.merge(one)

  def test_clear_property(self) -> None:
    """What 'clearProperty' answers."""
    one, other = self.one, self.other
    #  void QTextFormat::clearProperty(int propertyId)
    one.clearProperty(2)
    other.clearProperty(3)

  def test_clear_background(self) -> None:
    """What 'clearBackground' answers."""
    one, other = self.one, self.other
    #  void QTextFormat::clearBackground()
    one.clearBackground()
    other.clearBackground()

  def test_clear_foreground(self) -> None:
    """What 'clearForeground' answers."""
    one, other = self.one, self.other
    #  void QTextFormat::clearForeground()
    one.clearForeground()
    other.clearForeground()
