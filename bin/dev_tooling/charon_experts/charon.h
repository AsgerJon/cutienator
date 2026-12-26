//  How a twin of Charon says what Qt answers: each answer as Python writes
//  it, 'QPointF(3.0, 0.0)', one a line, behind the number of its step and
//  the word for what it is.
//  Apache-2.0 license
//  Copyright (c) 2026 Asger Jon Vistisen
#pragma once

#include <QtCore/QtCore>
#ifdef CHARON_QTGUI
#include <QtGui/QtGui>
#endif
#ifdef CHARON_QTWIDGETS
#include <QtWidgets/QtWidgets>
#endif
//  Two parts whose values others give too.
#ifdef CHARON_QTNETWORK
#include <QtNetwork/qhostaddress.h>
#endif
#ifdef CHARON_QTPOSITIONING
#include <QtPositioning/qgeocoordinate.h>
#endif
#ifdef CHARON_QTBLUETOOTH
#include <QtBluetooth/qbluetoothaddress.h>
#include <QtBluetooth/qbluetoothuuid.h>
#endif
//  The header of the part the class is of, as <QtCharts/QtCharts>.
#ifdef CHARON_PART
#include CHARON_PART
#endif

#include <sys/prctl.h>
#include <sys/syscall.h>
#include <sys/time.h>
#include <sys/wait.h>
#include <time.h>
#include <unistd.h>

#include <algorithm>
#include <charconv>
#include <chrono>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <functional>
#include <map>
#include <string>
#include <type_traits>
#include <utility>
#include <vector>

//  The clock of the program, which Qt asks too: the second place a twin runs
//  in is 400 days later. An answer that holds the day, the month or the year
//  is another one there, and is left out: a test of it would fail tomorrow.
extern "C" int clock_gettime(clockid_t clock, timespec *time) noexcept {
  static const bool isLater = getenv("CHARON_LATER") != nullptr;
  const int out = int(syscall(SYS_clock_gettime, clock, time));
  if (!out && isLater &&
      (clock == CLOCK_REALTIME || clock == CLOCK_REALTIME_COARSE))
    time->tv_sec += 400 * 24 * 60 * 60;
  return out;
}

extern "C" time_t time(time_t *given) noexcept {
  timespec now;
  clock_gettime(CLOCK_REALTIME, &now);
  if (given) *given = now.tv_sec;
  return now.tv_sec;
}

