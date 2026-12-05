//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qjsonparser_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/6.12.0/QtCore/private/qjsonparser_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qcborvalue.h>
#include <QtCore/QUtf8StringView>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef QT_BOOTSTRAPPED
#include <QtCore/qcoreapplication.h>
#endif
#include <QtCore/qdebug.h>
#include <QtCore/private/qjsonparser_p.h>
#include <QtCore/private/qjson_p.h>
#include <QtCore/private/qstringconverter_p.h>
#include <QtCore/private/qcborvalue_p.h>
#include <QtCore/private/qnumeric_p.h>
#include <QtCore/private/qtools_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/corelib/serialization/qjsonparser.cpp, line 17, as local:qjsonparser.cpp:nestingLimit
static const int nestingLimit = 1024;

//  from src/corelib/serialization/qjsonparser.cpp, line 159, as local:qjsonparser.cpp:StashedContainer
class StashedContainer
{
    Q_DISABLE_COPY_MOVE(StashedContainer)
public:
    StashedContainer(QExplicitlySharedDataPointer<QCborContainerPrivate> *container,
                     QCborValue::Type type)
        : type(type), stashed(std::move(*container))
    {
    }

    QCborValue intoValue(QExplicitlySharedDataPointer<QCborContainerPrivate> *parent)
    {
        std::swap(stashed, *parent);
        return QCborContainerPrivate::makeValue(type, -1, stashed.take(),
                                                QCborContainerPrivate::MoveContainer);
    }

private:
    QCborValue::Type type;
    QExplicitlySharedDataPointer<QCborContainerPrivate> stashed;
};

//  from src/corelib/serialization/qjsonparser.cpp, line 216, as local:qjsonparser.cpp:Quote
enum {
    Space = 0x20,
    Tab = 0x09,
    LineFeed = 0x0a,
    Return = 0x0d,
    BeginArray = 0x5b,
    BeginObject = 0x7b,
    EndArray = 0x5d,
    EndObject = 0x7d,
    NameSeparator = 0x3a,
    ValueSeparator = 0x2c,
    Quote = 0x22
};

//  from src/corelib/serialization/qjsonparser.cpp, line 788, as local:qjsonparser.cpp:scanUtf8Char
static inline bool scanUtf8Char(const char *&json, const char *end, char32_t *result)
{
    auto usrc = reinterpret_cast<const qchar8_t*>(json);
    const auto uend = reinterpret_cast<const qchar8_t*>(end);
    constexpr char32_t Invalid = ~U'\0';
    const char32_t ch = QUtf8Functions::nextUcs4FromUtf8(usrc, uend, Invalid);
    if (ch == Invalid)
        return false;
    *result = ch;
    json = reinterpret_cast<const char *>(usrc);
    return true;
}

//  from src/corelib/serialization/qjsonparser.cpp, line 241, as _ZN12QJsonPrivate6Parser8eatSpaceEv
namespace QJsonPrivate {
using namespace QtMiscUtils;
inline bool Parser::eatSpace()
{
    while (json < end) {
        if (*json > Space)
            break;
        if (*json != Space &&
            *json != Tab &&
            *json != LineFeed &&
            *json != Return)
            break;
        ++json;
    }
    return (json < end);
}
}  // namespace QJsonPrivate

//  from src/corelib/serialization/qjsonparser.cpp, line 181, as _ZN12QJsonPrivate6ParserC1E20QBasicUtf8StringViewILb0EE
namespace QJsonPrivate {
using namespace QtMiscUtils;
inline Parser::Parser(QUtf8StringView json)
    : head(json.data()), json(head), end(json.end())
    , nestingLevel(0)
    , lastError(QJsonParseError::NoError)
{
}
}  // namespace QJsonPrivate

//  from src/corelib/serialization/qjsonparser.cpp, line 230, as _ZN12QJsonPrivate6Parser6eatBOMEv
namespace QJsonPrivate {
using namespace QtMiscUtils;
inline void Parser::eatBOM()
{
    // eat UTF-8 byte order mark
    uchar utf8bom[3] = { 0xef, 0xbb, 0xbf };
    if (end - json > 3 &&
        (uchar)json[0] == utf8bom[0] &&
        (uchar)json[1] == utf8bom[1] &&
        (uchar)json[2] == utf8bom[2])
        json += 3;
}
}  // namespace QJsonPrivate

