"""SampleExpert says what is handed over for a type of C++, in Python and in
C++."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast
import re
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, Optional, Tuple

  Pair = Tuple[str, str]
  Samples = Tuple[Pair, ...]


class SampleExpert:
  """
  Says what is handed over for a type of C++: a few values, each as Python
  writes it and as C++ does,

    expert.findSamples('const QPointF &')
    #  (('QPointF(1.5, -2.0)', 'QPointF(1.5, -2.0)'), ...)

  The values of one type all differ, so that two arguments handed over in
  the wrong order show, and none is a value an empty object has, so that one
  that never arrives shows. All of them are ordinary: what Qt does with
  numbers no program hands it is not asked. The numbers are small and the
  texts and lists long enough for them, so that no call asks for a place
  that is not there: C++ would read there, and Python refuses it.

  A value is written once, as Python has it, and 'writeCpp' makes the C++ of
  it. A type it has none for gives an empty tuple, and Charon leaves the
  function to the hand.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def findPlain(written: str) -> str:
    """Gives a type without what says how it is handed over: 'QPointF' for
    'const QPointF &' and for 'QPointF &&'."""
    plain = re.sub(r'^const\s+', '', written.strip())
    return re.sub(r'\s*&&?$', '', plain).strip()

  @staticmethod
  def writeCpp(text: str) -> str:
    """
    Gives a value written in Python as C++ writes it: '::' for the dots
    between names, 'QString("a")' for text and 'QByteArray("a", 1)' for
    bytes, braces for a list. No text is a literal of Qt's, which shares its
    memory with every other of the same letters.

    Parameters
    ----------

    text : str
      The value, as 'QTime(13, 45)' or "QUrl('https://example.org')".
    """
    out = []
    for part in re.split(r"(b?'(?:[^'\\]|\\.)*')", text):
      if part.startswith("b'"):
        value = ast.literal_eval(part)
        out.append('QByteArray("%s", %d)' % (''.join(
            '\\%03o' % letter if letter < 32 or letter > 126 or letter in
            b'"\\?' else chr(letter) for letter in value), len(value)))
      elif part.startswith("'"):
        value = ast.literal_eval(part)
        out.append('QString("%s")' % value.replace(
            '\\', '\\\\').replace('"', '\\"'))
      else:
        part = re.sub(r'(?<=\w)\.(?=[A-Za-z_])', '::', part)
        for old, new in (('True', 'true'), ('False', 'false')):
          part = re.sub(r'\b%s\b' % old, new, part)
        out.append(part.replace('[', '{').replace(']', '}'))
    return ''.join(out)

  @staticmethod
  def _alike(*texts: str) -> Samples:
    """Gives values with the C++ made of the Python; one that holds the
    address of an object is written in both."""
    return (*(each if isinstance(each, tuple) else (
        each, SampleExpert.writeCpp(each)) for each in texts),)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  The numbers of C++, whole ones and those with a fraction, by the name a
  #  header writes.
  __whole_numbers__ = frozenset((
      'int', 'uint', 'unsigned int', 'qsizetype', 'qint64', 'quint64',
      'qint32', 'quint32', 'qint16', 'quint16', 'qlonglong', 'qulonglong',
      'long long', 'unsigned long long', 'short', 'ushort', 'size_t',
      'unsigned short', 'long', 'unsigned long', 'ulong', 'uchar', 'quint8',
      'unsigned char', 'uint8_t', 'uint16_t', 'uint32_t', 'uint64_t',
      'QRgb'))
  __fraction_numbers__ = frozenset(('qreal', 'double', 'float'))
  #  Three texts: long enough for every number above.
  __texts__ = ("'Hello World'", "'abcdefgh'", "'x=1; y=2'")
  #  The types of C++ a text goes for, and how C++ writes it for each.
  __text_types__ = {
      'QString': 'QString("%s")',
      'QStringView': 'QStringView(u"%s")',
      'QAnyStringView': 'QAnyStringView(u"%s")',
      'const char *': '"%s"',
      'QLatin1StringView': 'QLatin1StringView("%s")',
      'QLatin1String': 'QLatin1StringView("%s")',
      'QByteArray': 'QByteArray("%s")',
      'QByteArrayView': 'QByteArrayView("%s")',
  }
  #  How Python writes the text for those that are no 'str' there.
  __text_classes__ = {
      'QLatin1StringView': 'QLatin1String(%s)',
      'QLatin1String': 'QLatin1String(%s)',
      'QByteArray': 'QByteArray(b%s)',
      'QByteArrayView': 'QByteArrayView(b%s)',
  }
  #  The types one letter goes for, in Python and in C++.
  __letter_types__ = {
      'QChar': ("QChar('%s')", "QChar(u'%s')"),
      'QLatin1Char': ("QLatin1Char('%s')", "QLatin1Char('%s')"),
      'char': ("'%s'", "'%s'"),
      'char16_t': ("ord('%s')", "u'%s'"),
      'char32_t': ("ord('%s')", "U'%s'"),
  }
  #  The classes of Qt whose objects are values, as Python writes some.
  __value_texts__ = {
      'QPoint': ('QPoint(3, -4)', 'QPoint(-7, 5)', 'QPoint(12, 9)'),
      'QPointF': ('QPointF(1.5, -2.0)', 'QPointF(-0.75, 3.25)',
                  'QPointF(4.0, 0.5)'),
      'QSize': ('QSize(30, 20)', 'QSize(7, 45)', 'QSize(16, 12)'),
      'QSizeF': ('QSizeF(2.5, 4.0)', 'QSizeF(6.25, 1.5)',
                 'QSizeF(3.0, 8.5)'),
      'QRect': ('QRect(2, 3, 40, 30)', 'QRect(-5, 10, 25, 15)',
                'QRect(20, 8, 12, 60)'),
      'QRectF': ('QRectF(1.5, 2.0, 40.0, 30.5)',
                 'QRectF(-5.25, 10.0, 25.0, 15.0)',
                 'QRectF(20.0, 8.5, 12.25, 60.0)'),
      'QLine': ('QLine(1, -2, 4, 2)', 'QLine(0, 3, -6, 5)',
                'QLine(7, 1, 2, 8)'),
      'QLineF': ('QLineF(1.5, -2.0, 4.5, 2.0)',
                 'QLineF(0.25, 3.0, -1.0, 0.5)',
                 'QLineF(-2.0, 1.0, 6.0, 7.5)'),
      'QMargins': ('QMargins(1, 2, 3, 4)', 'QMargins(9, 7, 5, 6)',
                   'QMargins(11, 8, 13, 10)'),
      'QMarginsF': ('QMarginsF(1.5, 2.0, 3.25, 4.0)',
                    'QMarginsF(9.0, 7.5, 5.0, 6.25)',
                    'QMarginsF(0.5, 8.0, 2.5, 10.0)'),
      'QDate': ('QDate(2024, 2, 29)', 'QDate(1999, 12, 31)',
                'QDate(2026, 7, 4)'),
      'QTime': ('QTime(13, 45, 30, 250)', 'QTime(6, 5, 4, 3)',
                'QTime(23, 59, 58, 7)'),
      'QTimeZone': ('QTimeZone(QTimeZone.Initialization.UTC)',
                    'QTimeZone.fromSecondsAheadOfUtc(3600)',
                    'QTimeZone.fromSecondsAheadOfUtc(-16200)'),
      'QDateTime': (
          'QDateTime(QDate(2024, 2, 29), QTime(13, 45, 30, 250), '
          'QTimeZone(QTimeZone.Initialization.UTC))',
          'QDateTime(QDate(1999, 12, 31), QTime(6, 5, 4, 3), '
          'QTimeZone.fromSecondsAheadOfUtc(3600))',
          'QDateTime(QDate(2026, 7, 4), QTime(23, 59, 58, 7), '
          'QTimeZone(QTimeZone.Initialization.UTC))'),
      'QLocale': (
          'QLocale(QLocale.Language.German, QLocale.Country.Germany)',
          'QLocale(QLocale.Language.English, QLocale.Country.UnitedStates)',
          'QLocale(QLocale.Language.Danish, QLocale.Country.Denmark)'),
      'QUrl': ("QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top')",
               "QUrl('file:///home/me/notes.txt')",
               "QUrl('http://example.com/')"),
      'QUuid': ("QUuid('{12345678-90ab-4def-8123-456789abcdef}')",
                "QUuid('{fedcba98-7654-4321-a0b1-c2d3e4f50617}')",
                "QUuid('{00112233-4455-4677-8899-aabbccddeeff}')"),
      'QVersionNumber': ('QVersionNumber(6, 12, 1)', 'QVersionNumber(6, 2)',
                         'QVersionNumber(7, 0, 3)'),
      'QStringList': (
          "QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op'])",
          "QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e'])",
          "QStringList(['p', 'q', 'r', 's', 't', 'u', 'v', 'w'])"),
      'QRegularExpression': ("QRegularExpression('l+(o)')",
                             "QRegularExpression('[a-e]+')",
                             "QRegularExpression('y=')"),
      'QVariant': ('QVariant(5)', "QVariant('12')", 'QVariant(2.5)'),
      'QJsonValue': ("QJsonValue('abc')", 'QJsonValue(2.5)',
                     'QJsonValue(True)'),
      'QJsonArray': (
          "QJsonDocument.fromJson(b'[1, \"b\", true, 4, 5, 6, 7, 8]')"
          '.array()',
          "QJsonDocument.fromJson(b'[8, 7, 6, 5, \"d\", 3, 2, 1]').array()"),
      'QJsonObject': (
          "QJsonDocument.fromJson(b'{\"abcdefgh\": 1, \"b\": \"c\"}')"
          '.object()',
          "QJsonDocument.fromJson(b'{\"Hello World\": [1], \"d\": 2.5}')"
          '.object()'),
      'QJsonDocument': (
          "QJsonDocument.fromJson(b'{\"a\": 1, \"b\": [2, 3]}')",
          "QJsonDocument.fromJson(b'[1, 2, 3, 4, 5, 6, 7, 8]')"),
      'QCborValue': ("QCborValue('abc')", 'QCborValue(2.5)',
                     'QCborValue(True)'),
      'QCborArray': (
          "QCborValue.fromCbor(QByteArray(b'\\x88\\x01\\x02\\x03\\x04\\x05"
          "\\x06\\x07\\x08')).toArray()",
          "QCborValue.fromCbor(QByteArray(b'\\x88\\x08\\x07\\x06\\x05\\x04"
          "\\x03\\x02\\x01')).toArray()"),
      'QCborMap': (
          "QCborValue.fromCbor(QByteArray(b'\\xa2\\x03\\x05\\x61a\\x07'))"
          '.toMap()',
          "QCborValue.fromCbor(QByteArray(b'\\xa2\\x02\\x61b\\x63abc\\x01'))"
          '.toMap()'),
      'QMetaType': ("QMetaType.fromName(b'QString')",
                    "QMetaType.fromName(b'int')",
                    "QMetaType.fromName(b'double')"),
      'QKeyCombination': (
          'QKeyCombination(Qt.KeyboardModifier.ControlModifier, '
          'Qt.Key.Key_A)',
          'QKeyCombination(Qt.KeyboardModifier.ShiftModifier, '
          'Qt.Key.Key_F5)'),
      'QBitArray': ("QBitArray.fromBits(b'\\x35\\x02', 10)",
                    "QBitArray.fromBits(b'\\xc6\\x01', 9)"),
      'qfloat16': ('qfloat16(1.5)', 'qfloat16(0.25)', 'qfloat16(3.0)'),
      #  Those of QtGui.
      'QColor': ('QColor(12, 34, 56)', 'QColor(200, 100, 50, 128)',
                 'QColor(0, 255, 127)'),
      'QBrush': ('QBrush(QColor(12, 34, 56))',
                 'QBrush(QColor(200, 100, 50), '
                 'Qt.BrushStyle.Dense4Pattern)'),
      'QPen': ('QPen(QBrush(QColor(12, 34, 56)), 2.5)',
               'QPen(QBrush(QColor(200, 100, 50)), 1.0, '
               'Qt.PenStyle.DashLine)'),
      'QVector2D': ('QVector2D(1.5, -2.0)', 'QVector2D(0.25, 3.0)',
                    'QVector2D(4.0, 0.5)'),
      'QVector3D': ('QVector3D(1.5, -2.0, 0.5)', 'QVector3D(0.25, 3.0, 1.0)',
                    'QVector3D(4.0, 0.5, -1.5)'),
      'QVector4D': ('QVector4D(1.5, -2.0, 0.5, 2.0)',
                    'QVector4D(0.25, 3.0, 1.0, 0.75)',
                    'QVector4D(4.0, 0.5, -1.5, 1.0)'),
      'QQuaternion': ('QQuaternion(0.5, 0.5, -0.5, 0.5)',
                      'QQuaternion(1.0, 0.25, 2.0, -0.75)'),
      'QMatrix4x4': (
          'QMatrix4x4(1.0, 0.5, 0.0, 2.0, 0.0, 2.0, 0.25, 1.0, '
          '0.0, 0.0, 1.5, 3.0, 0.0, 0.0, 0.0, 1.0)',
          'QMatrix4x4(0.5, 0.0, 1.0, 0.0, 0.0, 1.0, 0.0, -2.0, '
          '-1.0, 0.0, 0.5, 4.0, 0.0, 0.0, 0.0, 1.0)'),
      'QTransform': (
          'QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0)',
          'QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0)'),
      'QPolygon': (
          'QPolygon([QPoint(1, 2), QPoint(30, 4), QPoint(15, 26)])',
          'QPolygon([QPoint(0, 0), QPoint(9, 1), QPoint(8, 7), '
          'QPoint(-1, 5)])'),
      'QPolygonF': (
          'QPolygonF([QPointF(1.5, 2.0), QPointF(30.0, 4.5), '
          'QPointF(15.0, 26.0)])',
          'QPolygonF([QPointF(0.0, 0.0), QPointF(9.0, 1.0), '
          'QPointF(8.5, 7.0)])'),
      'QRegion': ('QRegion(QRect(2, 3, 40, 30))',
                  'QRegion(QRect(-5, 10, 25, 15))'),
      'QKeySequence': ("QKeySequence('Ctrl+A')", "QKeySequence('Alt+F4')"),
      'QImage': (
          "QImage.fromData(QByteArray(b'P3 3 2 255 255 0 0 0 255 0 0 0 255 "
          "12 34 56 200 100 50 9 8 7 '))",
          "QImage.fromData(QByteArray(b'P3 2 2 255 1 2 3 40 50 60 "
          "255 255 255 0 0 0 '))"),
      'QTextLength': ('QTextLength(QTextLength.Type.FixedLength, 2.5)',
                      'QTextLength(QTextLength.Type.PercentageLength, '
                      '40.0)'),
      'QPageRanges': ("QPageRanges.fromString('1-3,5')",
                      "QPageRanges.fromString('2,7-9')"),
      'QRgba64': ('QRgba64.fromRgba64(1000, 20000, 300, 65535)',
                  'QRgba64.fromRgba64(65535, 128, 4000, 30000)'),
  }

  #  The classes of Qt a function is handed an object of, and whose objects
  #  Charon has no words for: what they tell of themselves is read instead.
  __object_texts__ = {
      'QCalendar': ('QCalendar(QCalendar.System.Gregorian)',
                    'QCalendar(QCalendar.System.Julian)',
                    'QCalendar(QCalendar.System.Milankovic)'),
      'QDeadlineTimer': (
          'QDeadlineTimer(QDeadlineTimer.ForeverConstant.Forever)',),
      'QEasingCurve': ('QEasingCurve(QEasingCurve.Type.InQuad)',
                       'QEasingCurve(QEasingCurve.Type.OutBounce)'),
      'QModelIndex': ('QModelIndex()',),
      'QPersistentModelIndex': ('QPersistentModelIndex()',),
      'QUrlQuery': ("QUrlQuery('a=1&b=2&abcdefgh=x')", "QUrlQuery('b=5')"),
      'QCommandLineOption': ("QCommandLineOption('a', 'one of them')",
                             "QCommandLineOption('b')"),
      'QXmlStreamAttribute': ("QXmlStreamAttribute('a', 'one')",
                              "QXmlStreamAttribute('b', 'two')"),
      'QRegularExpressionMatch': (
          "QRegularExpression('l+(o)').match('Hello World')",
          "QRegularExpression('(?<abcdefgh>[a-c]+)').match('xabc')"),
      'QMimeDatabase': ('QMimeDatabase()',),
      'QEvent': ('QEvent(QEvent.Type.EnabledChange)',
                 'QEvent(QEvent.Type.Leave)'),
      'QTimerEvent': ('QTimerEvent(3)', 'QTimerEvent(5)'),
      'QMouseEvent': (
          'QMouseEvent(QEvent.Type.MouseButtonPress, QPointF(1.5, 2.0), '
          'QPointF(11.5, 12.0), Qt.MouseButton.LeftButton, '
          'Qt.MouseButton.LeftButton, Qt.KeyboardModifier.NoModifier)',
          'QMouseEvent(QEvent.Type.MouseButtonRelease, QPointF(3.0, 4.5), '
          'QPointF(13.0, 14.5), Qt.MouseButton.LeftButton, '
          'Qt.MouseButton.NoButton, Qt.KeyboardModifier.ShiftModifier)'),
      'QKeyEvent': (
          'QKeyEvent(QEvent.Type.KeyPress, 32, '
          "Qt.KeyboardModifier.NoModifier, ' ')",
          'QKeyEvent(QEvent.Type.KeyRelease, 65, '
          "Qt.KeyboardModifier.ShiftModifier, 'A')"),
      'QFocusEvent': (
          'QFocusEvent(QEvent.Type.FocusIn, '
          'Qt.FocusReason.MouseFocusReason)',
          'QFocusEvent(QEvent.Type.FocusOut, '
          'Qt.FocusReason.TabFocusReason)'),
      'QWheelEvent': (
          'QWheelEvent(QPointF(1.5, 2.0), QPointF(11.5, 12.0), '
          'QPoint(0, 0), QPoint(0, 120), Qt.MouseButton.NoButton, '
          'Qt.KeyboardModifier.NoModifier, Qt.ScrollPhase.NoScrollPhase, '
          'False)',
          'QWheelEvent(QPointF(3.0, 4.5), QPointF(13.0, 14.5), '
          'QPoint(0, 0), QPoint(0, -240), Qt.MouseButton.NoButton, '
          'Qt.KeyboardModifier.NoModifier, Qt.ScrollPhase.NoScrollPhase, '
          'False)'),
      'QEnterEvent': (
          'QEnterEvent(QPointF(1.5, 2.0), QPointF(1.5, 2.0), '
          'QPointF(11.5, 12.0))',
          'QEnterEvent(QPointF(3.0, 4.5), QPointF(3.0, 4.5), '
          'QPointF(13.0, 14.5))'),
      'QResizeEvent': ('QResizeEvent(QSize(40, 30), QSize(20, 10))',
                       'QResizeEvent(QSize(25, 15), QSize(40, 30))'),
      'QMoveEvent': ('QMoveEvent(QPoint(4, 3), QPoint(2, 1))',
                     'QMoveEvent(QPoint(25, 15), QPoint(4, 3))'),
      'QShowEvent': ('QShowEvent()',),
      'QHideEvent': ('QHideEvent()',),
      'QCloseEvent': ('QCloseEvent()',),
      'QPaintEvent': ('QPaintEvent(QRect(1, 2, 30, 20))',
                      'QPaintEvent(QRect(0, 0, 5, 4))'),
      'QDragLeaveEvent': ('QDragLeaveEvent()',),
      'QInputMethodEvent': ('QInputMethodEvent()',),
      'QStatusTipEvent': ("QStatusTipEvent('Hello World')",),
      'QHoverEvent': (
          'QHoverEvent(QEvent.Type.HoverMove, QPointF(1.5, 2.0), '
          'QPointF(11.5, 12.0), QPointF(3.0, 4.5))',),
      'QContextMenuEvent': (
          'QContextMenuEvent(QContextMenuEvent.Reason.Keyboard, '
          'QPoint(4, 3), QPoint(14, 13))',),
      'QDragEnterEvent': ((
          'QDragEnterEvent(QPoint(3, 4), Qt.DropAction.CopyAction, '
          'QMimeData(), Qt.MouseButton.LeftButton, '
          'Qt.KeyboardModifier.NoModifier)',
          'QDragEnterEvent(QPoint(3, 4), Qt::DropAction::CopyAction, '
          'new QMimeData(), Qt::MouseButton::LeftButton, '
          'Qt::KeyboardModifier::NoModifier)'),),
      'QDragMoveEvent': ((
          'QDragMoveEvent(QPoint(3, 4), Qt.DropAction.CopyAction, '
          'QMimeData(), Qt.MouseButton.LeftButton, '
          'Qt.KeyboardModifier.NoModifier)',
          'QDragMoveEvent(QPoint(3, 4), Qt::DropAction::CopyAction, '
          'new QMimeData(), Qt::MouseButton::LeftButton, '
          'Qt::KeyboardModifier::NoModifier)'),),
      'QDropEvent': ((
          'QDropEvent(QPointF(1.5, 2.0), Qt.DropAction.CopyAction, '
          'QMimeData(), Qt.MouseButton.LeftButton, '
          'Qt.KeyboardModifier.NoModifier)',
          'QDropEvent(QPointF(1.5, 2.0), Qt::DropAction::CopyAction, '
          'new QMimeData(), Qt::MouseButton::LeftButton, '
          'Qt::KeyboardModifier::NoModifier)'),),
      'QChildEvent': ((
          'QChildEvent(QEvent.Type.ChildAdded, QObject())',
          'QChildEvent(QEvent::Type::ChildAdded, new QObject())'),),
      'QActionEvent': ((
          "QActionEvent(QEvent.Type.ActionAdded.value, QAction('a'))",
          'QActionEvent(QEvent::Type::ActionAdded, new QAction("a"))'),),
      'QGraphicsSceneDragDropEvent': (
          'QGraphicsSceneDragDropEvent('
          'QEvent.Type.GraphicsSceneDragEnter)',),
      'QStyleOption': ('QStyleOption()',),
      'QStyleOptionComplex': ('QStyleOptionComplex()',),
      'QStyleOptionViewItem': ('QStyleOptionViewItem()',),
      'QStyleOptionButton': ('QStyleOptionButton()',),
      'QStyleOptionFrame': ('QStyleOptionFrame()',),
      'QStyleOptionSlider': ('QStyleOptionSlider()',),
      'QStyleOptionTab': ('QStyleOptionTab()',),
      'QStyleOptionHeader': ('QStyleOptionHeader()',),
      'QStyleOptionMenuItem': ('QStyleOptionMenuItem()',),
      'QStyleOptionComboBox': ('QStyleOptionComboBox()',),
      'QStyleOptionSpinBox': ('QStyleOptionSpinBox()',),
      'QStyleOptionToolButton': ('QStyleOptionToolButton()',),
      'QStyleOptionProgressBar': ('QStyleOptionProgressBar()',),
      'QStyleOptionGroupBox': ('QStyleOptionGroupBox()',),
      'QStyleOptionTitleBar': ('QStyleOptionTitleBar()',),
      'QStyleOptionDockWidget': ('QStyleOptionDockWidget()',),
      'QStyleOptionToolBar': ('QStyleOptionToolBar()',),
      'QStyleOptionToolBox': ('QStyleOptionToolBox()',),
      'QStyleOptionGraphicsItem': ('QStyleOptionGraphicsItem()',),
      'QStyleOptionFocusRect': ('QStyleOptionFocusRect()',),
      'QStyleOptionRubberBand': ('QStyleOptionRubberBand()',),
      'QStyleOptionSizeGrip': ('QStyleOptionSizeGrip()',),
      'QStyleOptionTabWidgetFrame': ('QStyleOptionTabWidgetFrame()',),
      'QStyleOptionTabBarBase': ('QStyleOptionTabBarBase()',),
      'QStyleOptionHeaderV2': ('QStyleOptionHeaderV2()',),
      'QHelpEvent': (
          'QHelpEvent(QEvent.Type.ToolTip, QPoint(4, 3), QPoint(14, 13))',
          'QHelpEvent(QEvent.Type.WhatsThis, QPoint(2, 1), '
          'QPoint(12, 11))'),
      'QGraphicsSceneMouseEvent': (
          'QGraphicsSceneMouseEvent(QEvent.Type.GraphicsSceneMousePress)',
          'QGraphicsSceneMouseEvent('
          'QEvent.Type.GraphicsSceneMouseRelease)'),
      'QGraphicsSceneHoverEvent': (
          'QGraphicsSceneHoverEvent('
          'QEvent.Type.GraphicsSceneHoverEnter)',
          'QGraphicsSceneHoverEvent('
          'QEvent.Type.GraphicsSceneHoverLeave)'),
      'QPixmap': (
          "QPixmap.fromImage(QImage.fromData(QByteArray(b'P3 3 2 255 255 0 "
          "0 0 255 0 0 0 255 12 34 56 200 100 50 9 8 7 ')))",
          "QPixmap.fromImage(QImage.fromData(QByteArray(b'P3 2 2 255 1 2 3 "
          "40 50 60 255 255 255 0 0 0 ')))"),
      'QFont': ("QFont('Hello World', 12)", "QFont('abcdefgh', 9, 75)"),
      'QIcon': ('QIcon()',),
      'QTextFormat': ('QTextFormat(2)', 'QTextFormat(1)'),
      'QTextCursor': ('QTextCursor()',),
      'QTextOption': (
          'QTextOption(Qt.AlignmentFlag.AlignRight)',
          'QTextOption(Qt.AlignmentFlag.AlignHCenter)'),
      'QTouchEvent': ('QTouchEvent(QEvent.Type.TouchBegin)',
                      'QTouchEvent(QEvent.Type.TouchEnd)'),
      'QGraphicsSceneContextMenuEvent': (
          'QGraphicsSceneContextMenuEvent('
          'QEvent.Type.GraphicsSceneContextMenu)',),
      'QGraphicsSceneWheelEvent': (
          'QGraphicsSceneWheelEvent(QEvent.Type.GraphicsSceneWheel)',),
      'QGraphicsSceneHelpEvent': (
          'QGraphicsSceneHelpEvent(QEvent.Type.GraphicsSceneHelp)',),
      'QGraphicsSceneResizeEvent': ('QGraphicsSceneResizeEvent()',),
      'QGraphicsSceneMoveEvent': ('QGraphicsSceneMoveEvent()',),
      'QCursor': ('QCursor(Qt.CursorShape.CrossCursor)',
                  'QCursor(Qt.CursorShape.WaitCursor)'),
      'QFileInfo': ("QFileInfo('a/b.txt')", "QFileInfo('c.tar.gz')"),
      'QDir': ("QDir('a/b')", "QDir('c')"),
      'QPicture': ('QPicture()',),
      'QRawFont': ('QRawFont()',),
      'QPalette': ('QPalette(QColor(12, 34, 56))',
                   'QPalette(QColor(200, 100, 50))'),
      'QColorSpace': (
          'QColorSpace(QColorSpace.NamedColorSpace.SRgb)',
          'QColorSpace(QColorSpace.NamedColorSpace.DisplayP3)'),
      'QPainterPath': ('QPainterPath(QPointF(1.5, -2.0))',
                       'QPainterPath(QPointF(4.0, 0.5))'),
      'QLinearGradient': (
          'QLinearGradient(QPointF(1.5, -2.0), QPointF(40.0, 30.5))',
          'QLinearGradient(QPointF(0.0, 0.0), QPointF(9.0, 1.0))'),
      'QOperatingSystemVersion': (
          'QOperatingSystemVersion('
          'QOperatingSystemVersion.OSType.MacOS, 14, 2, 1)',
          'QOperatingSystemVersion('
          'QOperatingSystemVersion.OSType.Windows, 10, 0, 19041)'),
  }

  #  Private Variables
  __class_scope__ = None  # type: Optional[str]
  __found_members__ = None  # type: Optional[Dict[str, Any]]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getValueClasses(self) -> Tuple[str, ...]:
    """Gives the names of the classes of Qt whose objects are values."""
    return (*self.__value_texts__, *self.__text_classes__,
            *(each for each in self.__letter_types__ if each[0] == 'Q'))

  def isValueClass(self, name: str) -> bool:
    """Says whether objects of a class of Qt are written as values."""
    return name in self.getValueClasses()

  def isHandedByAddress(self, name: str) -> bool:
    """Says whether the address of one value of a type is what a function
    taking an address of it reads: not for letters and numbers, where Qt
    reads a row of them."""
    return name in self.__value_texts__ or name in (
        'QByteArray', 'QPalette', 'QRegularExpressionMatch') or (
        name in self.__object_texts__ and (
            name.endswith('Event') or name.startswith('QStyleOption')))

  def isWrittenInto(self, name: str) -> bool:
    """Says whether an object of a type is handed over where a function takes
    one to write into, as 'QPalette &': a class of Qt, no number and no
    text, for which Python has another way."""
    return self.isHandedByAddress(name) or name in self.__object_texts__

  def findObjects(self, qtClass: str) -> Samples:
    """Gives the objects of a class of Qt the calls are made on: its
    values, one of a class of text among them, which is a 'str' everywhere
    else."""
    if qtClass in ('QString', 'QStringView', 'QAnyStringView'):
      return (*(('%s(%s)' % (qtClass, python), cpp)
                for python, cpp in self.findSamples(qtClass)),)
    return self.findSamples(qtClass)

  def findSamples(self, written: str, hint: str = '') -> Samples:
    """
    Gives the values handed over for a type of C++, or an empty tuple.

    Parameters
    ----------

    written : str
      The type, as the declaration writes it.

    hint : str
      The hint of the argument in Python: an enumerating class is found by
      it, also where C++ takes its number as an 'int'.
    """
    plain = written if written == 'const char *' else self.findPlain(written)
    if plain == 'bool':
      return (('True', 'true'), ('False', 'false'))
    members = self._findMembers(plain, hint)
    if members:
      return members
    if plain in self.__whole_numbers__:
      return self._alike('2', '3', '5', '7')
    if plain in self.__fraction_numbers__:
      return self._alike('1.5', '0.25', '3.0', '-2.5')
    if plain in self.__text_types__:
      shape = self.__text_classes__.get(plain, '%s')
      return (*((shape % text, self.__text_types__[plain] % text[1:-1])
                for text in self.__texts__),)
    if plain in self.__letter_types__:
      python, cpp = self.__letter_types__[plain]
      return (*((python % letter, cpp % letter) for letter in 'lb='),)
    for texts in (self.__value_texts__, self.__object_texts__):
      if plain in texts:
        return self._alike(*texts[plain])
    return ()

  def _findMembers(self, plain: str, hint: str) -> Samples:
    """Gives two members of the enumerating class a hint names, each with its
    number as C++ makes one of it."""
    text, kind = (self.__found_members__ or {}).get(hint, (None, None))
    if kind is None:
      return ()
    typeName = plain if '::' in plain or plain in self.__whole_numbers__ \
        else '%s::%s' % (self.__class_scope__, plain)
    #  One that says how many there are, as 'NImageFormats', is none of them.
    members = [each for each in kind if each.value and not re.match(
        r'N(um)?[A-Z][a-z]\w*s$|Last[A-Z]|\w+sCount$', each.name)]
    if not members:
      #  As Qt::TimerId, whose numbers Qt gives out as the program runs.
      return (*(('%s(%d)' % (text, number), '%s(%d)' % (typeName, number))
                for number in (3, 5)),)
    #  The first and the last, and two between them where there are more.
    chosen = (*dict.fromkeys((
        members[0], members[-1], members[len(members) // 2],
        members[len(members) // 3])),)
    return (*(('%s.%s' % (text, each.name),
               #  One past the largest 'int' is none of C++'s own numbers.
               ('%s(%d)' if each.value < 1 << 31 else '%s(int(%du))') % (
                   typeName, each.value)) for each in chosen),)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setClassScope(self, qtClass: str, members: Dict[str, Any]) -> None:
    """
    Takes the class the types are read in.

    Parameters
    ----------

    qtClass : str
      The name of the class in C++: a type its header writes with no '::' may
      be one written inside of it.

    members : Dict[str, Any]
      The enumerating classes the hints of the class file name, by the hint:
      how a program writes the class, and the class.
    """
    self.__class_scope__, self.__found_members__ = qtClass, members
