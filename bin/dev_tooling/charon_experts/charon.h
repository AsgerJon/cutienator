//  How a twin of Charon says what Qt answers: each answer as Python writes
//  it, 'QPointF(3.0, 0.0)', one a line, behind the number of its step and
//  the word for what it is.
//  Apache-2.0 license
//  Copyright (c) 2026 Asger Jon Vistisen
#pragma once

#include <QtCore/QtCore>

#include <sys/wait.h>
#include <unistd.h>

#include <algorithm>
#include <charconv>
#include <cmath>
#include <cstdio>
#include <cstring>
#include <functional>
#include <string>
#include <type_traits>
#include <utility>
#include <vector>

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
template <typename T> struct Sayable<QList<T>> : Sayable<T> {};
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
  static std::string text(T v) { return std::is_signed_v<T> ? std::to_string(qlonglong(v)) : std::to_string(qulonglong(v)); }
};
template <typename T> struct Say<T, std::enable_if_t<std::is_floating_point_v<T>>> { static std::string text(T v) { return fraction(double(v)); } };
template <typename T> struct Say<T, std::enable_if_t<std::is_enum_v<T>>> { static std::string text(T v) { return "member:" + std::to_string(qlonglong(v)); } };
template <typename T> struct Say<QFlags<T>> { static std::string text(const QFlags<T> &v) { return "member:" + std::to_string(qlonglong(v.toInt())); } };
template <typename T> struct Say<QList<T>> { static std::string text(const QList<T> &v) { return listed(v); } };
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

CHARON_SAY(QUrl, v.isEmpty() ? "QUrl()" : !v.isValid() ? unknown : joined("QUrl", {letters(v.toString(QUrl::FullyEncoded))}))
CHARON_SAY(QUuid, v.isNull() ? "QUuid()" : joined("QUuid", {letters(v.toString())}))
inline std::string version(const QVersionNumber &v) { return joined("QVersionNumber", {listed(v.segments())}); }
CHARON_SAY(QVersionNumber, v.isNull() ? "QVersionNumber()" : version(v))
CHARON_SAY(QLocale, v.numberOptions() != QLocale(v.name()).numberOptions() ? unknown : joined("QLocale", {letters(v.name())}))
CHARON_SAY(QMetaType, v.isValid() ? joined("QMetaType.fromName", {bytes(v.name())}) : "QMetaType()")
CHARON_SAY(QRegularExpression, joined("QRegularExpression", {letters(v.pattern()), "QRegularExpression.PatternOption(" + std::to_string(v.patternOptions().toInt()) + ")"}))
CHARON_SAY(QMimeType, v.isValid() ? joined("QMimeDatabase().mimeTypeForName", {letters(v.name())}) : "QMimeType()")
CHARON_SAY(QBitArray, v.isEmpty() ? "QBitArray()" : joined("QBitArray.fromBits", {bytes(QByteArray(v.bits(), (v.size() + 7) / 8)), say(v.size())}))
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

//  All that the answer of a comparison means: its size is another on each
//  machine.
inline int sign(qint64 number) { return (number > 0) - (number < 0); }

inline void put(int step, const char *what, const std::string &said) {
  std::printf("%d\t%s\t%s\n", step, what, said.c_str());
  std::fflush(stdout);
}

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

//  What an object tells of itself: each function of it that takes nothing
//  and changes nothing, asked before the first call and after each one, and
//  what is another answer than before is said. A function that ends the
//  program on an object just made is asked in a program of its own first,
//  and left out from then on.
class Readings {
public:
  template <typename Ask> void add(const char *name, Ask ask) {
    using Given = std::decay_t<decltype(ask())>;
    if constexpr (Sayable<Given>::value)
      all.push_back({name, [ask] { return say(Given(ask())); }, {}});
  }
  void begin() {
    std::fflush(stdout);
    std::vector<One> good;
    for (One &one : all) {
      const pid_t child = fork();
      if (!child) {
        alarm(2);
        one.ask();
        _exit(0);
      }
      int ended = 1;
      waitpid(child, &ended, 0);
      if (ended)
        continue;
      one.last = one.ask();
      good.push_back(one);
    }
    all = std::move(good);
    first = all;
  }
  //  For an object a constructor has just made: what it tells otherwise than
  //  the first one of the test did.
  void beginAs(const Readings &other) {
    std::vector<One> good;
    for (One &one : all) {
      const std::string own = std::strchr(one.name, '.');
      for (const One &first : other.first) {
        if (own == std::strchr(first.name, '.')) {
          one.last = first.last;
          good.push_back(one);
        }
      }
    }
    all = std::move(good);
  }
  void changed(int step) {
    for (One &one : all) {
      const std::string now = one.ask();
      if (now != one.last && now != unknown)
        put(step, one.name, now);
      one.last = now;
    }
  }

private:
  struct One { const char *name; std::function<std::string()> ask; std::string last; };
  std::vector<One> all, first;
};

}  // namespace charon