//  from src/corelib/serialization/qjsonparser.cpp, line 650, as _ZN12QJsonPrivate6Parser11parseNumberEv
namespace QJsonPrivate {
using namespace QtMiscUtils;
inline QCborValue Parser::parseNumber()
{
    const char *start = json;
    bool isInt = true;

    // minus
    if (json < end && *json == '-')
        ++json;

    // int = zero / ( digit1-9 *DIGIT )
    if (json < end && *json == '0') {
        ++json;
    } else {
        while (json < end && isAsciiDigit(*json))
            ++json;
    }

    // frac = decimal-point 1*DIGIT
    if (json < end && *json == '.') {
        ++json;
        while (json < end && isAsciiDigit(*json)) {
            isInt = isInt && *json == '0';
            ++json;
        }
    }

    // exp = e [ minus / plus ] 1*DIGIT
    if (json < end && (*json == 'e' || *json == 'E')) {
        isInt = false;
        ++json;
        if (json < end && (*json == '-' || *json == '+'))
            ++json;
        while (json < end && isAsciiDigit(*json))
            ++json;
    }

    const QByteArray number = QByteArray::fromRawData(start, json - start);

    if (isInt) {
        bool ok;
        qlonglong n = number.toLongLong(&ok);
        if (ok) {
            return QCborValue(n);
        }
    }

    bool ok;
    double d = number.toDouble(&ok);

    if (!ok) {
        lastError = QJsonParseError::IllegalNumber;
        return QCborValue();
    }

    qint64 n;
    if (convertDoubleTo(d, &n))
        return QCborValue(n);
    return QCborValue(d);
}
}  // namespace QJsonPrivate

//  from src/corelib/serialization/qjsonparser.cpp, line 334, as local:qjsonparser.cpp:customAssigningUniqueLast
template<typename Iterator, typename Compare, typename Assign>
static Iterator customAssigningUniqueLast(Iterator first, Iterator last,
                                          Compare compare, Assign assign)
{
    first = std::adjacent_find(first, last, compare);
    if (first == last)
        return last;

    // After adjacent_find, we know that *first and *(first+1) compare equal,
    // and that first+1 != last.
    Iterator result = first++;
    Q_ASSERT(compare(*result, *first));
    assign(*result, *first);
    Q_ASSERT(first != last);

    while (++first != last) {
        if (!compare(*result, *first))
            ++result;

        // Due to adjacent_find above, we know that we've at least eliminated one element.
        // Therefore we have to move each further element across the gap.
        Q_ASSERT(result != first);

        // We have to overwrite each element we want to eliminate, to deref() the container.
        // Therefore we don't try to optimize the number of assignments here.
        assign(*result, *first);
    }

    return ++result;
}

//  from src/corelib/serialization/qjsonparser.cpp, line 365, as local:qjsonparser.cpp:sortContainer
static void sortContainer(QCborContainerPrivate *container)
{
    using Forward = QJsonPrivate::KeyIterator;
    using Value = Forward::value_type;

    auto compare = [container](const Value &a, const Value &b)
    {
        const auto &aKey = a.key();
        const auto &bKey = b.key();

        Q_ASSERT(aKey.flags & QtCbor::Element::HasByteData);
        Q_ASSERT(bKey.flags & QtCbor::Element::HasByteData);

        const QtCbor::ByteData *aData = container->byteData(aKey);
        const QtCbor::ByteData *bData = container->byteData(bKey);

        if (!aData)
            return bData ? -1 : 0;
        if (!bData)
            return 1;

        // US-ASCII (StringIsAscii flag) is just a special case of UTF-8
        // string, so we can safely ignore the flag.

        if (aKey.flags & QtCbor::Element::StringIsUtf16) {
            if (bKey.flags & QtCbor::Element::StringIsUtf16)
                return QtPrivate::compareStrings(aData->asStringView(), bData->asStringView());

            return -QCborContainerPrivate::compareUtf8(bData, aData->asStringView());
        } else {
            if (bKey.flags & QtCbor::Element::StringIsUtf16)
                return QCborContainerPrivate::compareUtf8(aData, bData->asStringView());

            return QtPrivate::compareStrings(aData->asUtf8StringView(), bData->asUtf8StringView());
        }
    };

    // The elements' containers are owned by the outer container, not by the elements themselves.
    auto move = [](Forward::reference target, Forward::reference source)
    {
        QtCbor::Element &targetValue = target.value();

        // If the target has a container, deref it before overwriting, so that we don't leak.
        if (targetValue.flags & QtCbor::Element::IsContainer)
            targetValue.container->deref();

        // Do not move, so that we can clear the value afterwards.
        target = source;

        // Clear the source value, so that we don't store the same container twice.
        source.value() = QtCbor::Element();
    };

    std::stable_sort(
                Forward(container->elements.begin()), Forward(container->elements.end()),
                [&compare](const Value &a, const Value &b) { return compare(a, b) < 0; });

    Forward result = customAssigningUniqueLast(
                Forward(container->elements.begin()),  Forward(container->elements.end()),
                [&compare](const Value &a, const Value &b) { return compare(a, b) == 0; }, move);

    container->elements.erase(result.elementsIterator(), container->elements.end());
}

