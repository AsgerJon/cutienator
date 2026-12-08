//  Edited by hand on 2026-11-25: the include of
//  QtCore/private/qxmlstreamparser_p.h is taken out, as it defines
//  inline functions using 'getChar', 'reallocateStack' and others that
//  Qt defines only in qxmlstream.cpp, which the compiler warned of
//  and the test build refused; no ritual here needs it. Kept as it is
//  when the generator runs again.
//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qxmlstream_p.h, Qt 6.12.0.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/qxmlstream.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qxmlstream_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstringview.h>
#include <QtCore/qstring.h>
#include <QtCore/qchar.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include "QtCore/qxmlstream.h"
#if QT_CONFIG(xmlstream)
#include <QtCore/private/qxmlutils_p.h>
#include <QtCore/qdebug.h>
#include <QtCore/qfile.h>
#include <stdio.h>
#include <QtCore/qstringconverter.h>
#include <QtCore/qstack.h>
#include <QtCore/qbuffer.h>
#include <QtCore/qscopeguard.h>
#include <QtCore/qcoreapplication.h>
#include <QtCore/private/qduplicatetracker_p.h>
#include <QtCore/private/qoffsetstringarray_p.h>
#include <QtCore/private/qtools_p.h>
#include <iterator>
#include <QtCore/private/qxmlstream_p.h>
#include <QtCore/private/qstringconverter_p.h>
#include <QtCore/private/qstringiterator_p.h>
#include <algorithm>
#endif
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/corelib/serialization/qxmlstream.cpp, line 1142, as _ZN23QXmlStreamReaderPrivateD1Ev
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
inline QXmlStreamReaderPrivate::~QXmlStreamReaderPrivate()
{
    free(sym_stack);
    free(state_stack);
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  from src/corelib/serialization/qxmlstream.cpp, line 1045, as _ZN23QXmlStreamReaderPrivate4initEv
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
inline void QXmlStreamReaderPrivate::init()
{
    scanDtd = false;
    lastAttributeIsCData = false;
    token = -1;
    token_char = 0;
    isEmptyElement = false;
    isWhitespace = true;
    isCDATA = false;
    standalone = false;
    hasStandalone = false;
    tos = 0;
    resumeReduction = 0;
    state_stack[tos++] = 0;
    state_stack[tos] = 0;
    putStack.clear();
    putStack.reserve(32);
    textBuffer.clear();
    textBuffer.reserve(256);
    tagStack.clear();
    tagsDone = false;
    attributes.clear();
    attributes.reserve(16);
    lineNumber = lastLineStart = characterOffset = 0;
    readBufferPos = 0;
    nbytesread = 0;
    decoder = QStringDecoder();
    attributeStack.clear();
    attributeStack.reserve(16);
    entityParser.reset();
    hasCheckedStartDocument = false;
    normalizeLiterals = false;
    hasSeenTag = false;
    atEnd = false;
    inParseEntity = false;
    referenceToUnparsedEntityDetected = false;
    referenceToParameterEntityDetected = false;
    hasExternalDtdSubset = false;
    lockEncoding = false;
    namespaceProcessing = true;
    rawReadBuffer.clear();
    chunkDecoder = QStringDecoder();
    dataInfo.clear();
    readBuffer.clear();
    tagStackStringStorageSize = initialTagStackStringStorageSize;

    type = QXmlStreamReader::NoToken;
    error = QXmlStreamReader::NoError;
    currentContext = XmlContext::Prolog;
    foundDTD = false;
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  from src/corelib/serialization/qxmlstream.cpp, line 1976, as _ZN23QXmlStreamReaderPrivate23resolvePublicNamespacesEv
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
inline void QXmlStreamReaderPrivate::resolvePublicNamespaces()
{
    const Tag &tag = tagStack.top();
    qsizetype n = namespaceDeclarations.size() - tag.namespaceDeclarationsSize;
    publicNamespaceDeclarations.resize(n);
    for (qsizetype i = 0; i < n; ++i) {
        const NamespaceDeclaration &namespaceDeclaration = namespaceDeclarations.at(tag.namespaceDeclarationsSize + i);
        QXmlStreamNamespaceDeclaration &publicNamespaceDeclaration = publicNamespaceDeclarations[i];
        publicNamespaceDeclaration.m_prefix = namespaceDeclaration.prefix;
        publicNamespaceDeclaration.m_namespaceUri = namespaceDeclaration.namespaceUri;
    }
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  from src/corelib/serialization/qxmlstream.cpp, line 1989, as _ZN23QXmlStreamReaderPrivate10resolveDtdEv
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
inline void QXmlStreamReaderPrivate::resolveDtd()
{
    publicNotationDeclarations.resize(notationDeclarations.size());
    for (qsizetype i = 0; i < notationDeclarations.size(); ++i) {
        const QXmlStreamReaderPrivate::NotationDeclaration &notationDeclaration = notationDeclarations.at(i);
        QXmlStreamNotationDeclaration &publicNotationDeclaration = publicNotationDeclarations[i];
        publicNotationDeclaration.m_name = notationDeclaration.name;
        publicNotationDeclaration.m_systemId = notationDeclaration.systemId;
        publicNotationDeclaration.m_publicId = notationDeclaration.publicId;

    }
    notationDeclarations.clear();
    publicEntityDeclarations.resize(entityDeclarations.size());
    for (qsizetype i = 0; i < entityDeclarations.size(); ++i) {
        const QXmlStreamReaderPrivate::EntityDeclaration &entityDeclaration = entityDeclarations.at(i);
        QXmlStreamEntityDeclaration &publicEntityDeclaration = publicEntityDeclarations[i];
        publicEntityDeclaration.m_name = entityDeclaration.name;
        publicEntityDeclaration.m_notationName = entityDeclaration.notationName;
        publicEntityDeclaration.m_systemId = entityDeclaration.systemId;
        publicEntityDeclaration.m_publicId = entityDeclaration.publicId;
        publicEntityDeclaration.m_value = entityDeclaration.value;
    }
    entityDeclarations.clear();
    parameterEntityHash.clear();
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  from src/corelib/serialization/qxmlstream.cpp, line 2015, as _ZN23QXmlStreamReaderPrivate14resolveCharRefEi
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
inline uint QXmlStreamReaderPrivate::resolveCharRef(int symbolIndex)
{
    bool ok = true;
    uint s;
    // ### add toXShort to XmlString?
    if (sym(symbolIndex).c == 'x')
        s = symString(symbolIndex).view().sliced(1).toUInt(&ok, 16);
    else
        s = symString(symbolIndex).view().toUInt(&ok, 10);

    ok &= (s == 0x9 || s == 0xa || s == 0xd || (s >= 0x20 && s <= 0xd7ff)
           || (s >= 0xe000 && s <= 0xfffd) || (s >= 0x10000 && s <= QChar::LastValidCodePoint));

    return ok ? s : 0;
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  from src/corelib/serialization/qxmlstream.cpp, line 1123, as _ZN23QXmlStreamReaderPrivate15reallocateStackEv
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
inline void QXmlStreamReaderPrivate::reallocateStack()
{
    // The multiplication cannot overflow (we would have alloc'ed more than
    // half of the address space using the realloc()s below, before that
    // happens):
    const auto newStackSize = stack_size * 2;

    void *p = qt_reallocarray(sym_stack, size_t(newStackSize), sizeof(Value));
    Q_CHECK_PTR(p);
    sym_stack = static_cast<Value*>(p);
    p = qt_reallocarray(state_stack, size_t(newStackSize), sizeof(int));
    Q_CHECK_PTR(p);
    state_stack = static_cast<int*>(p);

    // only update this after _both_ allocations succeeded:
    stack_size = newStackSize;
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  from src/corelib/serialization/qxmlstream.cpp, line 1680, as _ZN23QXmlStreamReaderPrivate9putStringE11QStringViewx
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
inline void QXmlStreamReaderPrivate::putString(QStringView s, qsizetype from)
{
    if (from != 0) {
        putString(s.mid(from));
        return;
    }
    putStack.reserve(s.size());
    for (auto it = s.rbegin(), end = s.rend(); it != end; ++it)
        putStack.rawPush() = it->unicode();
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  from src/corelib/serialization/qxmlstream.cpp, line 1691, as _ZN23QXmlStreamReaderPrivate16putStringLiteralE11QStringView
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
inline void QXmlStreamReaderPrivate::putStringLiteral(QStringView s)
{
    putStack.reserve(s.size());
    for (auto it = s.rbegin(), end = s.rend(); it != end; ++it)
        putStack.rawPush() = ((LETTER << 16) | it->unicode());
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  from src/corelib/serialization/qxmlstream.cpp, line 1698, as _ZN23QXmlStreamReaderPrivate14putReplacementE11QStringView
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
inline void QXmlStreamReaderPrivate::putReplacement(QStringView s)
{
    putStack.reserve(s.size());
    for (auto it = s.rbegin(), end = s.rend(); it != end; ++it) {
        char16_t c = it->unicode();
        if (c == '\n' || c == '\r')
            putStack.rawPush() = ((LETTER << 16) | c);
        else
            putStack.rawPush() = c;
    }
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  from src/corelib/serialization/qxmlstream.cpp, line 1709, as _ZN23QXmlStreamReaderPrivate30putReplacementInAttributeValueE11QStringView
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
inline void QXmlStreamReaderPrivate::putReplacementInAttributeValue(QStringView s)
{
    putStack.reserve(s.size());
    for (auto it = s.rbegin(), end = s.rend(); it != end; ++it) {
        char16_t c = it->unicode();
        if (c == '&' || c == ';')
            putStack.rawPush() = c;
        else if (c == '\n' || c == '\r')
            putStack.rawPush() = ' ';
        else
            putStack.rawPush() = ((LETTER << 16) | c);
    }
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  from src/corelib/serialization/qxmlstream.cpp, line 291, as _ZN23QXmlStreamReaderPrivate23resolveUndeclaredEntityERK7QString
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
inline QString QXmlStreamReaderPrivate::resolveUndeclaredEntity(const QString &name)
{
    if (entityResolver)
        return entityResolver->resolveUndeclaredEntity(name);
    return QString();
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  from src/corelib/serialization/qxmlstream.cpp, line 2149, as _ZN23QXmlStreamReaderPrivate10raiseErrorEN16QXmlStreamReader5ErrorERK7QString
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
inline void QXmlStreamReaderPrivate::raiseError(QXmlStreamReader::Error error, const QString& message)
{
    this->error = error;
    errorString = message;
    if (errorString.isNull()) {
        if (error == QXmlStreamReader::PrematureEndOfDocumentError)
            errorString = QXmlStream::tr("Premature end of document.");
        else if (error == QXmlStreamReader::CustomError)
            errorString = QXmlStream::tr("Invalid document.");
    }

    type = QXmlStreamReader::Invalid;
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  from src/corelib/serialization/qxmlstream.cpp, line 2163, as _ZN23QXmlStreamReaderPrivate20raiseWellFormedErrorERK7QString
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
inline void QXmlStreamReaderPrivate::raiseWellFormedError(const QString &message)
{
    raiseError(QXmlStreamReader::NotWellFormedError, message);
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  from src/corelib/serialization/qxmlstream.cpp, line 2168, as _ZN23QXmlStreamReaderPrivate27raiseNamePrefixTooLongErrorEv
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
inline void QXmlStreamReaderPrivate::raiseNamePrefixTooLongError()
{
    // TODO: add a ImplementationLimitsExceededError and use it instead
    raiseError(QXmlStreamReader::NotWellFormedError,
               QXmlStream::tr("Length of XML attribute name exceeds implementation limits (4KiB "
                              "characters)."));
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)
//  -----------------------------------------------------------------------

//  QXmlStreamReader *QXmlStreamReaderPrivate::q_func()
extern "C" Q_DECL_EXPORT
QXmlStreamReader *ritual_ZN23QXmlStreamReaderPrivate6q_funcEv(
    QXmlStreamReaderPrivate *self) {
  return self->q_func();
}

//  const QXmlStreamReader *QXmlStreamReaderPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QXmlStreamReader *ritual_ZNK23QXmlStreamReaderPrivate6q_funcEv(
    const QXmlStreamReaderPrivate *self) {
  return self->q_func();
}

//  QXmlStreamReaderPrivate::~QXmlStreamReaderPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlStreamReaderPrivateD1Ev(QXmlStreamReaderPrivate *self) {
  delete self;
}

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
//  void QXmlStreamReaderPrivate::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlStreamReaderPrivate4initEv(
    QXmlStreamReaderPrivate *self) {
  self->init();
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
//  bool QXmlStreamReaderPrivate::referenceEntity(QHash<QStringView, Entity>
//      *hash, Entity &entity)
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QXmlStreamReaderPrivate15referenceEntityEP5QHashI11QStringViewNS_6EntityEERS2_(
    QXmlStreamReaderPrivate *self,
    QHash<QStringView, QXmlStreamReaderPrivate::Entity> *hash,
    QXmlStreamReaderPrivate::Entity *entity) {
  return self->referenceEntity(hash, *entity);
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
//  void QXmlStreamReaderPrivate::resolvePublicNamespaces()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlStreamReaderPrivate23resolvePublicNamespacesEv(
    QXmlStreamReaderPrivate *self) {
  self->resolvePublicNamespaces();
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
//  void QXmlStreamReaderPrivate::resolveDtd()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlStreamReaderPrivate10resolveDtdEv(
    QXmlStreamReaderPrivate *self) {
  self->resolveDtd();
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
//  uint QXmlStreamReaderPrivate::resolveCharRef(int symbolIndex)
extern "C" Q_DECL_EXPORT
uint ritual_ZN23QXmlStreamReaderPrivate14resolveCharRefEi(
    QXmlStreamReaderPrivate *self,
    int symbolIndex) {
  return self->resolveCharRef(symbolIndex);
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  bool QXmlStreamReaderPrivate::entitiesMustBeDeclared() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QXmlStreamReaderPrivate22entitiesMustBeDeclaredEv(
    const QXmlStreamReaderPrivate *self) {
  return self->entitiesMustBeDeclared();
}

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
//  void QXmlStreamReaderPrivate::reallocateStack()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlStreamReaderPrivate15reallocateStackEv(
    QXmlStreamReaderPrivate *self) {
  self->reallocateStack();
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  Value &QXmlStreamReaderPrivate::sym(int index) const
extern "C" Q_DECL_EXPORT
QXmlStreamReaderPrivate::Value *ritual_ZNK23QXmlStreamReaderPrivate3symEi(
    const QXmlStreamReaderPrivate *self,
    int index) {
  return &(self->sym(index));
}

//  void QXmlStreamReaderPrivate::clearTextBuffer()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlStreamReaderPrivate15clearTextBufferEv(
    QXmlStreamReaderPrivate *self) {
  self->clearTextBuffer();
}

//  XmlStringRef QXmlStreamReaderPrivate::symString(int index)
extern "C" Q_DECL_EXPORT
QtPrivate::XmlStringRef *ritual_ZN23QXmlStreamReaderPrivate9symStringEi(
    QXmlStreamReaderPrivate *self,
    int index) {
  return new QtPrivate::XmlStringRef(self->symString(index));
}

//  QStringView QXmlStreamReaderPrivate::symView(int index) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK23QXmlStreamReaderPrivate7symViewEi(
    const QXmlStreamReaderPrivate *self,
    int index) {
  return new QString(self->symView(index).toString());
}

//  XmlStringRef QXmlStreamReaderPrivate::symName(int index)
extern "C" Q_DECL_EXPORT
QtPrivate::XmlStringRef *ritual_ZN23QXmlStreamReaderPrivate7symNameEi(
    QXmlStreamReaderPrivate *self,
    int index) {
  return new QtPrivate::XmlStringRef(self->symName(index));
}

//  XmlStringRef QXmlStreamReaderPrivate::symPrefix(int index)
extern "C" Q_DECL_EXPORT
QtPrivate::XmlStringRef *ritual_ZN23QXmlStreamReaderPrivate9symPrefixEi(
    QXmlStreamReaderPrivate *self,
    int index) {
  return new QtPrivate::XmlStringRef(self->symPrefix(index));
}

//  XmlStringRef QXmlStreamReaderPrivate::symString(const Value &symbol)
extern "C" Q_DECL_EXPORT
QtPrivate::XmlStringRef *ritual_ZN23QXmlStreamReaderPrivate9symStringERKNS_5ValueE(
    QXmlStreamReaderPrivate *self,
    const QXmlStreamReaderPrivate::Value *symbol) {
  return new QtPrivate::XmlStringRef(self->symString(*symbol));
}

//  XmlStringRef QXmlStreamReaderPrivate::symName(const Value &symbol)
extern "C" Q_DECL_EXPORT
QtPrivate::XmlStringRef *ritual_ZN23QXmlStreamReaderPrivate7symNameERKNS_5ValueE(
    QXmlStreamReaderPrivate *self,
    const QXmlStreamReaderPrivate::Value *symbol) {
  return new QtPrivate::XmlStringRef(self->symName(*symbol));
}

//  XmlStringRef QXmlStreamReaderPrivate::symPrefix(const Value &symbol)
extern "C" Q_DECL_EXPORT
QtPrivate::XmlStringRef *ritual_ZN23QXmlStreamReaderPrivate9symPrefixERKNS_5ValueE(
    QXmlStreamReaderPrivate *self,
    const QXmlStreamReaderPrivate::Value *symbol) {
  return new QtPrivate::XmlStringRef(self->symPrefix(*symbol));
}

//  void QXmlStreamReaderPrivate::clearSym()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlStreamReaderPrivate8clearSymEv(
    QXmlStreamReaderPrivate *self) {
  self->clearSym();
}

//  void QXmlStreamReaderPrivate::putChar(uint c)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlStreamReaderPrivate7putCharEj(
    QXmlStreamReaderPrivate *self,
    uint c) {
  self->putChar(c);
}

//  void QXmlStreamReaderPrivate::putChar(QChar c)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlStreamReaderPrivate7putCharE5QChar(
    QXmlStreamReaderPrivate *self,
    const QChar *c) {
  self->putChar(*c);
}

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
//  void QXmlStreamReaderPrivate::putString(QStringView s, qsizetype from)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlStreamReaderPrivate9putStringE11QStringViewx(
    QXmlStreamReaderPrivate *self,
    const QString *s,
    qsizetype from) {
  self->putString(QStringView(*s), from);
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
//  void QXmlStreamReaderPrivate::putStringLiteral(QStringView s)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlStreamReaderPrivate16putStringLiteralE11QStringView(
    QXmlStreamReaderPrivate *self,
    const QString *s) {
  self->putStringLiteral(QStringView(*s));
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
//  void QXmlStreamReaderPrivate::putReplacement(QStringView s)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlStreamReaderPrivate14putReplacementE11QStringView(
    QXmlStreamReaderPrivate *self,
    const QString *s) {
  self->putReplacement(QStringView(*s));
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
//  void QXmlStreamReaderPrivate::putReplacementInAttributeValue(QStringView
//      s)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlStreamReaderPrivate30putReplacementInAttributeValueE11QStringView(
    QXmlStreamReaderPrivate *self,
    const QString *s) {
  self->putReplacementInAttributeValue(QStringView(*s));
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  void QXmlStreamReaderPrivate::injectToken(ushort tokenToInject)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlStreamReaderPrivate11injectTokenEt(
    QXmlStreamReaderPrivate *self,
    ushort tokenToInject) {
  self->injectToken(tokenToInject);
}

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
//  QString QXmlStreamReaderPrivate::resolveUndeclaredEntity(const QString
//      &name)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN23QXmlStreamReaderPrivate23resolveUndeclaredEntityERK7QString(
    QXmlStreamReaderPrivate *self,
    const QString *name) {
  return new QString(self->resolveUndeclaredEntity(*name));
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
//  void QXmlStreamReaderPrivate::raiseError(QXmlStreamReader::Error error,
//      const QString &message)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlStreamReaderPrivate10raiseErrorEN16QXmlStreamReader5ErrorERK7QString(
    QXmlStreamReaderPrivate *self,
    QXmlStreamReader::Error error,
    const QString *message) {
  self->raiseError(error, *message);
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
//  void QXmlStreamReaderPrivate::raiseWellFormedError(const QString
//      &message)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlStreamReaderPrivate20raiseWellFormedErrorERK7QString(
    QXmlStreamReaderPrivate *self,
    const QString *message) {
  self->raiseWellFormedError(*message);
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
//  void QXmlStreamReaderPrivate::raiseNamePrefixTooLongError()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlStreamReaderPrivate27raiseNamePrefixTooLongErrorEv(
    QXmlStreamReaderPrivate *self) {
  self->raiseNamePrefixTooLongError();
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  QXmlStreamReaderPrivate as the QXmlStreamPrivateTagStack it is built on
extern "C" Q_DECL_EXPORT
QXmlStreamPrivateTagStack *ritual_cast_QXmlStreamReaderPrivate_QXmlStreamPrivateTagStack(
    QXmlStreamReaderPrivate *self) {
  return static_cast<QXmlStreamPrivateTagStack *>(self);
}

#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>
#include <QtCore/QByteArray>
#include <QtCore/QStringDecoder>
#include <QtCore/QXmlStreamReader>
#include <optional>

//  reads the data member QXmlStreamReader * QXmlStreamReaderPrivate::q_ptr
extern "C" Q_DECL_EXPORT
QXmlStreamReader *ritual_get_23QXmlStreamReaderPrivate5q_ptr(
    QXmlStreamReaderPrivate *self) {
  return self->q_ptr;
}

//  writes the data member QXmlStreamReader * QXmlStreamReaderPrivate::q_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate5q_ptr(
    QXmlStreamReaderPrivate *self,
    QXmlStreamReader *value) {
  self->q_ptr = value;
}

//  reads the data member QList<BufferAndEncoding>
//      QXmlStreamReaderPrivate::dataInfo
extern "C" Q_DECL_EXPORT
QList<QXmlStreamReaderPrivate::BufferAndEncoding> *ritual_get_23QXmlStreamReaderPrivate8dataInfo(
    QXmlStreamReaderPrivate *self) {
  return &self->dataInfo;
}

//  writes the data member QList<BufferAndEncoding>
//      QXmlStreamReaderPrivate::dataInfo
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate8dataInfo(
    QXmlStreamReaderPrivate *self,
    const QList<QXmlStreamReaderPrivate::BufferAndEncoding> *value) {
  self->dataInfo = *value;
}

//  reads the data member QByteArray QXmlStreamReaderPrivate::rawReadBuffer
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_23QXmlStreamReaderPrivate13rawReadBuffer(
    QXmlStreamReaderPrivate *self) {
  return &self->rawReadBuffer;
}

//  writes the data member QByteArray QXmlStreamReaderPrivate::rawReadBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate13rawReadBuffer(
    QXmlStreamReaderPrivate *self,
    const QByteArray *value) {
  self->rawReadBuffer = *value;
}

//  reads the data member qint64 QXmlStreamReaderPrivate::nbytesread
extern "C" Q_DECL_EXPORT
qint64 ritual_get_23QXmlStreamReaderPrivate10nbytesread(
    QXmlStreamReaderPrivate *self) {
  return self->nbytesread;
}

//  writes the data member qint64 QXmlStreamReaderPrivate::nbytesread
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate10nbytesread(
    QXmlStreamReaderPrivate *self,
    qint64 value) {
  self->nbytesread = value;
}

//  reads the data member QString QXmlStreamReaderPrivate::readBuffer
extern "C" Q_DECL_EXPORT
QString *ritual_get_23QXmlStreamReaderPrivate10readBuffer(
    QXmlStreamReaderPrivate *self) {
  return new QString(self->readBuffer);
}

//  writes the data member QString QXmlStreamReaderPrivate::readBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate10readBuffer(
    QXmlStreamReaderPrivate *self,
    const QString *value) {
  self->readBuffer = *value;
}

//  reads the data member qsizetype QXmlStreamReaderPrivate::readBufferPos
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_23QXmlStreamReaderPrivate13readBufferPos(
    QXmlStreamReaderPrivate *self) {
  return self->readBufferPos;
}

//  writes the data member qsizetype QXmlStreamReaderPrivate::readBufferPos
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate13readBufferPos(
    QXmlStreamReaderPrivate *self,
    qsizetype value) {
  self->readBufferPos = value;
}

//  reads the data member int QXmlStreamReaderPrivate::entityExpansionLimit
extern "C" Q_DECL_EXPORT
int ritual_get_23QXmlStreamReaderPrivate20entityExpansionLimit(
    QXmlStreamReaderPrivate *self) {
  return self->entityExpansionLimit;
}

//  writes the data member int QXmlStreamReaderPrivate::entityExpansionLimit
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate20entityExpansionLimit(
    QXmlStreamReaderPrivate *self,
    int value) {
  self->entityExpansionLimit = value;
}

//  reads the data member qsizetype QXmlStreamReaderPrivate::entityLength
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_23QXmlStreamReaderPrivate12entityLength(
    QXmlStreamReaderPrivate *self) {
  return self->entityLength;
}

//  writes the data member qsizetype QXmlStreamReaderPrivate::entityLength
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate12entityLength(
    QXmlStreamReaderPrivate *self,
    qsizetype value) {
  self->entityLength = value;
}

//  reads the data member QIODevice * QXmlStreamReaderPrivate::device
extern "C" Q_DECL_EXPORT
QIODevice *ritual_get_23QXmlStreamReaderPrivate6device(
    QXmlStreamReaderPrivate *self) {
  return self->device;
}

//  writes the data member QIODevice * QXmlStreamReaderPrivate::device
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate6device(
    QXmlStreamReaderPrivate *self,
    QIODevice *value) {
  self->device = value;
}

//  reads the data member bool QXmlStreamReaderPrivate::deleteDevice
extern "C" Q_DECL_EXPORT
bool ritual_get_23QXmlStreamReaderPrivate12deleteDevice(
    QXmlStreamReaderPrivate *self) {
  return self->deleteDevice;
}

//  writes the data member bool QXmlStreamReaderPrivate::deleteDevice
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate12deleteDevice(
    QXmlStreamReaderPrivate *self,
    bool value) {
  self->deleteDevice = value;
}

//  reads the data member bool QXmlStreamReaderPrivate::atEnd
extern "C" Q_DECL_EXPORT
bool ritual_get_23QXmlStreamReaderPrivate5atEnd(
    QXmlStreamReaderPrivate *self) {
  return self->atEnd;
}

//  writes the data member bool QXmlStreamReaderPrivate::atEnd
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate5atEnd(
    QXmlStreamReaderPrivate *self,
    bool value) {
  self->atEnd = value;
}

//  reads the data member XmlContext QXmlStreamReaderPrivate::currentContext
extern "C" Q_DECL_EXPORT
QXmlStreamReaderPrivate::XmlContext ritual_get_23QXmlStreamReaderPrivate14currentContext(
    QXmlStreamReaderPrivate *self) {
  return self->currentContext;
}

//  writes the data member XmlContext QXmlStreamReaderPrivate::currentContext
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate14currentContext(
    QXmlStreamReaderPrivate *self,
    QXmlStreamReaderPrivate::XmlContext value) {
  self->currentContext = value;
}

//  reads the data member bool QXmlStreamReaderPrivate::foundDTD
extern "C" Q_DECL_EXPORT
bool ritual_get_23QXmlStreamReaderPrivate8foundDTD(
    QXmlStreamReaderPrivate *self) {
  return self->foundDTD;
}

//  writes the data member bool QXmlStreamReaderPrivate::foundDTD
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate8foundDTD(
    QXmlStreamReaderPrivate *self,
    bool value) {
  self->foundDTD = value;
}

//  reads the data member QXmlStreamReader::TokenType
//      QXmlStreamReaderPrivate::type
extern "C" Q_DECL_EXPORT
QXmlStreamReader::TokenType ritual_get_23QXmlStreamReaderPrivate4type(
    QXmlStreamReaderPrivate *self) {
  return self->type;
}

//  writes the data member QXmlStreamReader::TokenType
//      QXmlStreamReaderPrivate::type
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate4type(
    QXmlStreamReaderPrivate *self,
    QXmlStreamReader::TokenType value) {
  self->type = value;
}

//  reads the data member QXmlStreamReader::Error
//      QXmlStreamReaderPrivate::error
extern "C" Q_DECL_EXPORT
QXmlStreamReader::Error ritual_get_23QXmlStreamReaderPrivate5error(
    QXmlStreamReaderPrivate *self) {
  return self->error;
}

//  writes the data member QXmlStreamReader::Error
//      QXmlStreamReaderPrivate::error
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate5error(
    QXmlStreamReaderPrivate *self,
    QXmlStreamReader::Error value) {
  self->error = value;
}

//  reads the data member QString QXmlStreamReaderPrivate::errorString
extern "C" Q_DECL_EXPORT
QString *ritual_get_23QXmlStreamReaderPrivate11errorString(
    QXmlStreamReaderPrivate *self) {
  return new QString(self->errorString);
}

//  writes the data member QString QXmlStreamReaderPrivate::errorString
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate11errorString(
    QXmlStreamReaderPrivate *self,
    const QString *value) {
  self->errorString = *value;
}

//  reads the data member QString QXmlStreamReaderPrivate::unresolvedEntity
extern "C" Q_DECL_EXPORT
QString *ritual_get_23QXmlStreamReaderPrivate16unresolvedEntity(
    QXmlStreamReaderPrivate *self) {
  return new QString(self->unresolvedEntity);
}

//  writes the data member QString QXmlStreamReaderPrivate::unresolvedEntity
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate16unresolvedEntity(
    QXmlStreamReaderPrivate *self,
    const QString *value) {
  self->unresolvedEntity = *value;
}

//  reads the data member qint64 QXmlStreamReaderPrivate::lineNumber
extern "C" Q_DECL_EXPORT
qint64 ritual_get_23QXmlStreamReaderPrivate10lineNumber(
    QXmlStreamReaderPrivate *self) {
  return self->lineNumber;
}

//  writes the data member qint64 QXmlStreamReaderPrivate::lineNumber
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate10lineNumber(
    QXmlStreamReaderPrivate *self,
    qint64 value) {
  self->lineNumber = value;
}

//  reads the data member qint64 QXmlStreamReaderPrivate::lastLineStart
extern "C" Q_DECL_EXPORT
qint64 ritual_get_23QXmlStreamReaderPrivate13lastLineStart(
    QXmlStreamReaderPrivate *self) {
  return self->lastLineStart;
}

//  writes the data member qint64 QXmlStreamReaderPrivate::lastLineStart
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate13lastLineStart(
    QXmlStreamReaderPrivate *self,
    qint64 value) {
  self->lastLineStart = value;
}

//  reads the data member qint64 QXmlStreamReaderPrivate::characterOffset
extern "C" Q_DECL_EXPORT
qint64 ritual_get_23QXmlStreamReaderPrivate15characterOffset(
    QXmlStreamReaderPrivate *self) {
  return self->characterOffset;
}

//  writes the data member qint64 QXmlStreamReaderPrivate::characterOffset
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate15characterOffset(
    QXmlStreamReaderPrivate *self,
    qint64 value) {
  self->characterOffset = value;
}

//  reads the data member QXmlStreamAttributes
//      QXmlStreamReaderPrivate::attributes
extern "C" Q_DECL_EXPORT
QXmlStreamAttributes *ritual_get_23QXmlStreamReaderPrivate10attributes(
    QXmlStreamReaderPrivate *self) {
  return &self->attributes;
}

//  writes the data member QXmlStreamAttributes
//      QXmlStreamReaderPrivate::attributes
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate10attributes(
    QXmlStreamReaderPrivate *self,
    const QXmlStreamAttributes *value) {
  self->attributes = *value;
}

//  reads the data member bool QXmlStreamReaderPrivate::scanDtd
extern "C" Q_DECL_EXPORT
bool ritual_get_23QXmlStreamReaderPrivate7scanDtd(
    QXmlStreamReaderPrivate *self) {
  return self->scanDtd;
}

//  writes the data member bool QXmlStreamReaderPrivate::scanDtd
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate7scanDtd(
    QXmlStreamReaderPrivate *self,
    bool value) {
  self->scanDtd = value;
}

//  reads the data member XmlStringRef
//      QXmlStreamReaderPrivate::lastAttributeValue
extern "C" Q_DECL_EXPORT
QtPrivate::XmlStringRef *ritual_get_23QXmlStreamReaderPrivate18lastAttributeValue(
    QXmlStreamReaderPrivate *self) {
  return &self->lastAttributeValue;
}

//  writes the data member XmlStringRef
//      QXmlStreamReaderPrivate::lastAttributeValue
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate18lastAttributeValue(
    QXmlStreamReaderPrivate *self,
    const QtPrivate::XmlStringRef *value) {
  self->lastAttributeValue = *value;
}

//  reads the data member bool QXmlStreamReaderPrivate::lastAttributeIsCData
extern "C" Q_DECL_EXPORT
bool ritual_get_23QXmlStreamReaderPrivate20lastAttributeIsCData(
    QXmlStreamReaderPrivate *self) {
  return self->lastAttributeIsCData;
}

//  writes the data member bool QXmlStreamReaderPrivate::lastAttributeIsCData
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate20lastAttributeIsCData(
    QXmlStreamReaderPrivate *self,
    bool value) {
  self->lastAttributeIsCData = value;
}

//  reads the data member QXmlStreamNotationDeclarations
//      QXmlStreamReaderPrivate::publicNotationDeclarations
extern "C" Q_DECL_EXPORT
QList<QXmlStreamNotationDeclaration> *ritual_get_23QXmlStreamReaderPrivate26publicNotationDeclarations(
    QXmlStreamReaderPrivate *self) {
  return &self->publicNotationDeclarations;
}

//  writes the data member QXmlStreamNotationDeclarations
//      QXmlStreamReaderPrivate::publicNotationDeclarations
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate26publicNotationDeclarations(
    QXmlStreamReaderPrivate *self,
    const QList<QXmlStreamNotationDeclaration> *value) {
  self->publicNotationDeclarations = *value;
}

//  reads the data member QXmlStreamNamespaceDeclarations
//      QXmlStreamReaderPrivate::publicNamespaceDeclarations
extern "C" Q_DECL_EXPORT
QList<QXmlStreamNamespaceDeclaration> *ritual_get_23QXmlStreamReaderPrivate27publicNamespaceDeclarations(
    QXmlStreamReaderPrivate *self) {
  return &self->publicNamespaceDeclarations;
}

//  writes the data member QXmlStreamNamespaceDeclarations
//      QXmlStreamReaderPrivate::publicNamespaceDeclarations
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate27publicNamespaceDeclarations(
    QXmlStreamReaderPrivate *self,
    const QList<QXmlStreamNamespaceDeclaration> *value) {
  self->publicNamespaceDeclarations = *value;
}

//  reads the data member QXmlStreamEntityDeclarations
//      QXmlStreamReaderPrivate::publicEntityDeclarations
extern "C" Q_DECL_EXPORT
QList<QXmlStreamEntityDeclaration> *ritual_get_23QXmlStreamReaderPrivate24publicEntityDeclarations(
    QXmlStreamReaderPrivate *self) {
  return &self->publicEntityDeclarations;
}

//  writes the data member QXmlStreamEntityDeclarations
//      QXmlStreamReaderPrivate::publicEntityDeclarations
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate24publicEntityDeclarations(
    QXmlStreamReaderPrivate *self,
    const QList<QXmlStreamEntityDeclaration> *value) {
  self->publicEntityDeclarations = *value;
}

//  reads the data member XmlStringRef QXmlStreamReaderPrivate::text
extern "C" Q_DECL_EXPORT
QtPrivate::XmlStringRef *ritual_get_23QXmlStreamReaderPrivate4text(
    QXmlStreamReaderPrivate *self) {
  return &self->text;
}

//  writes the data member XmlStringRef QXmlStreamReaderPrivate::text
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate4text(
    QXmlStreamReaderPrivate *self,
    const QtPrivate::XmlStringRef *value) {
  self->text = *value;
}

//  reads the data member XmlStringRef QXmlStreamReaderPrivate::prefix
extern "C" Q_DECL_EXPORT
QtPrivate::XmlStringRef *ritual_get_23QXmlStreamReaderPrivate6prefix(
    QXmlStreamReaderPrivate *self) {
  return &self->prefix;
}

//  writes the data member XmlStringRef QXmlStreamReaderPrivate::prefix
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate6prefix(
    QXmlStreamReaderPrivate *self,
    const QtPrivate::XmlStringRef *value) {
  self->prefix = *value;
}

//  reads the data member XmlStringRef QXmlStreamReaderPrivate::namespaceUri
extern "C" Q_DECL_EXPORT
QtPrivate::XmlStringRef *ritual_get_23QXmlStreamReaderPrivate12namespaceUri(
    QXmlStreamReaderPrivate *self) {
  return &self->namespaceUri;
}

//  writes the data member XmlStringRef QXmlStreamReaderPrivate::namespaceUri
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate12namespaceUri(
    QXmlStreamReaderPrivate *self,
    const QtPrivate::XmlStringRef *value) {
  self->namespaceUri = *value;
}

//  reads the data member XmlStringRef QXmlStreamReaderPrivate::qualifiedName
extern "C" Q_DECL_EXPORT
QtPrivate::XmlStringRef *ritual_get_23QXmlStreamReaderPrivate13qualifiedName(
    QXmlStreamReaderPrivate *self) {
  return &self->qualifiedName;
}

//  writes the data member XmlStringRef
//      QXmlStreamReaderPrivate::qualifiedName
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate13qualifiedName(
    QXmlStreamReaderPrivate *self,
    const QtPrivate::XmlStringRef *value) {
  self->qualifiedName = *value;
}

//  reads the data member XmlStringRef QXmlStreamReaderPrivate::name
extern "C" Q_DECL_EXPORT
QtPrivate::XmlStringRef *ritual_get_23QXmlStreamReaderPrivate4name(
    QXmlStreamReaderPrivate *self) {
  return &self->name;
}

//  writes the data member XmlStringRef QXmlStreamReaderPrivate::name
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate4name(
    QXmlStreamReaderPrivate *self,
    const QtPrivate::XmlStringRef *value) {
  self->name = *value;
}

//  reads the data member XmlStringRef
//      QXmlStreamReaderPrivate::processingInstructionTarget
extern "C" Q_DECL_EXPORT
QtPrivate::XmlStringRef *ritual_get_23QXmlStreamReaderPrivate27processingInstructionTarget(
    QXmlStreamReaderPrivate *self) {
  return &self->processingInstructionTarget;
}

//  writes the data member XmlStringRef
//      QXmlStreamReaderPrivate::processingInstructionTarget
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate27processingInstructionTarget(
    QXmlStreamReaderPrivate *self,
    const QtPrivate::XmlStringRef *value) {
  self->processingInstructionTarget = *value;
}

//  reads the data member XmlStringRef
//      QXmlStreamReaderPrivate::processingInstructionData
extern "C" Q_DECL_EXPORT
QtPrivate::XmlStringRef *ritual_get_23QXmlStreamReaderPrivate25processingInstructionData(
    QXmlStreamReaderPrivate *self) {
  return &self->processingInstructionData;
}

//  writes the data member XmlStringRef
//      QXmlStreamReaderPrivate::processingInstructionData
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate25processingInstructionData(
    QXmlStreamReaderPrivate *self,
    const QtPrivate::XmlStringRef *value) {
  self->processingInstructionData = *value;
}

//  reads the data member XmlStringRef QXmlStreamReaderPrivate::dtdName
extern "C" Q_DECL_EXPORT
QtPrivate::XmlStringRef *ritual_get_23QXmlStreamReaderPrivate7dtdName(
    QXmlStreamReaderPrivate *self) {
  return &self->dtdName;
}

//  writes the data member XmlStringRef QXmlStreamReaderPrivate::dtdName
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate7dtdName(
    QXmlStreamReaderPrivate *self,
    const QtPrivate::XmlStringRef *value) {
  self->dtdName = *value;
}

//  reads the data member XmlStringRef QXmlStreamReaderPrivate::dtdPublicId
extern "C" Q_DECL_EXPORT
QtPrivate::XmlStringRef *ritual_get_23QXmlStreamReaderPrivate11dtdPublicId(
    QXmlStreamReaderPrivate *self) {
  return &self->dtdPublicId;
}

//  writes the data member XmlStringRef QXmlStreamReaderPrivate::dtdPublicId
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate11dtdPublicId(
    QXmlStreamReaderPrivate *self,
    const QtPrivate::XmlStringRef *value) {
  self->dtdPublicId = *value;
}

//  reads the data member XmlStringRef QXmlStreamReaderPrivate::dtdSystemId
extern "C" Q_DECL_EXPORT
QtPrivate::XmlStringRef *ritual_get_23QXmlStreamReaderPrivate11dtdSystemId(
    QXmlStreamReaderPrivate *self) {
  return &self->dtdSystemId;
}

//  writes the data member XmlStringRef QXmlStreamReaderPrivate::dtdSystemId
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate11dtdSystemId(
    QXmlStreamReaderPrivate *self,
    const QtPrivate::XmlStringRef *value) {
  self->dtdSystemId = *value;
}

//  reads the data member XmlStringRef
//      QXmlStreamReaderPrivate::documentVersion
extern "C" Q_DECL_EXPORT
QtPrivate::XmlStringRef *ritual_get_23QXmlStreamReaderPrivate15documentVersion(
    QXmlStreamReaderPrivate *self) {
  return &self->documentVersion;
}

//  writes the data member XmlStringRef
//      QXmlStreamReaderPrivate::documentVersion
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate15documentVersion(
    QXmlStreamReaderPrivate *self,
    const QtPrivate::XmlStringRef *value) {
  self->documentVersion = *value;
}

//  reads the data member XmlStringRef
//      QXmlStreamReaderPrivate::documentEncoding
extern "C" Q_DECL_EXPORT
QtPrivate::XmlStringRef *ritual_get_23QXmlStreamReaderPrivate16documentEncoding(
    QXmlStreamReaderPrivate *self) {
  return &self->documentEncoding;
}

//  writes the data member XmlStringRef
//      QXmlStreamReaderPrivate::documentEncoding
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate16documentEncoding(
    QXmlStreamReaderPrivate *self,
    const QtPrivate::XmlStringRef *value) {
  self->documentEncoding = *value;
}

//  reads the data member uint QXmlStreamReaderPrivate::isEmptyElement
extern "C" Q_DECL_EXPORT
uint ritual_get_23QXmlStreamReaderPrivate14isEmptyElement(
    QXmlStreamReaderPrivate *self) {
  return self->isEmptyElement;
}

//  writes the data member uint QXmlStreamReaderPrivate::isEmptyElement
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate14isEmptyElement(
    QXmlStreamReaderPrivate *self,
    uint value) {
  self->isEmptyElement = value;
}

//  reads the data member uint QXmlStreamReaderPrivate::isWhitespace
extern "C" Q_DECL_EXPORT
uint ritual_get_23QXmlStreamReaderPrivate12isWhitespace(
    QXmlStreamReaderPrivate *self) {
  return self->isWhitespace;
}

//  writes the data member uint QXmlStreamReaderPrivate::isWhitespace
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate12isWhitespace(
    QXmlStreamReaderPrivate *self,
    uint value) {
  self->isWhitespace = value;
}

//  reads the data member uint QXmlStreamReaderPrivate::isCDATA
extern "C" Q_DECL_EXPORT
uint ritual_get_23QXmlStreamReaderPrivate7isCDATA(
    QXmlStreamReaderPrivate *self) {
  return self->isCDATA;
}

//  writes the data member uint QXmlStreamReaderPrivate::isCDATA
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate7isCDATA(
    QXmlStreamReaderPrivate *self,
    uint value) {
  self->isCDATA = value;
}

//  reads the data member uint QXmlStreamReaderPrivate::standalone
extern "C" Q_DECL_EXPORT
uint ritual_get_23QXmlStreamReaderPrivate10standalone(
    QXmlStreamReaderPrivate *self) {
  return self->standalone;
}

//  writes the data member uint QXmlStreamReaderPrivate::standalone
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate10standalone(
    QXmlStreamReaderPrivate *self,
    uint value) {
  self->standalone = value;
}

//  reads the data member uint
//      QXmlStreamReaderPrivate::hasCheckedStartDocument
extern "C" Q_DECL_EXPORT
uint ritual_get_23QXmlStreamReaderPrivate23hasCheckedStartDocument(
    QXmlStreamReaderPrivate *self) {
  return self->hasCheckedStartDocument;
}

//  writes the data member uint
//      QXmlStreamReaderPrivate::hasCheckedStartDocument
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate23hasCheckedStartDocument(
    QXmlStreamReaderPrivate *self,
    uint value) {
  self->hasCheckedStartDocument = value;
}

//  reads the data member uint QXmlStreamReaderPrivate::normalizeLiterals
extern "C" Q_DECL_EXPORT
uint ritual_get_23QXmlStreamReaderPrivate17normalizeLiterals(
    QXmlStreamReaderPrivate *self) {
  return self->normalizeLiterals;
}

//  writes the data member uint QXmlStreamReaderPrivate::normalizeLiterals
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate17normalizeLiterals(
    QXmlStreamReaderPrivate *self,
    uint value) {
  self->normalizeLiterals = value;
}

//  reads the data member uint QXmlStreamReaderPrivate::hasSeenTag
extern "C" Q_DECL_EXPORT
uint ritual_get_23QXmlStreamReaderPrivate10hasSeenTag(
    QXmlStreamReaderPrivate *self) {
  return self->hasSeenTag;
}

//  writes the data member uint QXmlStreamReaderPrivate::hasSeenTag
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate10hasSeenTag(
    QXmlStreamReaderPrivate *self,
    uint value) {
  self->hasSeenTag = value;
}

//  reads the data member uint QXmlStreamReaderPrivate::inParseEntity
extern "C" Q_DECL_EXPORT
uint ritual_get_23QXmlStreamReaderPrivate13inParseEntity(
    QXmlStreamReaderPrivate *self) {
  return self->inParseEntity;
}

//  writes the data member uint QXmlStreamReaderPrivate::inParseEntity
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate13inParseEntity(
    QXmlStreamReaderPrivate *self,
    uint value) {
  self->inParseEntity = value;
}

//  reads the data member uint
//      QXmlStreamReaderPrivate::referenceToUnparsedEntityDetected
extern "C" Q_DECL_EXPORT
uint ritual_get_23QXmlStreamReaderPrivate33referenceToUnparsedEntityDetected(
    QXmlStreamReaderPrivate *self) {
  return self->referenceToUnparsedEntityDetected;
}

//  writes the data member uint
//      QXmlStreamReaderPrivate::referenceToUnparsedEntityDetected
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate33referenceToUnparsedEntityDetected(
    QXmlStreamReaderPrivate *self,
    uint value) {
  self->referenceToUnparsedEntityDetected = value;
}

//  reads the data member uint
//      QXmlStreamReaderPrivate::referenceToParameterEntityDetected
extern "C" Q_DECL_EXPORT
uint ritual_get_23QXmlStreamReaderPrivate34referenceToParameterEntityDetected(
    QXmlStreamReaderPrivate *self) {
  return self->referenceToParameterEntityDetected;
}

//  writes the data member uint
//      QXmlStreamReaderPrivate::referenceToParameterEntityDetected
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate34referenceToParameterEntityDetected(
    QXmlStreamReaderPrivate *self,
    uint value) {
  self->referenceToParameterEntityDetected = value;
}

//  reads the data member uint QXmlStreamReaderPrivate::hasExternalDtdSubset
extern "C" Q_DECL_EXPORT
uint ritual_get_23QXmlStreamReaderPrivate20hasExternalDtdSubset(
    QXmlStreamReaderPrivate *self) {
  return self->hasExternalDtdSubset;
}

//  writes the data member uint QXmlStreamReaderPrivate::hasExternalDtdSubset
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate20hasExternalDtdSubset(
    QXmlStreamReaderPrivate *self,
    uint value) {
  self->hasExternalDtdSubset = value;
}

//  reads the data member uint QXmlStreamReaderPrivate::lockEncoding
extern "C" Q_DECL_EXPORT
uint ritual_get_23QXmlStreamReaderPrivate12lockEncoding(
    QXmlStreamReaderPrivate *self) {
  return self->lockEncoding;
}

//  writes the data member uint QXmlStreamReaderPrivate::lockEncoding
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate12lockEncoding(
    QXmlStreamReaderPrivate *self,
    uint value) {
  self->lockEncoding = value;
}

//  reads the data member uint QXmlStreamReaderPrivate::namespaceProcessing
extern "C" Q_DECL_EXPORT
uint ritual_get_23QXmlStreamReaderPrivate19namespaceProcessing(
    QXmlStreamReaderPrivate *self) {
  return self->namespaceProcessing;
}

//  writes the data member uint QXmlStreamReaderPrivate::namespaceProcessing
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate19namespaceProcessing(
    QXmlStreamReaderPrivate *self,
    uint value) {
  self->namespaceProcessing = value;
}

//  reads the data member uint QXmlStreamReaderPrivate::hasStandalone
extern "C" Q_DECL_EXPORT
uint ritual_get_23QXmlStreamReaderPrivate13hasStandalone(
    QXmlStreamReaderPrivate *self) {
  return self->hasStandalone;
}

//  writes the data member uint QXmlStreamReaderPrivate::hasStandalone
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate13hasStandalone(
    QXmlStreamReaderPrivate *self,
    uint value) {
  self->hasStandalone = value;
}

//  reads the data member int QXmlStreamReaderPrivate::resumeReduction
extern "C" Q_DECL_EXPORT
int ritual_get_23QXmlStreamReaderPrivate15resumeReduction(
    QXmlStreamReaderPrivate *self) {
  return self->resumeReduction;
}

//  writes the data member int QXmlStreamReaderPrivate::resumeReduction
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate15resumeReduction(
    QXmlStreamReaderPrivate *self,
    int value) {
  self->resumeReduction = value;
}

//  reads the data member qsizetype QXmlStreamReaderPrivate::tos
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_23QXmlStreamReaderPrivate3tos(
    QXmlStreamReaderPrivate *self) {
  return self->tos;
}

//  writes the data member qsizetype QXmlStreamReaderPrivate::tos
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate3tos(
    QXmlStreamReaderPrivate *self,
    qsizetype value) {
  self->tos = value;
}

//  reads the data member qsizetype QXmlStreamReaderPrivate::stack_size
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_23QXmlStreamReaderPrivate10stack_size(
    QXmlStreamReaderPrivate *self) {
  return self->stack_size;
}

//  writes the data member qsizetype QXmlStreamReaderPrivate::stack_size
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate10stack_size(
    QXmlStreamReaderPrivate *self,
    qsizetype value) {
  self->stack_size = value;
}

//  reads the data member Value * QXmlStreamReaderPrivate::sym_stack
extern "C" Q_DECL_EXPORT
QXmlStreamReaderPrivate::Value *ritual_get_23QXmlStreamReaderPrivate9sym_stack(
    QXmlStreamReaderPrivate *self) {
  return self->sym_stack;
}

//  writes the data member Value * QXmlStreamReaderPrivate::sym_stack
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate9sym_stack(
    QXmlStreamReaderPrivate *self,
    QXmlStreamReaderPrivate::Value *value) {
  self->sym_stack = value;
}

//  reads the data member QString QXmlStreamReaderPrivate::textBuffer
extern "C" Q_DECL_EXPORT
QString *ritual_get_23QXmlStreamReaderPrivate10textBuffer(
    QXmlStreamReaderPrivate *self) {
  return new QString(self->textBuffer);
}

//  writes the data member QString QXmlStreamReaderPrivate::textBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate10textBuffer(
    QXmlStreamReaderPrivate *self,
    const QString *value) {
  self->textBuffer = *value;
}

//  reads the data member short QXmlStreamReaderPrivate::token
extern "C" Q_DECL_EXPORT
short ritual_get_23QXmlStreamReaderPrivate5token(
    QXmlStreamReaderPrivate *self) {
  return self->token;
}

//  writes the data member short QXmlStreamReaderPrivate::token
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate5token(
    QXmlStreamReaderPrivate *self,
    short value) {
  self->token = value;
}

//  reads the data member uint QXmlStreamReaderPrivate::token_char
extern "C" Q_DECL_EXPORT
uint ritual_get_23QXmlStreamReaderPrivate10token_char(
    QXmlStreamReaderPrivate *self) {
  return self->token_char;
}

//  writes the data member uint QXmlStreamReaderPrivate::token_char
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate10token_char(
    QXmlStreamReaderPrivate *self,
    uint value) {
  self->token_char = value;
}

//  reads the data member QXmlStreamEntityResolver *
//      QXmlStreamReaderPrivate::entityResolver
extern "C" Q_DECL_EXPORT
QXmlStreamEntityResolver *ritual_get_23QXmlStreamReaderPrivate14entityResolver(
    QXmlStreamReaderPrivate *self) {
  return self->entityResolver;
}

//  writes the data member QXmlStreamEntityResolver *
//      QXmlStreamReaderPrivate::entityResolver
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate14entityResolver(
    QXmlStreamReaderPrivate *self,
    QXmlStreamEntityResolver *value) {
  self->entityResolver = value;
}

//  a std::optional<qsizetype> a ritual of QXmlStreamReaderPrivate gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QXmlStreamReaderPrivate__std_optional_qsizetype(
    std::optional<qsizetype> *self) {
  delete self;
}

#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#if QT_CONFIG(xmlstream)
#endif
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from src/corelib/serialization/qxmlstream.cpp, line 36, as local:qxmlstream.cpp:StreamEOF
#if QT_CONFIG(xmlstream)
constexpr uint StreamEOF = ~0U;
#endif  // QT_CONFIG(xmlstream)

//  from src/corelib/serialization/qxmlstream.cpp, line 626, as local:qxmlstream.cpp:isDecoderForEncoding
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
static bool isDecoderForEncoding(const QStringDecoder &dec, QStringDecoder::Encoding enc)
{
    if (!dec.isValid())
        return false;

    const auto decName = dec.name();
    if (!decName || !*decName) // only match when non-empty
        return false;

    const auto encName = QStringConverter::nameForEncoding(enc);
    return encName && strcmp(decName, encName) == 0;
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  from src/corelib/serialization/qxmlstream.cpp, line 1608, as local:qxmlstream.cpp:NameChar
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
enum NameChar { NameBeginning, NameNotBeginning, NotName };
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  from src/corelib/serialization/qxmlstream.cpp, line 1610, as local:qxmlstream.cpp:Begi
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
static const char Begi = static_cast<char>(NameBeginning);
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  from src/corelib/serialization/qxmlstream.cpp, line 1611, as local:qxmlstream.cpp:NtBg
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
static const char NtBg = static_cast<char>(NameNotBeginning);
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  from src/corelib/serialization/qxmlstream.cpp, line 1612, as local:qxmlstream.cpp:NotN
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
static const char NotN = static_cast<char>(NotName);
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  from src/corelib/serialization/qxmlstream.cpp, line 1614, as local:qxmlstream.cpp:nameCharTable
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
static const char nameCharTable[128] =
{
// 0x00
    NotN, NotN, NotN, NotN, NotN, NotN, NotN, NotN,
    NotN, NotN, NotN, NotN, NotN, NotN, NotN, NotN,
// 0x10
    NotN, NotN, NotN, NotN, NotN, NotN, NotN, NotN,
    NotN, NotN, NotN, NotN, NotN, NotN, NotN, NotN,
// 0x20 (0x2D is '-', 0x2E is '.')
    NotN, NotN, NotN, NotN, NotN, NotN, NotN, NotN,
    NotN, NotN, NotN, NotN, NotN, NtBg, NtBg, NotN,
// 0x30 (0x30..0x39 are '0'..'9', 0x3A is ':')
    NtBg, NtBg, NtBg, NtBg, NtBg, NtBg, NtBg, NtBg,
    NtBg, NtBg, Begi, NotN, NotN, NotN, NotN, NotN,
// 0x40 (0x41..0x5A are 'A'..'Z')
    NotN, Begi, Begi, Begi, Begi, Begi, Begi, Begi,
    Begi, Begi, Begi, Begi, Begi, Begi, Begi, Begi,
// 0x50 (0x5F is '_')
    Begi, Begi, Begi, Begi, Begi, Begi, Begi, Begi,
    Begi, Begi, Begi, NotN, NotN, NotN, NotN, Begi,
// 0x60 (0x61..0x7A are 'a'..'z')
    NotN, Begi, Begi, Begi, Begi, Begi, Begi, Begi,
    Begi, Begi, Begi, Begi, Begi, Begi, Begi, Begi,
// 0x70
    Begi, Begi, Begi, Begi, Begi, Begi, Begi, Begi,
    Begi, Begi, Begi, NotN, NotN, NotN, NotN, NotN
};
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  from src/corelib/serialization/qxmlstream.cpp, line 1642, as local:qxmlstream.cpp:fastDetermineNameChar
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
static inline NameChar fastDetermineNameChar(QChar ch)
{
    ushort uc = ch.unicode();
    if (!(uc & ~0x7f)) // uc < 128
        return static_cast<NameChar>(nameCharTable[uc]);

    QChar::Category cat = ch.category();
    // ### some these categories might be slightly wrong
    if ((cat >= QChar::Letter_Uppercase && cat <= QChar::Letter_Other)
        || cat == QChar::Number_Letter)
        return NameBeginning;
    if ((cat >= QChar::Number_DecimalDigit && cat <= QChar::Number_Other)
                || (cat >= QChar::Mark_NonSpacing && cat <= QChar::Mark_Enclosing))
        return NameNotBeginning;
    return NotName;
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  from src/corelib/serialization/qxmlstream.cpp, line 1833, as local:qxmlstream.cpp:AttributeName
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
struct AttributeName
{
    QStringView name;
    QStringView namespaceUri;

    static AttributeName fromXmlAttribute(const QXmlStreamAttribute &a, bool nsProcessing)
    {
        if (nsProcessing)
            return {a.name(), a.namespaceUri()};
        else
            return {a.qualifiedName(), a.namespaceUri()};
    }

    friend bool operator==(const AttributeName &lhs, const AttributeName &rhs) noexcept
    {
        return lhs.name == rhs.name
            && lhs.namespaceUri == rhs.namespaceUri;
    }
    friend size_t qHash(const AttributeName &key, size_t seed = 0) noexcept
    {
        return qHashMulti(seed,
                          key.name,
                          key.namespaceUri);
    }
};
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  from src/corelib/serialization/qxmlstream.cpp, line 4437, as local:qxmlstream.cpp:isTokenAllowedInContext
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
//  (for every system: its '#if' asks for the compiler, not the system)
static constexpr bool isTokenAllowedInContext(QXmlStreamReader::TokenType type,
                                               QXmlStreamReaderPrivate::XmlContext ctxt)
{
    switch (type) {
    case QXmlStreamReader::StartDocument:
    case QXmlStreamReader::DTD:
        return ctxt == QXmlStreamReaderPrivate::XmlContext::Prolog;

    case QXmlStreamReader::StartElement:
    case QXmlStreamReader::EndElement:
    case QXmlStreamReader::Characters:
    case QXmlStreamReader::EntityReference:
    case QXmlStreamReader::EndDocument:
        return ctxt == QXmlStreamReaderPrivate::XmlContext::Body;

    case QXmlStreamReader::Comment:
    case QXmlStreamReader::ProcessingInstruction:
        return true;

    case QXmlStreamReader::NoToken:
    case QXmlStreamReader::Invalid:
        return false;
    }

    // GCC 8.x does not treat __builtin_unreachable() as constexpr
#if !defined(Q_CC_GNU_ONLY) || (Q_CC_GNU >= 900)
    Q_UNREACHABLE_RETURN(false);
#else
    return false;
#endif
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  from src/corelib/serialization/qxmlstream.cpp, line 1008, as _ZN25QXmlStreamPrivateTagStackC2Ev
#if QT_CONFIG(xmlstream)
inline QXmlStreamPrivateTagStack::QXmlStreamPrivateTagStack()
{
    tagStack.reserve(16);
    tagStackStringStorageSize = 0;
    NamespaceDeclaration &namespaceDeclaration = namespaceDeclarations.push();
    namespaceDeclaration.namespaceUri = addToStringStorage(u"http://www.w3.org/XML/1998/namespace");
    namespaceDeclaration.prefix = addToStringStorage(u"xml");
    initialTagStackStringStorageSize = tagStackStringStorageSize;
    tagsDone = false;
}
#endif  // QT_CONFIG(xmlstream)

//  from src/corelib/serialization/qxmlstream.cpp, line 1021, as _ZN23QXmlStreamReaderPrivateC1EP16QXmlStreamReader
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
inline QXmlStreamReaderPrivate::QXmlStreamReaderPrivate(QXmlStreamReader *q)
    :q_ptr(q)
{
    device = nullptr;
    deleteDevice = false;
    stack_size = 64;
    sym_stack = nullptr;
    state_stack = nullptr;
    reallocateStack();
    entityResolver = nullptr;
    init();
#define ADD_PREDEFINED(n, v) \
    do { \
        Entity e = Entity::createLiteral(n##_L1, v##_L1); \
        entityHash.insert(qToStringViewIgnoringNull(e.name), std::move(e)); \
    } while (false)
    ADD_PREDEFINED("lt", "<");
    ADD_PREDEFINED("gt", ">");
    ADD_PREDEFINED("amp", "&");
    ADD_PREDEFINED("apos", "'");
    ADD_PREDEFINED("quot", "\"");
#undef ADD_PREDEFINED
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  from src/corelib/serialization/qxmlstream.cpp, line 525, as _ZN23QXmlStreamReaderPrivate22appendDataWithEncodingERK10QByteArrayN16QStringConverter8EncodingE
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
inline void QXmlStreamReaderPrivate::appendDataWithEncoding(const QByteArray &data,
                                                     QStringDecoder::Encoding enc)
{
    if (data.isEmpty())
        return;
    // Joining the buffers might be useful for a stateful decoder, or when
    // e == System, meaning that we have to try to guess the decoder
    if (!dataInfo.empty()) {
        auto &last = dataInfo.last();
        if (last.encoding == enc) {
            last.buffer.append(data);
            return;
        }
    }
    dataInfo.emplace_back(data, enc);
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  from src/corelib/serialization/qxmlstream.cpp, line 4476, as _ZN23QXmlStreamReaderPrivate12isValidTokenEN16QXmlStreamReader9TokenTypeE
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
inline bool QXmlStreamReaderPrivate::isValidToken(QXmlStreamReader::TokenType type)
{
    // Don't change currentContext, if Invalid or NoToken occur in the prolog
    if (type == QXmlStreamReader::Invalid || type == QXmlStreamReader::NoToken)
        return false;

    // If a token type gets rejected in the body, there is no recovery
    const bool result = isTokenAllowedInContext(type, currentContext);
    if (result || currentContext == XmlContext::Body)
        return result;

    // First non-Prolog token observed => switch context to body and check again.
    currentContext = XmlContext::Body;
    return isTokenAllowedInContext(type, currentContext);
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  from src/corelib/serialization/qxmlstream.cpp, line 2077, as _ZN23QXmlStreamReaderPrivate13startDocumentEv
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
inline void QXmlStreamReaderPrivate::startDocument()
{
    QString err;
    if (documentVersion != "1.0"_L1) {
        if (documentVersion.view().contains(u' '))
            err = QXmlStream::tr("Invalid XML version string.");
        else
            err = QXmlStream::tr("Unsupported XML version.");
    }
    qsizetype n = attributeStack.size();

    /* We use this bool to ensure that the pesudo attributes are in the
     * proper order:
     *
     * [23]     XMLDecl     ::=     '<?xml' VersionInfo EncodingDecl? SDDecl? S? '?>' */

    for (qsizetype i = 0; err.isNull() && i < n; ++i) {
        Attribute &attrib = attributeStack[i];
        XmlStringRef prefix(symPrefix(attrib.key));
        XmlStringRef key(symString(attrib.key));
        XmlStringRef value(symString(attrib.value));

        if (prefix.isEmpty() && key == "encoding"_L1) {
            documentEncoding = value;

            if (hasStandalone)
                err = QXmlStream::tr("The standalone pseudo attribute must appear after the encoding.");
            if (!QXmlUtils::isEncName(value))
                err = QXmlStream::tr("%1 is an invalid encoding name.").arg(value);
            else {
                QByteArray enc = value.toString().toUtf8();
                if (!lockEncoding) {
                    decoder = QStringDecoder(enc.constData());
                    if (!decoder.isValid()) {
                        // Raise an error only if the data was not already processed
                        // by the chunk decoder. Otherwise simply fall back to
                        // UTF-8 for backwards compatibility
                        if (!chunkDecoder.isValid() || chunkDecoder.hasError())
                            err = QXmlStream::tr("Encoding %1 is unsupported").arg(value);
                        else
                            decoder = QStringDecoder(QStringDecoder::Utf8);
                    } else if (!rawReadBuffer.isEmpty() && nbytesread) {
                        // Try to decode with the newly-determined encoding.
                        // If the decoding is successful, consider it as a
                        // better match for the decoded data.
                        // That is only applicable if the previous chunk had
                        // unspecified (i.e. System) encoding.
                        QString buf = decoder(QByteArrayView(rawReadBuffer).first(nbytesread));
                        if (!decoder.hasError())
                            readBuffer = std::move(buf);
                    }
                }
            }
        } else if (prefix.isEmpty() && key == "standalone"_L1) {
            hasStandalone = true;
            if (value == "yes"_L1)
                standalone = true;
            else if (value == "no"_L1)
                standalone = false;
            else
                err = QXmlStream::tr("Standalone accepts only yes or no.");
        } else {
            err = QXmlStream::tr("Invalid attribute in XML declaration: %1 = %2").arg(key).arg(value);
        }
    }

    if (!err.isNull())
        raiseWellFormedError(err);
    attributeStack.clear();
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  from src/corelib/serialization/qxmlstream.cpp, line 2227, as _ZN23QXmlStreamReaderPrivate6resumeEi
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
inline void QXmlStreamReaderPrivate::resume(int rule) {
    resumeReduction = rule;
    if (error == QXmlStreamReader::NoError)
        raiseError(QXmlStreamReader::PrematureEndOfDocumentError);
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  from src/corelib/serialization/qxmlstream.cpp, line 1149, as _ZN23QXmlStreamReaderPrivate20filterCarriageReturnEv
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
inline uint QXmlStreamReaderPrivate::filterCarriageReturn()
{
    uint peekc = peekChar();
    if (peekc == '\n') {
        if (putStack.size())
            putStack.pop();
        else
            ++readBufferPos;
        return peekc;
    }
    if (peekc == StreamEOF) {
        putChar('\r');
        return 0;
    }
    return '\n';
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  from src/corelib/serialization/qxmlstream.cpp, line 1170, as _ZN23QXmlStreamReaderPrivate7getCharEv
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
inline uint QXmlStreamReaderPrivate::getChar()
{
    uint c;
    if (putStack.size()) {
        c = atEnd ? StreamEOF : putStack.pop();
    } else {
        if (readBufferPos < readBuffer.size())
            c = readBuffer.at(readBufferPos++).unicode();
        else
            c = getChar_helper();
    }

    return c;
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  from src/corelib/serialization/qxmlstream.cpp, line 1185, as _ZN23QXmlStreamReaderPrivate8peekCharEv
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
inline uint QXmlStreamReaderPrivate::peekChar()
{
    uint c;
    if (putStack.size()) {
        c = putStack.top();
    } else if (readBufferPos < readBuffer.size()) {
        c = readBuffer.at(readBufferPos).unicode();
    } else {
        if ((c = getChar_helper()) != StreamEOF)
            --readBufferPos;
    }

    return c;
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  from src/corelib/serialization/qxmlstream.cpp, line 1723, as _ZN23QXmlStreamReaderPrivate14getChar_helperEv
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
inline uint QXmlStreamReaderPrivate::getChar_helper()
{
    constexpr qsizetype BUFFER_SIZE = 8192;
    characterOffset += readBufferPos;
    readBufferPos = 0;
    if (readBuffer.size())
        readBuffer.resize(0);
    if (decoder.isValid())
        nbytesread = 0;

    auto tryDecodeWithGlobalDecoder = [this]() -> bool {
        if (!decoder.isValid()) {
            // Need 4 bytes: three for BOM (EF BB BF) plus one for the UTF-8 codec
            if (nbytesread < 4) {
                atEnd = true;
                return false;
            }
            auto encoding = QStringDecoder::encodingForData(rawReadBuffer, u'<');
            if (!encoding) // assume utf-8
                encoding = QStringDecoder::Utf8;
            decoder = QStringDecoder(*encoding);
        }

        readBuffer = decoder(QByteArrayView(rawReadBuffer).first(nbytesread));

        if (lockEncoding && decoder.hasError()) {
            readBuffer.clear();
            return false;
        }

        return true;
    };

    if (device) {
        rawReadBuffer.resize(BUFFER_SIZE);
        qint64 nbytesreadOrMinus1 = device->read(rawReadBuffer.data() + nbytesread, BUFFER_SIZE - nbytesread);
        nbytesread += qMax(nbytesreadOrMinus1, qint64{0});

        if (!nbytesread) {
            atEnd = true;
            return StreamEOF;
        }

        if (!tryDecodeWithGlobalDecoder())
            return StreamEOF;
    } else if (dataInfo.empty()) {
        atEnd = true;
        return StreamEOF;
    } else {
        const BufferAndEncoding bufAndEnc = dataInfo.takeFirst();

        // Use global decoder if the encoding is not set explicitly.
        // Here we'll use rawReadBuffer to cache the data from the previous
        // chunk with unknown encoding. We need to do it because the size
        // of the previous chunk might be too small, and we need to wait
        // for more data before we can determine the encoding.
        if (bufAndEnc.encoding == QStringDecoder::System) {
            if (nbytesread)
                rawReadBuffer += bufAndEnc.buffer;
            else
                rawReadBuffer = bufAndEnc.buffer;
            nbytesread = rawReadBuffer.size();

            if (!tryDecodeWithGlobalDecoder()) {
                // try decoding with the previous chunk decoder
                bool hasError = true;
                if (chunkDecoder.isValid() && !chunkDecoder.hasError()) {
                    readBuffer = chunkDecoder(QByteArrayView(rawReadBuffer).first(nbytesread));
                    hasError = chunkDecoder.hasError();
                }
                if (hasError) {
                    raiseWellFormedError(
                            QXmlStream::tr("Encountered incorrectly encoded content."));
                    return StreamEOF;
                }
            }
        } else {
            if (!isDecoderForEncoding(chunkDecoder, bufAndEnc.encoding))
                chunkDecoder = QStringDecoder(bufAndEnc.encoding);
            readBuffer = chunkDecoder(bufAndEnc.buffer);
        }
    }

    readBuffer.reserve(1); // keep capacity when calling resize() next time

    if (readBufferPos < readBuffer.size()) {
        ushort c = readBuffer.at(readBufferPos++).unicode();
        return c;
    }

    atEnd = true;
    return StreamEOF;
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  from src/corelib/serialization/qxmlstream.cpp, line 1212, as _ZN23QXmlStreamReaderPrivate9scanUntilEPKcs
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
inline bool QXmlStreamReaderPrivate::scanUntil(const char *str, short tokenToInject)
{
    const qsizetype pos = textBuffer.size();
    const auto oldLineNumber = lineNumber;

    uint c;
    while ((c = getChar()) != StreamEOF) {
        /* First, we do the validation & normalization. */
        switch (c) {
        case '\r':
            if ((c = filterCarriageReturn()) == 0)
                break;
            Q_FALLTHROUGH();
        case '\n':
            ++lineNumber;
            lastLineStart = characterOffset + readBufferPos;
            Q_FALLTHROUGH();
        case '\t':
            textBuffer += QChar(c);
            continue;
        default:
            if (c < 0x20 || (c > 0xFFFD && c < 0x10000) || c > QChar::LastValidCodePoint ) {
                raiseWellFormedError(QXmlStream::tr("Invalid XML character."));
                lineNumber = oldLineNumber;
                return false;
            }
            textBuffer += QChar(c);
        }


        /* Second, attempt to lookup str. */
        if (c == uint(*str)) {
            if (!*(str + 1)) {
                if (tokenToInject >= 0)
                    injectToken(tokenToInject);
                return true;
            } else {
                if (scanString(str + 1, tokenToInject, false))
                    return true;
            }
        }
    }
    putString(textBuffer, pos);
    textBuffer.resize(pos);
    lineNumber = oldLineNumber;
    return false;
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  from src/corelib/serialization/qxmlstream.cpp, line 1260, as _ZN23QXmlStreamReaderPrivate10scanStringEPKcsb
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
inline bool QXmlStreamReaderPrivate::scanString(const char *str, short tokenToInject, bool requireSpace)
{
    qsizetype n = 0;
    while (str[n]) {
        uint c = getChar();
        if (c != ushort(str[n])) {
            if (c != StreamEOF)
                putChar(c);
            while (n--) {
                putChar(ushort(str[n]));
            }
            return false;
        }
        ++n;
    }
    textBuffer += QLatin1StringView(str, n);
    if (requireSpace) {
        const qsizetype s = fastScanSpace();
        if (!s || atEnd) {
            qsizetype pos = textBuffer.size() - n - s;
            putString(textBuffer, pos);
            textBuffer.resize(pos);
            return false;
        }
    }
    if (tokenToInject >= 0)
        injectToken(tokenToInject);
    return true;
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  from src/corelib/serialization/qxmlstream.cpp, line 1389, as _ZN23QXmlStreamReaderPrivate22fastScanLiteralContentEv
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
inline qsizetype QXmlStreamReaderPrivate::fastScanLiteralContent()
{
    qsizetype n = 0;
    uint c;
    while ((c = getChar()) != StreamEOF) {
        switch (ushort(c)) {
        case 0xfffe:
        case 0xffff:
        case 0:
            /* The putChar() call is necessary so the parser re-gets
             * the character from the input source, when raising an error. */
            putChar(c);
            return n;
        case '\r':
            if (filterCarriageReturn() == 0)
                return n;
            Q_FALLTHROUGH();
        case '\n':
            ++lineNumber;
            lastLineStart = characterOffset + readBufferPos;
            Q_FALLTHROUGH();
        case ' ':
        case '\t':
            if (normalizeLiterals)
                textBuffer += u' ';
            else
                textBuffer += QChar(c);
            ++n;
            break;
        case '&':
        case '<':
        case '\"':
        case '\'':
            if (!(c & 0xff0000)) {
                putChar(c);
                return n;
            }
            Q_FALLTHROUGH();
        default:
            if (c < 0x20) {
                putChar(c);
                return n;
            }
            textBuffer += QChar(ushort(c));
            ++n;
        }
    }
    return n;
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  from src/corelib/serialization/qxmlstream.cpp, line 1439, as _ZN23QXmlStreamReaderPrivate13fastScanSpaceEv
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
inline qsizetype QXmlStreamReaderPrivate::fastScanSpace()
{
    qsizetype n = 0;
    uint c;
    while ((c = getChar()) != StreamEOF) {
        switch (c) {
        case '\r':
            if ((c = filterCarriageReturn()) == 0)
                return n;
            Q_FALLTHROUGH();
        case '\n':
            ++lineNumber;
            lastLineStart = characterOffset + readBufferPos;
            Q_FALLTHROUGH();
        case ' ':
        case '\t':
            textBuffer += QChar(c);
            ++n;
            break;
        default:
            putChar(c);
            return n;
        }
    }
    return n;
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  from src/corelib/serialization/qxmlstream.cpp, line 1472, as _ZN23QXmlStreamReaderPrivate23fastScanContentCharListEv
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
inline qsizetype QXmlStreamReaderPrivate::fastScanContentCharList()
{
    qsizetype n = 0;
    uint c;
    while ((c = getChar()) != StreamEOF) {
        switch (ushort(c)) {
        case 0xfffe:
        case 0xffff:
        case 0:
            putChar(c);
            return n;
        case ']': {
            isWhitespace = false;
            const qsizetype pos = textBuffer.size();
            textBuffer += QChar(ushort(c));
            ++n;
            while ((c = getChar()) == ']') {
                textBuffer += QChar(ushort(c));
                ++n;
            }
            if (c == StreamEOF) {
                putString(textBuffer, pos);
                textBuffer.resize(pos);
            } else if (c == '>' && textBuffer.at(textBuffer.size() - 2) == u']') {
                raiseWellFormedError(QXmlStream::tr("Sequence ']]>' not allowed in content."));
            } else {
                putChar(c);
                break;
            }
            return n;
        } break;
        case '\r':
            if ((c = filterCarriageReturn()) == 0)
                return n;
            Q_FALLTHROUGH();
        case '\n':
            ++lineNumber;
            lastLineStart = characterOffset + readBufferPos;
            Q_FALLTHROUGH();
        case ' ':
        case '\t':
            textBuffer += QChar(ushort(c));
            ++n;
            break;
        case '&':
        case '<':
            if (!(c & 0xff0000)) {
                putChar(c);
                return n;
            }
            Q_FALLTHROUGH();
        default:
            if (c < 0x20) {
                putChar(c);
                return n;
            }
            isWhitespace = false;
            textBuffer += QChar(ushort(c));
            ++n;
        }
    }
    return n;
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  from src/corelib/serialization/qxmlstream.cpp, line 1537, as _ZN23QXmlStreamReaderPrivate12fastScanNameEPNS_5ValueE
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
inline std::optional<qsizetype> QXmlStreamReaderPrivate::fastScanName(Value *val)
{
    qsizetype n = 0;
    uint c;
    while ((c = getChar()) != StreamEOF) {
        if (n >= 4096) {
            // This is too long to be a sensible name, and
            // can exhaust memory, or the range of decltype(*prefix)
            raiseNamePrefixTooLongError();
            return std::nullopt;
        }
        switch (c) {
        case '\n':
        case ' ':
        case '\t':
        case '\r':
        case '&':
        case '#':
        case '\'':
        case '\"':
        case '<':
        case '>':
        case '[':
        case ']':
        case '=':
        case '%':
        case '/':
        case ';':
        case '?':
        case '!':
        case '^':
        case '|':
        case ',':
        case '(':
        case ')':
        case '+':
        case '*':
            putChar(c);
            if (val && val->prefix == n + 1) {
                val->prefix = 0;
                putChar(':');
                --n;
            }
            return n;
        case ':':
            if (val) {
                if (val->prefix == 0) {
                    val->prefix = qint16(n + 2);
                } else { // only one colon allowed according to the namespace spec.
                    putChar(c);
                    return n;
                }
            } else {
                putChar(c);
                return n;
            }
            Q_FALLTHROUGH();
        default:
            textBuffer += QChar(ushort(c));
            ++n;
        }
    }

    if (val)
        val->prefix = 0;
    qsizetype pos = textBuffer.size() - n;
    putString(textBuffer, pos);
    textBuffer.resize(pos);
    return 0;
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  from src/corelib/serialization/qxmlstream.cpp, line 1659, as _ZN23QXmlStreamReaderPrivate15fastScanNMTOKENEv
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
inline qsizetype QXmlStreamReaderPrivate::fastScanNMTOKEN()
{
    qsizetype n = 0;
    uint c;
    while ((c = getChar()) != StreamEOF) {
        if (fastDetermineNameChar(QChar(c)) == NotName) {
            putChar(c);
            return n;
        } else {
            ++n;
            textBuffer += QChar(c);
        }
    }

    qsizetype pos = textBuffer.size() - n;
    putString(textBuffer, pos);
    textBuffer.resize(pos);

    return n;
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  -----------------------------------------------------------------------

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
//  QXmlStreamReaderPrivate::QXmlStreamReaderPrivate(QXmlStreamReader *q)
extern "C" Q_DECL_EXPORT
QXmlStreamReaderPrivate *ritual_ZN23QXmlStreamReaderPrivateC1EP16QXmlStreamReader(
    QXmlStreamReader *q) {
  return new QXmlStreamReaderPrivate(q);
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
//  bool QXmlStreamReaderPrivate::isValidToken(QXmlStreamReader::TokenType
//      type)
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QXmlStreamReaderPrivate12isValidTokenEN16QXmlStreamReader9TokenTypeE(
    QXmlStreamReaderPrivate *self,
    QXmlStreamReader::TokenType type) {
  return self->isValidToken(type);
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
//  void QXmlStreamReaderPrivate::startDocument()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlStreamReaderPrivate13startDocumentEv(
    QXmlStreamReaderPrivate *self) {
  self->startDocument();
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
//  void QXmlStreamReaderPrivate::resume(int rule)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlStreamReaderPrivate6resumeEi(
    QXmlStreamReaderPrivate *self,
    int rule) {
  self->resume(rule);
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
//  uint QXmlStreamReaderPrivate::filterCarriageReturn()
extern "C" Q_DECL_EXPORT
uint ritual_ZN23QXmlStreamReaderPrivate20filterCarriageReturnEv(
    QXmlStreamReaderPrivate *self) {
  return self->filterCarriageReturn();
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
//  uint QXmlStreamReaderPrivate::getChar()
extern "C" Q_DECL_EXPORT
uint ritual_ZN23QXmlStreamReaderPrivate7getCharEv(
    QXmlStreamReaderPrivate *self) {
  return self->getChar();
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
//  uint QXmlStreamReaderPrivate::peekChar()
extern "C" Q_DECL_EXPORT
uint ritual_ZN23QXmlStreamReaderPrivate8peekCharEv(
    QXmlStreamReaderPrivate *self) {
  return self->peekChar();
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
//  uint QXmlStreamReaderPrivate::getChar_helper()
extern "C" Q_DECL_EXPORT
uint ritual_ZN23QXmlStreamReaderPrivate14getChar_helperEv(
    QXmlStreamReaderPrivate *self) {
  return self->getChar_helper();
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
//  bool QXmlStreamReaderPrivate::scanUntil(const char *str, short
//      tokenToInject)
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QXmlStreamReaderPrivate9scanUntilEPKcs(
    QXmlStreamReaderPrivate *self,
    const char *str,
    short tokenToInject) {
  return self->scanUntil(str, tokenToInject);
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
//  bool QXmlStreamReaderPrivate::scanString(const char *str, short
//      tokenToInject, bool requireSpace)
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QXmlStreamReaderPrivate10scanStringEPKcsb(
    QXmlStreamReaderPrivate *self,
    const char *str,
    short tokenToInject,
    bool requireSpace) {
  return self->scanString(str, tokenToInject, requireSpace);
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
//  qsizetype QXmlStreamReaderPrivate::fastScanLiteralContent()
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN23QXmlStreamReaderPrivate22fastScanLiteralContentEv(
    QXmlStreamReaderPrivate *self) {
  return self->fastScanLiteralContent();
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
//  qsizetype QXmlStreamReaderPrivate::fastScanSpace()
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN23QXmlStreamReaderPrivate13fastScanSpaceEv(
    QXmlStreamReaderPrivate *self) {
  return self->fastScanSpace();
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
//  qsizetype QXmlStreamReaderPrivate::fastScanContentCharList()
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN23QXmlStreamReaderPrivate23fastScanContentCharListEv(
    QXmlStreamReaderPrivate *self) {
  return self->fastScanContentCharList();
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
//  qsizetype QXmlStreamReaderPrivate::fastScanNMTOKEN()
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN23QXmlStreamReaderPrivate15fastScanNMTOKENEv(
    QXmlStreamReaderPrivate *self) {
  return self->fastScanNMTOKEN();
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
//  void QXmlStreamReaderPrivate::appendDataWithEncoding(const QByteArray
//      &data, QStringDecoder::Encoding enc)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlStreamReaderPrivate22appendDataWithEncodingERK10QByteArrayN16QStringConverter8EncodingE(
    QXmlStreamReaderPrivate *self,
    const QByteArray *data,
    QStringDecoder::Encoding enc) {
  self->appendDataWithEncoding(*data, enc);
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
//  std::optional<qsizetype> QXmlStreamReaderPrivate::fastScanName(Value
//      *val)
extern "C" Q_DECL_EXPORT
long long *ritual_ZN23QXmlStreamReaderPrivate12fastScanNameEPNS_5ValueE(
    QXmlStreamReaderPrivate *self,
    QXmlStreamReaderPrivate::Value *val) {
  static thread_local long long held;
  return [](const std::optional<qsizetype> &given) -> long long * {
    if (!given) return nullptr;
    held = static_cast<long long>(*given);
    return &held;
  }(
      self->fastScanName(
          val));
}
#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  void QXmlStreamReaderPrivate::setType(const QXmlStreamReader::TokenType
//      t)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlStreamReaderPrivate7setTypeEN16QXmlStreamReader9TokenTypeE(
    QXmlStreamReaderPrivate *self,
    const QXmlStreamReader::TokenType *t) {
  self->setType(*t);
}

#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)

//  the QMetaType of QXmlStreamReaderPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QXmlStreamReaderPrivate() {
  return new QMetaType(QMetaType::fromType<QXmlStreamReaderPrivate>());
}

#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)