namespace charon {

//  One for each type an answer may be of, and of that very type: nothing is
//  converted on the way.
template <typename T, typename = void> struct Say;

//  What Charon cannot write.
inline const char *const unknown = "?";

//  Whether there is one for a type, and for each type inside of it: a type
//  with none is said to be unknown as the twin runs, so that one of them
//  does not keep the twin from being compiled.
template <typename T, typename = void> struct HasWords : std::false_type {};
template <typename T> struct HasWords<T, std::void_t<decltype(sizeof(Say<T>))>> : std::true_type {};
template <typename T> struct Sayable : HasWords<T> {};
//  Of a list with items there are no words for the number of them is said.
template <typename T> struct Sayable<QList<T>> : std::true_type {};
template <typename T> struct Sayable<std::optional<T>> : Sayable<T> {};
template <typename K, typename T> struct Sayable<QMap<K, T>> : std::conjunction<Sayable<K>, Sayable<T>> {};
template <typename K, typename T> struct Sayable<QHash<K, T>> : std::conjunction<Sayable<K>, Sayable<T>> {};
template <typename A, typename B> struct Sayable<std::pair<A, B>> : std::conjunction<Sayable<A>, Sayable<B>> {};

template <typename T> std::string say(const T &value) {
  if constexpr (Sayable<T>::value)
    return Say<T>::text(value);
  else
    return unknown;
}

//  What a stream of Qt holds after an object was written into it.
template <typename T> QByteArray written(const T &value) {
  QByteArray out;
  QDataStream stream(&out, QIODevice::WriteOnly);
  stream << value;
  return out;
}
template <typename T> QString debugged(const T &value) {
  QByteArray out;
  { QDebug debug(&out); debug << value; }
  return QString::fromUtf8(out);
}

inline std::string joined(const char *name, std::initializer_list<std::string> parts) {
  std::string out = std::string(name) + "(";
  bool first = true;
  for (const std::string &part : parts) {
    if (part == unknown)
      return unknown;
    out += (first ? "" : ", ") + part;
    first = false;
  }
  return out + ")";
}

//  The shortest text that reads back as the very number, as 'repr' gives.
inline std::string fraction(double value) {
  if (std::isnan(value) || std::isinf(value))
    return std::string("float(\"") + (std::isnan(value) ? "nan" : value < 0 ? "-inf" : "inf") + "\")";
  char room[64];
  const auto end = std::to_chars(room, room + sizeof room, value).ptr;
  std::string out(room, end);
  return out.find_first_of(".e") == std::string::npos ? out + ".0" : out;
}

inline std::string letters(const QString &value) {
  std::string out = "\"";
  for (const QChar letter : value) {
    char room[8];
    std::snprintf(room, sizeof room, "\\u%04x", letter.unicode());
    const bool plain = letter.unicode() >= 32 && letter.unicode() < 127 && letter != u'"' && letter != u'\\';
    out += plain ? std::string(1, char(letter.unicode())) : std::string(room);
  }
  return out + "\"";
}

inline std::string bytes(const QByteArray &value) {
  std::string out = "b\"";
  for (const char letter : value) {
    char room[8];
    std::snprintf(room, sizeof room, "\\x%02x", uchar(letter));
    const bool plain = letter >= 32 && letter < 127 && letter != '"' && letter != '\\';
    out += plain ? std::string(1, letter) : std::string(room);
  }
  return out + "\"";
}

template <typename Row> std::string listed(const Row &row) {
  std::string out = "[";
  for (const auto &one : row) {
    const std::string said = say(one);
    if (said == unknown)
      return unknown;
    out += (out.size() > 1 ? ", " : "") + said;
  }
  return out + "]";
}

template <typename Map> std::string mapped(const Map &map) {
  std::vector<std::string> parts;
  for (auto at = map.cbegin(); at != map.cend(); ++at) {
    const std::string value = say(at.value());
    if (value == unknown)
      return unknown;
    //  Bytes are the key of a dictionary in Python, a QByteArray is none.
    if constexpr (std::is_same_v<std::decay_t<decltype(at.key())>, QByteArray>)
      parts.push_back(bytes(at.key()) + ": " + value);
    else
      parts.push_back(say(at.key()) + ": " + value);
  }
  std::sort(parts.begin(), parts.end());
  std::string out = "{";
  for (const std::string &part : parts)
    out += (out.size() > 1 ? ", " : "") + part;
  return out + "}";
}

template <> struct Say<bool> { static std::string text(bool v) { return v ? "True" : "False"; } };
template <> struct Say<char> { static std::string text(char v) { return letters(QString(QLatin1Char(v))); } };
template <typename T> struct Say<T, std::enable_if_t<std::is_integral_v<T> && !std::is_same_v<T, bool> && !std::is_same_v<T, char>>> {
  static std::string text(T v) {
    if constexpr (sizeof(T) > 8)
      return whole(v);
    return std::is_signed_v<T> ? std::to_string(qlonglong(v)) : std::to_string(qulonglong(v));
  }
  //  A number of 128 bits, which 'to_string' has no form for.
  static std::string whole(T v) {
    std::string out;
    const bool below = v < 0;
    do {
      const int digit = int(v % 10);
      out.insert(out.begin(), char('0' + (below ? -digit : digit)));
      v /= 10;
    } while (v);
    return below ? "-" + out : out;
  }
};
template <typename T> struct Say<T, std::enable_if_t<std::is_floating_point_v<T>>> { static std::string text(T v) { return fraction(double(v)); } };
template <typename T> struct Say<T, std::enable_if_t<std::is_enum_v<T>>> { static std::string text(T v) { return "member:" + std::to_string(qlonglong(v)); } };
template <typename T> struct Say<QFlags<T>> { static std::string text(const QFlags<T> &v) { return "member:" + std::to_string(qlonglong(v.toInt())); } };
template <typename T> struct Say<QList<T>> {
  static std::string text(const QList<T> &v) {
    if constexpr (Sayable<T>::value)
      return listed(v);
    else
      return "counted:" + std::to_string(v.size());
  }
};
template <typename R, typename P> struct Say<std::chrono::duration<R, P>> {
  static std::string text(const std::chrono::duration<R, P> &v) { return "time:" + say(v.count()); }
};
template <typename K, typename T> struct Say<QMap<K, T>> { static std::string text(const QMap<K, T> &v) { return mapped(v); } };
template <typename K, typename T> struct Say<QHash<K, T>> { static std::string text(const QHash<K, T> &v) { return mapped(v); } };
template <typename A, typename B> struct Say<std::pair<A, B>> { static std::string text(const std::pair<A, B> &v) { return joined("", {say(v.first), say(v.second)}); } };
template <typename T> struct Say<std::optional<T>> { static std::string text(const std::optional<T> &v) { return v ? say(*v) : "None"; } };

#define CHARON_SAY(Type, Given) \
  template <> struct Say<Type> { static std::string text(const Type &v) { return Given; } };

//  Text: a str in Python, whatever class of text Qt gives.
CHARON_SAY(QString, letters(v))
CHARON_SAY(QStringView, letters(v.toString()))
CHARON_SAY(QAnyStringView, letters(v.toString()))
template <> struct Say<const char *> { static std::string text(const char *v) { return v ? "chars" + bytes(QByteArray(v)) : "None"; } };
CHARON_SAY(QLatin1StringView, joined("QLatin1String", {letters(QString(v))}))
CHARON_SAY(QByteArray, joined("QByteArray", {bytes(v)}))
CHARON_SAY(QByteArrayView, joined("QByteArrayView", {bytes(v.toByteArray())}))
CHARON_SAY(QChar, v.isNull() ? "QChar()" : joined("QChar", {letters(QString(v))}))
CHARON_SAY(QLatin1Char, joined("QLatin1Char", {letters(QString(v))}))
CHARON_SAY(qfloat16, joined("qfloat16", {fraction(double(v))}))
template <> struct Say<QStringList> { static std::string text(const QStringList &v) { return joined("QStringList", {listed(v)}); } };

CHARON_SAY(QPoint, joined("QPoint", {say(v.x()), say(v.y())}))
CHARON_SAY(QPointF, joined("QPointF", {say(v.x()), say(v.y())}))
CHARON_SAY(QSize, joined("QSize", {say(v.width()), say(v.height())}))
CHARON_SAY(QSizeF, joined("QSizeF", {say(v.width()), say(v.height())}))
CHARON_SAY(QRect, joined("QRect", {say(v.x()), say(v.y()), say(v.width()), say(v.height())}))
CHARON_SAY(QRectF, joined("QRectF", {say(v.x()), say(v.y()), say(v.width()), say(v.height())}))
CHARON_SAY(QLine, joined("QLine", {say(v.x1()), say(v.y1()), say(v.x2()), say(v.y2())}))
CHARON_SAY(QLineF, joined("QLineF", {say(v.x1()), say(v.y1()), say(v.x2()), say(v.y2())}))
CHARON_SAY(QMargins, joined("QMargins", {say(v.left()), say(v.top()), say(v.right()), say(v.bottom())}))
CHARON_SAY(QMarginsF, joined("QMarginsF", {say(v.left()), say(v.top()), say(v.right()), say(v.bottom())}))
CHARON_SAY(QDate, v.isValid() ? joined("QDate", {say(v.year()), say(v.month()), say(v.day())}) : "QDate()")
CHARON_SAY(QTime, v.isValid() ? joined("QTime", {say(v.hour()), say(v.minute()), say(v.second()), say(v.msec())}) : "QTime()")

inline std::string zone(const QTimeZone &v) {
  switch (v.timeSpec()) {
  case Qt::UTC: return "QTimeZone(QTimeZone.Initialization.UTC)";
  case Qt::LocalTime: return "QTimeZone(QTimeZone.Initialization.LocalTime)";
  case Qt::OffsetFromUTC: return joined("QTimeZone.fromSecondsAheadOfUtc", {say(v.fixedSecondsAheadOfUtc())});
  case Qt::TimeZone: return v.isValid() && QTimeZone(v.id()) == v ? joined("QTimeZone", {joined("QByteArray", {bytes(v.id())})}) : v == QTimeZone() ? "QTimeZone()" : unknown;
  }
  return unknown;
}
CHARON_SAY(QTimeZone, zone(v))
CHARON_SAY(QDateTime, v.isValid() ? joined("QDateTime", {say(v.date()), say(v.time()), zone(v.timeRepresentation())}) : "QDateTime()")

//  One put together of parts may have no text that reads back as it.
CHARON_SAY(QUrl, v.isEmpty() ? "QUrl()" : !v.isValid() || QUrl(v.toString(QUrl::FullyEncoded)) != v ? unknown : joined("QUrl", {letters(v.toString(QUrl::FullyEncoded))}))
CHARON_SAY(QUuid, v.isNull() ? "QUuid()" : joined("QUuid", {letters(v.toString())}))
inline std::string version(const QVersionNumber &v) { return joined("QVersionNumber", {listed(v.segments())}); }
CHARON_SAY(QVersionNumber, v.isNull() ? "QVersionNumber()" : version(v))
CHARON_SAY(QLocale, v.numberOptions() != QLocale(v.name()).numberOptions() ? unknown : joined("QLocale", {letters(v.name())}))
CHARON_SAY(QMetaType, !v.isValid() ? "QMetaType()" : !(QMetaType::fromName(v.name()) == v) ? unknown : joined("QMetaType.fromName", {bytes(v.name())}))
CHARON_SAY(QRegularExpression, joined("QRegularExpression", {letters(v.pattern()), "QRegularExpression.PatternOption(" + std::to_string(v.patternOptions().toInt()) + ")"}))
CHARON_SAY(QMimeType, v.isValid() ? joined("QMimeDatabase().mimeTypeForName", {letters(v.name())}) : "QMimeType()")
CHARON_SAY(QBitArray, v.isEmpty() ? "QBitArray()" : joined("QBitArray.fromBits", {bytes(QByteArray(v.bits(), (v.size() + 7) / 8)), say(v.size())}))
//  A place in a model has words only where it is the empty one: an invalid
//  one may hold a column still.
CHARON_SAY(QModelIndex, v == QModelIndex() ? "QModelIndex()" : unknown)
CHARON_SAY(QEasingCurve, !(QEasingCurve(v.type()) == v) || v.type() >= QEasingCurve::BezierSpline ? unknown : joined("QEasingCurve", {"QEasingCurve.Type(" + std::to_string(int(v.type())) + ")"}))
CHARON_SAY(QUrlQuery, v.isEmpty() ? "QUrlQuery()" : !(QUrlQuery(v.toString(QUrl::FullyEncoded)) == v) ? unknown : joined("QUrlQuery", {letters(v.toString(QUrl::FullyEncoded))}))
#ifdef CHARON_QTNETWORK
CHARON_SAY(QHostAddress, v.isNull() ? "QHostAddress()" : !(QHostAddress(v.toString()) == v) ? unknown : joined("QHostAddress", {letters(v.toString())}))
#endif
#ifdef CHARON_QTPOSITIONING
CHARON_SAY(QGeoCoordinate, !v.isValid() ? "QGeoCoordinate()" : std::isnan(v.altitude()) ? joined("QGeoCoordinate", {fraction(v.latitude()), fraction(v.longitude())})
                                                                : joined("QGeoCoordinate", {fraction(v.latitude()), fraction(v.longitude()), fraction(v.altitude())}))
#endif
#ifdef CHARON_QTBLUETOOTH
CHARON_SAY(QBluetoothAddress, v.isNull() ? "QBluetoothAddress()" : joined("QBluetoothAddress", {letters(v.toString())}))
CHARON_SAY(QBluetoothUuid, v.isNull() ? "QBluetoothUuid()" : joined("QBluetoothUuid", {joined("QUuid", {letters(v.toString())})}))
#endif
CHARON_SAY(QKeyCombination, joined("QKeyCombination.fromCombined", {std::to_string(v.toCombined())}))

inline std::string json(const QJsonValue &v) {
  switch (v.type()) {
  case QJsonValue::Null: return "QJsonValue()";
  case QJsonValue::Undefined: return "QJsonValue(QJsonValue.Type.Undefined)";
  case QJsonValue::Bool: return joined("QJsonValue", {say(v.toBool())});
  case QJsonValue::String: return joined("QJsonValue", {letters(v.toString())});
  case QJsonValue::Double: return joined("QJsonValue", {fraction(v.toDouble())});
  case QJsonValue::Array: return joined("QJsonDocument.fromJson", {bytes(QJsonDocument(v.toArray()).toJson(QJsonDocument::Compact))}) + "[\"array\"]";
  case QJsonValue::Object: return unknown;
  }
  return unknown;
}
CHARON_SAY(QJsonValue, v.isArray() ? unknown : json(v))
CHARON_SAY(QJsonArray, joined("QJsonDocument.fromJson", {bytes(QJsonDocument(v).toJson(QJsonDocument::Compact))}) + ".array()")
CHARON_SAY(QJsonObject, joined("QJsonDocument.fromJson", {bytes(QJsonDocument(v).toJson(QJsonDocument::Compact))}) + ".object()")
CHARON_SAY(QJsonDocument, joined("QJsonDocument.fromJson", {bytes(v.toJson(QJsonDocument::Compact))}))
inline std::string cbor(const QCborValue &v) { return joined("QCborValue.fromCbor", {joined("QByteArray", {bytes(v.toCbor())})}); }
CHARON_SAY(QCborValue, cbor(v))
CHARON_SAY(QCborArray, cbor(v.toCborValue()) + ".toArray()")
CHARON_SAY(QCborMap, cbor(v.toCborValue()) + ".toMap()")

inline std::string variant(const QVariant &v) {
  if (!v.isValid())
    return "QVariant()";
  switch (v.typeId()) {
  case QMetaType::Bool: return joined("QVariant", {say(v.toBool())});
  case QMetaType::Int: case QMetaType::LongLong: return joined("QVariant", {say(v.toLongLong())});
  case QMetaType::UInt: case QMetaType::ULongLong: return joined("QVariant", {say(v.toULongLong())});
  case QMetaType::Double: return joined("QVariant", {say(v.toDouble())});
  case QMetaType::QString: return joined("QVariant", {letters(v.toString())});
  case QMetaType::QByteArray: return joined("QVariant", {say(v.toByteArray())});
  case QMetaType::QStringList: return joined("QVariant", {say(v.toStringList())});
  case QMetaType::QDate: return joined("QVariant", {say(v.toDate())});
  case QMetaType::QTime: return joined("QVariant", {say(v.toTime())});
  case QMetaType::QDateTime: return joined("QVariant", {say(v.toDateTime())});
  case QMetaType::QUrl: return joined("QVariant", {say(v.toUrl())});
  case QMetaType::QPoint: return joined("QVariant", {say(v.toPoint())});
  case QMetaType::QPointF: return joined("QVariant", {say(v.toPointF())});
  case QMetaType::QSize: return joined("QVariant", {say(v.toSize())});
  case QMetaType::QSizeF: return joined("QVariant", {say(v.toSizeF())});
  case QMetaType::QRect: return joined("QVariant", {say(v.toRect())});
  case QMetaType::QRectF: return joined("QVariant", {say(v.toRectF())});
  }
  return unknown;
}
template <> struct Say<QVariant> { static std::string text(const QVariant &v) { return variant(v); } };

#ifdef CHARON_QTGUI
//  The shortest text of a number of the smaller kind: vectors hold those.
inline std::string small(float value) {
  if (std::isnan(value) || std::isinf(value))
    return fraction(double(value));
  char room[64];
  std::string out(room, std::to_chars(room, room + sizeof room, value).ptr);
  return out.find_first_of(".e") == std::string::npos ? out + ".0" : out;
}

inline std::string color(const QColor &v) {
  const auto whole = [](const char *name, int a, int b, int c, int d) {
    return joined(name, {std::to_string(a), std::to_string(b), std::to_string(c), std::to_string(d)});
  };
  switch (v.spec()) {
  case QColor::Invalid: return "QColor()";
  case QColor::Rgb: {
    const QRgba64 deep = v.rgba64();
    const bool plain = QColor(v.red(), v.green(), v.blue(), v.alpha()) == v;
    return plain ? whole("QColor", v.red(), v.green(), v.blue(), v.alpha())
        : !(QColor::fromRgba64(deep) == v) ? unknown
                 : whole("QColor.fromRgba64", deep.red(), deep.green(), deep.blue(), deep.alpha());
  }
  case QColor::Hsv: return QColor::fromHsv(v.hsvHue(), v.hsvSaturation(), v.value(), v.alpha()) == v
      ? whole("QColor.fromHsv", v.hsvHue(), v.hsvSaturation(), v.value(), v.alpha()) : unknown;
  case QColor::Hsl: return QColor::fromHsl(v.hslHue(), v.hslSaturation(), v.lightness(), v.alpha()) == v
      ? whole("QColor.fromHsl", v.hslHue(), v.hslSaturation(), v.lightness(), v.alpha()) : unknown;
  default: return unknown;
  }
}
CHARON_SAY(QColor, color(v))
inline std::string brush(const QBrush &v) {
  if (v.gradient() || v.style() == Qt::TexturePattern || !v.transform().isIdentity())
    return unknown;
  return joined("QBrush", {color(v.color()), "Qt.BrushStyle(" + std::to_string(int(v.style())) + ")"});
}
CHARON_SAY(QBrush, brush(v))
inline std::string pen(const QPen &v) {
  const QPen plain(v.brush(), v.widthF(), v.style(), v.capStyle(), v.joinStyle());
  if (!(plain == v))
    return unknown;
  return joined("QPen", {brush(v.brush()), fraction(v.widthF()), "Qt.PenStyle(" + std::to_string(int(v.style())) + ")",
                         "Qt.PenCapStyle(" + std::to_string(int(v.capStyle())) + ")",
                         "Qt.PenJoinStyle(" + std::to_string(int(v.joinStyle())) + ")"});
}
CHARON_SAY(QPen, pen(v))
//  A font Charon handed over: that of the machine is another one on each.
inline std::string font(const QFont &v) {
  if (v.family() != "Hello World" && v.family() != "abcdefgh")
    return unknown;
  if (!(QFont(v.family(), v.pointSize(), v.weight(), v.italic()) == v))
    return unknown;
  return joined("QFont", {letters(v.family()), say(v.pointSize()), std::to_string(int(v.weight())), say(v.italic())});
}
CHARON_SAY(QFont, font(v))
CHARON_SAY(QPageSize, !v.isValid() ? "QPageSize()" : v.id() == QPageSize::Custom || !(QPageSize(v.id()) == v) ? unknown : joined("QPageSize", {"QPageSize.PageSizeId(" + std::to_string(int(v.id())) + ")"}))
CHARON_SAY(QVector2D, joined("QVector2D", {small(v.x()), small(v.y())}))
CHARON_SAY(QVector3D, joined("QVector3D", {small(v.x()), small(v.y()), small(v.z())}))
CHARON_SAY(QVector4D, joined("QVector4D", {small(v.x()), small(v.y()), small(v.z()), small(v.w())}))
CHARON_SAY(QQuaternion, joined("QQuaternion", {small(v.scalar()), small(v.x()), small(v.y()), small(v.z())}))
CHARON_SAY(QMatrix4x4, joined("QMatrix4x4", {
    small(v(0, 0)), small(v(0, 1)), small(v(0, 2)), small(v(0, 3)), small(v(1, 0)), small(v(1, 1)), small(v(1, 2)), small(v(1, 3)),
    small(v(2, 0)), small(v(2, 1)), small(v(2, 2)), small(v(2, 3)), small(v(3, 0)), small(v(3, 1)), small(v(3, 2)), small(v(3, 3))}))
CHARON_SAY(QTransform, joined("QTransform", {
    say(v.m11()), say(v.m12()), say(v.m13()), say(v.m21()), say(v.m22()), say(v.m23()), say(v.m31()), say(v.m32()), say(v.m33())}))
CHARON_SAY(QPolygon, joined("QPolygon", {listed(v)}))
CHARON_SAY(QPolygonF, joined("QPolygonF", {listed(v)}))
CHARON_SAY(QRegion, v.isEmpty() ? "QRegion()" : v.rectCount() == 1 ? joined("QRegion", {say(v.boundingRect())}) : unknown)
CHARON_SAY(QKeySequence, v.isEmpty() ? "QKeySequence()" : !(QKeySequence(v.toString(QKeySequence::PortableText)) == v) ? unknown : joined("QKeySequence", {letters(v.toString(QKeySequence::PortableText))}))
//  A small picture, by the letters of the format PPM: only where the picture
//  read from them is the same one.
inline std::string picture(const QImage &v) {
  if (v.isNull())
    return "QImage()";
  if (v.width() * v.height() > 64)
    return unknown;
  QByteArray out = "P3 " + QByteArray::number(v.width()) + ' ' + QByteArray::number(v.height()) + " 255 ";
  for (int y = 0; y < v.height(); ++y) {
    for (int x = 0; x < v.width(); ++x) {
      const QColor each = v.pixelColor(x, y);
      for (const int part : {each.red(), each.green(), each.blue()})
        out += QByteArray::number(part) + ' ';
    }
  }
  return QImage::fromData(out) == v ? "QImage.fromData(" + say(out) + ")" : unknown;
}
CHARON_SAY(QImage, picture(v))
CHARON_SAY(QTextLength, joined("QTextLength", {"QTextLength.Type(" + std::to_string(int(v.type())) + ")", fraction(v.rawValue())}))
CHARON_SAY(QPageRanges, v == QPageRanges() ? "QPageRanges()" : v.isEmpty() ? unknown : joined("QPageRanges.fromString", {letters(v.toString())}))
CHARON_SAY(QRgba64, joined("QRgba64.fromRgba64", {say(v.red()), say(v.green()), say(v.blue()), say(v.alpha())}))
#endif

#ifdef CHARON_QTWIDGETS
inline std::string policy(const QSizePolicy &v) {
  if (!(QSizePolicy(v.horizontalPolicy(), v.verticalPolicy(), v.controlType()) == v))
    return unknown;
  return joined("QSizePolicy", {"QSizePolicy.Policy(" + std::to_string(int(v.horizontalPolicy())) + ")", "QSizePolicy.Policy(" + std::to_string(int(v.verticalPolicy())) + ")",
                                "QSizePolicy.ControlType(" + std::to_string(int(v.controlType())) + ")"});
}
CHARON_SAY(QSizePolicy, policy(v))
#endif

//  All that the answer of a comparison means: its size is another on each
//  machine.
inline int sign(qint64 number) { return (number > 0) - (number < 0); }

inline void put(int step, const char *what, const std::string &said) {
  std::printf("%d\t%s\t%s\n", step, what, said.c_str());
  std::fflush(stdout);
}

//  An address of an object: whether there is one, and of an object of a
//  class built on QObject the names of its class and of those it is built on.
template <typename T> std::string pointed(T *value) {
  if (!value)
    return "nothing";
  std::string out = "something";
  if constexpr (std::is_convertible_v<T *, const QObject *>) {
    const QObject *object = value;
    for (const QMetaObject *each = object->metaObject(); each; each = each->superClass())
      out += std::string(" ") + each->className();
  }
  return out;
}

template <typename T> constexpr bool isObjectAddress =
    std::is_pointer_v<T> && std::is_class_v<std::remove_cv_t<std::remove_pointer_t<T>>>;

//  Makes a call, and says what it gave where it gives anything, with the
//  numbers it wrote through an address behind it, as Python hands them back.
template <typename Call, typename... Numbers> void answer(int step, Call call, const Numbers &...numbers) {
  if constexpr (std::is_void_v<decltype(call())>) {
    call();
    if constexpr (sizeof...(numbers) == 0)
      put(step, "gives", "None");
    else if constexpr (sizeof...(numbers) == 1)
      put(step, "gives", (say(numbers) + ...));
    else
      put(step, "gives", joined("", {say(numbers)...}));
  } else if constexpr (isObjectAddress<std::decay_t<decltype(call())>>
                       && !Sayable<std::decay_t<decltype(call())>>::value && sizeof...(numbers) == 0) {
    put(step, "gives", pointed(call()));
  } else if constexpr (!Sayable<std::decay_t<decltype(call())>>::value) {
    call();
    put(step, "gives", unknown);
  } else {
    const std::string said = say(std::decay_t<decltype(call())>(call()));
    if constexpr (sizeof...(numbers) == 0)
      put(step, "gives", said);
    else
      put(step, "gives", joined("", {said, say(numbers)...}));
  }
}

//  Emits a signal, and says how often a function connected to it was called
//  and with what.
template <typename Object, typename Signal, typename Emit> void emits(int step, Object &object, Signal signal, Emit emitIt) {
  int times = 0;
  std::vector<std::string> got;
  const auto link = QObject::connect(&object, signal, &object, [&](const auto &...args) {
    ++times;
    got = {say(args)...};
  }, Qt::DirectConnection);
  emitIt();
  QObject::disconnect(link);
  put(step, "gives", times == 1 ? "emits" : unknown);
  for (size_t at = 0; at < got.size(); ++at)
    put(step, ("emits" + std::to_string(at)).c_str(), got[at]);
}

//  The second place a twin runs in has made some things before: a number Qt
//  gives out as the program runs, as the 'cacheKey' of a picture, is another
//  one there.
inline void makeSome() {
  //  Many a call ends the program: the system is to write no image of it.
  prctl(PR_SET_DUMPABLE, 0);
  if (!qEnvironmentVariableIsSet("CHARON_LATER"))
    return;
  for (int turn = 0; turn < 3; ++turn) {
    QObject object;
    QEvent::registerEventType();
#ifdef CHARON_QTGUI
    QImage image(2, 2, QImage::Format_RGB32);
    image.fill(turn);
    QIcon icon(QPixmap::fromImage(image));
    QPalette palette;
    palette.setColor(QPalette::Window, QColor(turn, 1, 2));
#endif
#ifdef CHARON_QTWIDGETS
    QWidget widget;
    widget.winId();
    widget.grabShortcut(QKeySequence("Ctrl+B"));
#endif
  }
}

//  What an object tells of itself: each function of it that takes nothing
//  and changes nothing, asked before the first call and after each one, and
//  what is another answer than before is said. A function that ends the
//  program on an object just made is asked in a program of its own first,
//  and left out from then on.
class Readings {
public:
  explicit Readings(const char *word, const char *kind = "") : word(word), kind(kind) {}
  template <typename Ask> void add(const char *name, Ask ask) {
    using Given = std::decay_t<decltype(ask())>;
    if constexpr (Sayable<Given>::value)
      all.push_back({name, [ask] { return say(Given(ask())); }, {}});
  }
  void begin() {
    //  Chosen once for each word: every test makes its objects in one way.
    static std::map<std::string, std::vector<std::string>> chosen;
    if (!chosen.count(word + kind))
      chosen[word + kind] = choose();
    std::vector<One> good;
    for (const std::string &name : chosen[word + kind]) {
      for (One &one : all) {
        if (name == one.name)
          good.push_back(one);
      }
    }
    all = std::move(good);
    const std::vector<std::string> now = readAll();
    for (size_t at = 0; at < now.size(); ++at)
      all[at].last = now[at];
    first = all;
  }
  //  For an object a constructor has just made: what it tells otherwise than
  //  the first one of the test did.
  void beginAs(const Readings &other) {
    std::vector<One> good;
    for (One &one : all) {
      for (const One &first : other.first) {
        if (!std::strcmp(one.name, first.name)) {
          one.last = first.last;
          good.push_back(one);
        }
      }
    }
    all = std::move(good);
  }
  //  For an object there is none to compare with: all that it tells.
  void tell(int step) {
    begin();
    for (const One &one : all) {
      if (one.last != unknown && one.last != ended)
        put(step, (word + "." + one.name).c_str(), one.last);
    }
  }
  void changed(int step) {
    const std::vector<std::string> now = readAll();
    std::vector<One> rest;
    for (size_t at = 0; at < now.size(); ++at) {
      if (now[at] != all[at].last && now[at] != unknown)
        put(step, (word + "." + all[at].name).c_str(), now[at]);
      all[at].last = now[at];
      if (now[at] != ended)
        rest.push_back(all[at]);
    }
    all = std::move(rest);
  }

private:
  struct One { const char *name; std::function<std::string()> ask; std::string last; };
  //  Runs something in a program of its own and takes what it says; false
  //  where it ends that program, or stands still.
  template <typename Work> static bool apart(Work work, std::string &said) {
    int ends[2];
    if (pipe(ends))
      return false;
    std::fflush(stdout);
    const pid_t child = fork();
    if (!child) {
      alarm(2);
      const std::string out = work();
      for (size_t done = 0; done < out.size();) {
        const ssize_t now = write(ends[1], out.data() + done, out.size() - done);
        if (now <= 0)
          _exit(1);
        done += size_t(now);
      }
      _exit(0);
    }
    close(ends[1]);
    said.clear();
    char room[4096];
    for (ssize_t now; (now = read(ends[0], room, sizeof room)) > 0;)
      said.append(room, size_t(now));
    close(ends[0]);
    int ended = 1;
    waitpid(child, &ended, 0);
    return !ended;
  }
  //  What every question says now: 'ended' where it ends the program, as
  //  'front' does of a text that has just been emptied. A copy of the
  //  program is asked, so that the object itself is never read: many a
  //  question changes what a later call answers.
  static constexpr const char *ended = "!ended";
  std::vector<std::string> readAll() {
    std::string said;
    std::vector<std::string> out;
    if (!apart([this] {
          std::string text;
          for (One &one : all)
            text += one.ask() + '\1';
          return text;
        }, said)) {
      for (One &one : all)
        out.push_back(apart([&] { return one.ask(); }, said) ? said : std::string(ended));
      return out;
    }
    for (size_t at = 0, end; (end = said.find('\1', at)) != std::string::npos; at = end + 1)
      out.push_back(said.substr(at, end - at));
    return out;
  }
  //  Says whether some questions, asked twice in a row after another one,
  //  all say what each says when nothing was asked before it.
  struct Fresh { One *one; std::string said; };
  static bool isCalm(const One *before, const std::vector<Fresh> &asked) {
    std::string said;
    return apart([&] {
      if (before)
        before->ask();
      for (int turn = 0; turn < 2; ++turn) {
        for (const Fresh &each : asked) {
          if (each.one->ask() != each.said)
            return std::string("other");
        }
      }
      return std::string();
    }, said) && said.empty();
  }
  //  The questions that end no program, and that change nothing any other
  //  one says: 'winId' of a widget makes its window, with a frame around it.
  std::vector<std::string> choose() {
    std::vector<Fresh> fine, calm;
    for (One &one : all) {
      std::string said, again;
      //  One that says something else each time, or the second time, is none.
      if (apart([&] { return one.ask(); }, said) && apart([&] { one.ask(); return one.ask(); }, again)
          && said == again)
        fine.push_back({&one, said});
    }
    if (isCalm(nullptr, fine)) {
      calm = fine;
    } else {
      for (const Fresh &each : fine) {
        std::vector<Fresh> more = calm;
        more.push_back(each);
        if (isCalm(nullptr, more)) {
          calm = more;
        } else if (isCalm(each.one, calm)) {
          //  It changes none of them, so one of them changes it.
          std::vector<Fresh> rest;
          for (const Fresh &other : calm) {
            if (isCalm(other.one, {each}))
              rest.push_back(other);
          }
          rest.push_back(each);
          calm = rest;
        }
      }
    }
    std::vector<std::string> names;
    for (const Fresh &each : calm)
      names.push_back(each.one->name);
    return names;
  }
  std::string word, kind;
  std::vector<One> all, first;
};

}  // namespace charon