//  from src/corelib/serialization/qjsonparser.cpp, line 256, as _ZN12QJsonPrivate6Parser9nextTokenEv
namespace QJsonPrivate {
using namespace QtMiscUtils;
inline char Parser::nextToken()
{
    if (!eatSpace())
        return 0;
    char token = *json++;
    switch (token) {
    case BeginArray:
    case BeginObject:
    case NameSeparator:
    case ValueSeparator:
    case EndArray:
    case EndObject:
    case Quote:
        break;
    default:
        token = 0;
        break;
    }
    return token;
}
}  // namespace QJsonPrivate
//  -----------------------------------------------------------------------

//  QJsonPrivate::Parser::Parser(QUtf8StringView json)
extern "C" Q_DECL_EXPORT
QJsonPrivate::Parser *ritual_ZN12QJsonPrivate6ParserC1E20QBasicUtf8StringViewILb0EE(
    const QUtf8StringView *json) {
  return new QJsonPrivate::Parser(*json);
}

//  void QJsonPrivate::Parser::eatBOM()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QJsonPrivate6Parser6eatBOMEv(QJsonPrivate::Parser *self) {
  self->eatBOM();
}

//  QCborValue QJsonPrivate::Parser::parseNumber()
extern "C" Q_DECL_EXPORT
QCborValue *ritual_ZN12QJsonPrivate6Parser11parseNumberEv(
    QJsonPrivate::Parser *self) {
  return new QCborValue(self->parseNumber());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QJsonPrivate::Parser::Parser(const QJsonPrivate::Parser &other)
extern "C" Q_DECL_EXPORT
QJsonPrivate::Parser *ritual_ZN12QJsonPrivate6ParserC1ERKS0_(
    const QJsonPrivate::Parser *other) {
  return new QJsonPrivate::Parser(*other);
}

//  reads the data member const char * QJsonPrivate::Parser::head
extern "C" Q_DECL_EXPORT
const char *ritual_get_12QJsonPrivate6Parser4head(
    QJsonPrivate::Parser *self) {
  return self->head;
}

//  writes the data member const char * QJsonPrivate::Parser::head
extern "C" Q_DECL_EXPORT
void ritual_set_12QJsonPrivate6Parser4head(
    QJsonPrivate::Parser *self,
    const char *value) {
  self->head = value;
}

//  reads the data member const char * QJsonPrivate::Parser::json
extern "C" Q_DECL_EXPORT
const char *ritual_get_12QJsonPrivate6Parser4json(
    QJsonPrivate::Parser *self) {
  return self->json;
}

//  writes the data member const char * QJsonPrivate::Parser::json
extern "C" Q_DECL_EXPORT
void ritual_set_12QJsonPrivate6Parser4json(
    QJsonPrivate::Parser *self,
    const char *value) {
  self->json = value;
}

//  reads the data member const char * QJsonPrivate::Parser::end
extern "C" Q_DECL_EXPORT
const char *ritual_get_12QJsonPrivate6Parser3end(
    QJsonPrivate::Parser *self) {
  return self->end;
}

//  writes the data member const char * QJsonPrivate::Parser::end
extern "C" Q_DECL_EXPORT
void ritual_set_12QJsonPrivate6Parser3end(
    QJsonPrivate::Parser *self,
    const char *value) {
  self->end = value;
}

//  reads the data member int QJsonPrivate::Parser::nestingLevel
extern "C" Q_DECL_EXPORT
int ritual_get_12QJsonPrivate6Parser12nestingLevel(
    QJsonPrivate::Parser *self) {
  return self->nestingLevel;
}

//  writes the data member int QJsonPrivate::Parser::nestingLevel
extern "C" Q_DECL_EXPORT
void ritual_set_12QJsonPrivate6Parser12nestingLevel(
    QJsonPrivate::Parser *self,
    int value) {
  self->nestingLevel = value;
}

//  reads the data member QJsonParseError::ParseError
//      QJsonPrivate::Parser::lastError
extern "C" Q_DECL_EXPORT
QJsonParseError::ParseError ritual_get_12QJsonPrivate6Parser9lastError(
    QJsonPrivate::Parser *self) {
  return self->lastError;
}

//  writes the data member QJsonParseError::ParseError
//      QJsonPrivate::Parser::lastError
extern "C" Q_DECL_EXPORT
void ritual_set_12QJsonPrivate6Parser9lastError(
    QJsonPrivate::Parser *self,
    QJsonParseError::ParseError value) {
  self->lastError = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  bool QJsonPrivate::Parser::eatSpace()
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QJsonPrivate6Parser8eatSpaceEv(QJsonPrivate::Parser *self) {
  return self->eatSpace();
}

//  char QJsonPrivate::Parser::nextToken()
extern "C" Q_DECL_EXPORT
char ritual_ZN12QJsonPrivate6Parser9nextTokenEv(QJsonPrivate::Parser *self) {
  return self->nextToken();
}
