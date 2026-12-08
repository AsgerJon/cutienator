//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4jsonobject_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4jsonobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qchar.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4jsonobject_p.h>
#include <QtQml/private/qv4objectproto_p.h>
#include <QtQml/private/qv4numberobject_p.h>
#include <QtQml/private/qv4stringobject_p.h>
#include <QtQml/private/qv4booleanobject_p.h>
#include <QtQml/private/qv4objectiterator_p.h>
#include <QtQml/private/qv4scopedvalue_p.h>
#include <QtQml/private/qv4runtime_p.h>
#include <QtQml/private/qv4variantobject_p.h>
#include <QtQml/private/qv4jscall_p.h>
#include <QtQml/private/qv4symbol_p.h>
#include <QtCore/qstack.h>
#include <QtCore/qstringlist.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/qml/jsruntime/qv4jsonobject.cpp, line 26, as local:qv4jsonobject.cpp:BEGIN
#if defined(PARSER_DEBUG)
#define BEGIN qDebug() << QByteArray(4*indent++, ' ').constData()
#endif  // defined(PARSER_DEBUG)

//  from ../qtdeclarative/src/qml/jsruntime/qv4jsonobject.cpp, line 27, as local:qv4jsonobject.cpp:END
#if defined(PARSER_DEBUG)
#define END --indent
#endif  // defined(PARSER_DEBUG)

//  from ../qtdeclarative/src/qml/jsruntime/qv4jsonobject.cpp, line 38, as local:qv4jsonobject.cpp:nestingLimit
static const int nestingLimit = 1024;

//  from ../qtdeclarative/src/qml/jsruntime/qv4jsonobject.cpp, line 75, as local:qv4jsonobject.cpp:Space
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

//  from ../qtdeclarative/src/qml/jsruntime/qv4jsonobject.cpp, line 89, as _ZN3QV410JsonParser8eatSpaceEv
namespace QV4 {
inline bool JsonParser::eatSpace()
{
    while (json < end) {
        const char16_t ch = json->unicode();
        if (ch > Space)
            break;
        if (ch != Space &&
            ch != Tab &&
            ch != LineFeed &&
            ch != Return)
            break;
        ++json;
    }
    return (json < end);
}
}  // namespace QV4

//  from ../qtdeclarative/src/qml/jsruntime/qv4jsonobject.cpp, line 41, as _ZN3QV410JsonParserC1EPNS_15ExecutionEngineEPK5QChari
namespace QV4 {
inline JsonParser::JsonParser(ExecutionEngine *engine, const QChar *json, int length)
    : engine(engine), head(json), json(json), nestingLevel(0), lastError(QJsonParseError::NoError)
{
    end = json + length;
}
}  // namespace QV4

//  from ../qtdeclarative/src/qml/jsruntime/qv4jsonobject.cpp, line 105, as _ZN3QV410JsonParser9nextTokenEv
namespace QV4 {
inline QChar JsonParser::nextToken()
{
    if (!eatSpace())
        return u'\0';
    QChar token = *json++;
    switch (token.unicode()) {
    case BeginArray:
    case BeginObject:
    case NameSeparator:
    case ValueSeparator:
    case EndArray:
    case EndObject:
        eatSpace();
        break;
    case Quote:
        break;
    default:
        token = u'\0';
        break;
    }
    return token;
}
}  // namespace QV4
//  -----------------------------------------------------------------------

//  QV4::JsonParser::JsonParser(ExecutionEngine *engine, const QChar *json,
//      int length)
extern "C" Q_DECL_EXPORT
QV4::JsonParser *ritual_ZN3QV410JsonParserC1EPNS_15ExecutionEngineEPK5QChari(
    QV4::ExecutionEngine *engine,
    const QChar *json,
    int length) {
  return new QV4::JsonParser(engine, json, length);
}

//  QChar QV4::JsonParser::nextToken()
extern "C" Q_DECL_EXPORT
QChar *ritual_ZN3QV410JsonParser9nextTokenEv(QV4::JsonParser *self) {
  return new QChar(self->nextToken());
}

//  QV4::JsonParser::~JsonParser()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV410JsonParserD1Ev(QV4::JsonParser *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::JsonParser::JsonParser(const QV4::JsonParser &other)
extern "C" Q_DECL_EXPORT
QV4::JsonParser *ritual_ZN3QV410JsonParserC1ERKS0_(
    const QV4::JsonParser *other) {
  return new QV4::JsonParser(*other);
}

//  reads the data member ExecutionEngine * QV4::JsonParser::engine
extern "C" Q_DECL_EXPORT
QV4::ExecutionEngine *ritual_get_3QV410JsonParser6engine(
    QV4::JsonParser *self) {
  return self->engine;
}

//  writes the data member ExecutionEngine * QV4::JsonParser::engine
extern "C" Q_DECL_EXPORT
void ritual_set_3QV410JsonParser6engine(
    QV4::JsonParser *self,
    QV4::ExecutionEngine *value) {
  self->engine = value;
}

//  reads the data member const QChar * QV4::JsonParser::head
extern "C" Q_DECL_EXPORT
const QChar *ritual_get_3QV410JsonParser4head(QV4::JsonParser *self) {
  return self->head;
}

//  writes the data member const QChar * QV4::JsonParser::head
extern "C" Q_DECL_EXPORT
void ritual_set_3QV410JsonParser4head(
    QV4::JsonParser *self,
    const QChar *value) {
  self->head = value;
}

//  reads the data member const QChar * QV4::JsonParser::json
extern "C" Q_DECL_EXPORT
const QChar *ritual_get_3QV410JsonParser4json(QV4::JsonParser *self) {
  return self->json;
}

//  writes the data member const QChar * QV4::JsonParser::json
extern "C" Q_DECL_EXPORT
void ritual_set_3QV410JsonParser4json(
    QV4::JsonParser *self,
    const QChar *value) {
  self->json = value;
}

//  reads the data member const QChar * QV4::JsonParser::end
extern "C" Q_DECL_EXPORT
const QChar *ritual_get_3QV410JsonParser3end(QV4::JsonParser *self) {
  return self->end;
}

//  writes the data member const QChar * QV4::JsonParser::end
extern "C" Q_DECL_EXPORT
void ritual_set_3QV410JsonParser3end(
    QV4::JsonParser *self,
    const QChar *value) {
  self->end = value;
}

//  reads the data member int QV4::JsonParser::nestingLevel
extern "C" Q_DECL_EXPORT
int ritual_get_3QV410JsonParser12nestingLevel(QV4::JsonParser *self) {
  return self->nestingLevel;
}

//  writes the data member int QV4::JsonParser::nestingLevel
extern "C" Q_DECL_EXPORT
void ritual_set_3QV410JsonParser12nestingLevel(
    QV4::JsonParser *self,
    int value) {
  self->nestingLevel = value;
}

//  reads the data member QJsonParseError::ParseError
//      QV4::JsonParser::lastError
extern "C" Q_DECL_EXPORT
QJsonParseError::ParseError ritual_get_3QV410JsonParser9lastError(
    QV4::JsonParser *self) {
  return self->lastError;
}

//  writes the data member QJsonParseError::ParseError
//      QV4::JsonParser::lastError
extern "C" Q_DECL_EXPORT
void ritual_set_3QV410JsonParser9lastError(
    QV4::JsonParser *self,
    QJsonParseError::ParseError value) {
  self->lastError = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  bool QV4::JsonParser::eatSpace()
extern "C" Q_DECL_EXPORT
bool ritual_ZN3QV410JsonParser8eatSpaceEv(QV4::JsonParser *self) {
  return self->eatSpace();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::JsonParser, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_JsonParser() {
  return new QMetaType(QMetaType::fromType<QV4::JsonParser>());
}
