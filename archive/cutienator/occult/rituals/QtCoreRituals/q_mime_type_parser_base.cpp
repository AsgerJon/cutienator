//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qmimetypeparser_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qmimetypeparser_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstringview.h>
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qmimeglobpattern_p.h>
#include <QtCore/private/qmimemagicrulematcher_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qmimetypeparser_p.h>
#include <QtCore/private/qmimetype_p.h>
#include <QtCore/private/qmimemagicrulematcher_p.h>
#include <QtCore/QCoreApplication>
#include <QtCore/QDebug>
#include <QtCore/QDir>
#include <QtCore/QXmlStreamReader>
#include <QtCore/QXmlStreamWriter>
#include <QtCore/QStack>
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

//  from src/corelib/mimetypes/qmimetypeparser.cpp, line 24, as local:qmimetypeparser.cpp:mimeInfoTagC
static const char mimeInfoTagC[] = "mime-info";

//  from src/corelib/mimetypes/qmimetypeparser.cpp, line 25, as local:qmimetypeparser.cpp:mimeTypeTagC
static const char mimeTypeTagC[] = "mime-type";

//  from src/corelib/mimetypes/qmimetypeparser.cpp, line 26, as local:qmimetypeparser.cpp:mimeTypeAttributeC
static const char mimeTypeAttributeC[] = "type";

//  from src/corelib/mimetypes/qmimetypeparser.cpp, line 31, as local:qmimetypeparser.cpp:nameAttributeC
static const char nameAttributeC[] = "name";

//  from src/corelib/mimetypes/qmimetypeparser.cpp, line 76, as _ZN19QMimeTypeParserBaseD2Ev
inline QMimeTypeParserBase::~QMimeTypeParserBase()
    = default;

//  from src/corelib/mimetypes/qmimetypeparser.cpp, line 137, as _ZN19QMimeTypeParserBase11parseNumberE11QStringViewPiP7QString
inline bool QMimeTypeParserBase::parseNumber(QStringView n, int *target, QString *errorMessage)
{
    bool ok;
    *target = n.toInt(&ok);
    if (Q_UNLIKELY(!ok)) {
        if (errorMessage)
            *errorMessage = "Not a number '"_L1 + n + "'."_L1;
        return false;
    }
    return true;
}

//  from src/corelib/mimetypes/qmimetypeparser.cpp, line 27, as local:qmimetypeparser.cpp:subClassTagC
static const char subClassTagC[] = "sub-class-of";

//  from src/corelib/mimetypes/qmimetypeparser.cpp, line 28, as local:qmimetypeparser.cpp:commentTagC
static const char commentTagC[] = "comment";

//  from src/corelib/mimetypes/qmimetypeparser.cpp, line 29, as local:qmimetypeparser.cpp:genericIconTagC
static const char genericIconTagC[] = "generic-icon";

//  from src/corelib/mimetypes/qmimetypeparser.cpp, line 30, as local:qmimetypeparser.cpp:iconTagC
static const char iconTagC[] = "icon";

//  from src/corelib/mimetypes/qmimetypeparser.cpp, line 32, as local:qmimetypeparser.cpp:globTagC
static const char globTagC[] = "glob";

//  from src/corelib/mimetypes/qmimetypeparser.cpp, line 33, as local:qmimetypeparser.cpp:globDeleteAllTagC
static const char globDeleteAllTagC[] = "glob-deleteall";

//  from src/corelib/mimetypes/qmimetypeparser.cpp, line 34, as local:qmimetypeparser.cpp:aliasTagC
static const char aliasTagC[] = "alias";

//  from src/corelib/mimetypes/qmimetypeparser.cpp, line 35, as local:qmimetypeparser.cpp:patternAttributeC
static const char patternAttributeC[] = "pattern";

//  from src/corelib/mimetypes/qmimetypeparser.cpp, line 36, as local:qmimetypeparser.cpp:weightAttributeC
static const char weightAttributeC[] = "weight";

//  from src/corelib/mimetypes/qmimetypeparser.cpp, line 37, as local:qmimetypeparser.cpp:caseSensitiveAttributeC
static const char caseSensitiveAttributeC[] = "case-sensitive";

//  from src/corelib/mimetypes/qmimetypeparser.cpp, line 38, as local:qmimetypeparser.cpp:localeAttributeC
static const char localeAttributeC[] = "xml:lang";

//  from src/corelib/mimetypes/qmimetypeparser.cpp, line 40, as local:qmimetypeparser.cpp:magicTagC
static const char magicTagC[] = "magic";

//  from src/corelib/mimetypes/qmimetypeparser.cpp, line 41, as local:qmimetypeparser.cpp:priorityAttributeC
static const char priorityAttributeC[] = "priority";

//  from src/corelib/mimetypes/qmimetypeparser.cpp, line 43, as local:qmimetypeparser.cpp:matchTagC
static const char matchTagC[] = "match";

//  from src/corelib/mimetypes/qmimetypeparser.cpp, line 44, as local:qmimetypeparser.cpp:matchValueAttributeC
static const char matchValueAttributeC[] = "value";

//  from src/corelib/mimetypes/qmimetypeparser.cpp, line 45, as local:qmimetypeparser.cpp:matchTypeAttributeC
static const char matchTypeAttributeC[] = "type";

//  from src/corelib/mimetypes/qmimetypeparser.cpp, line 46, as local:qmimetypeparser.cpp:matchOffsetAttributeC
static const char matchOffsetAttributeC[] = "offset";

//  from src/corelib/mimetypes/qmimetypeparser.cpp, line 47, as local:qmimetypeparser.cpp:matchMaskAttributeC
static const char matchMaskAttributeC[] = "mask";

//  from src/corelib/mimetypes/qmimetypeparser.cpp, line 150, as local:qmimetypeparser.cpp:CreateMagicMatchRuleResult
#if QT_CONFIG(xmlstreamreader)
struct CreateMagicMatchRuleResult
{
    QString errorMessage; // must be first
    QMimeMagicRule rule;

    CreateMagicMatchRuleResult(QStringView type, QStringView value, QStringView offsets, QStringView mask)
        : errorMessage(), rule(type.toString(), value.toUtf8(), offsets.toString(), mask.toLatin1(), &errorMessage)
    {

    }
};
#endif  // QT_CONFIG(xmlstreamreader)

//  from src/corelib/mimetypes/qmimetypeparser.cpp, line 162, as local:qmimetypeparser.cpp:createMagicMatchRule
#if QT_CONFIG(xmlstreamreader)
static CreateMagicMatchRuleResult createMagicMatchRule(const QXmlStreamAttributes &atts)
{
    const auto type = atts.value(QLatin1StringView(matchTypeAttributeC));
    const auto value = atts.value(QLatin1StringView(matchValueAttributeC));
    const auto offsets = atts.value(QLatin1StringView(matchOffsetAttributeC));
    const auto mask = atts.value(QLatin1StringView(matchMaskAttributeC));
    return CreateMagicMatchRuleResult(type, value, offsets, mask);
}
#endif  // QT_CONFIG(xmlstreamreader)

//  from src/corelib/mimetypes/qmimetypeparser.cpp, line 84, as _ZN19QMimeTypeParserBase9nextStateENS_10ParseStateE11QStringView
inline QMimeTypeParserBase::ParseState QMimeTypeParserBase::nextState(ParseState currentState, QStringView startElement)
{
    switch (currentState) {
    case ParseBeginning:
        if (startElement == QLatin1StringView(mimeInfoTagC))
            return ParseMimeInfo;
        if (startElement == QLatin1StringView(mimeTypeTagC))
            return ParseMimeType;
        return ParseError;
    case ParseMimeInfo:
        return startElement == QLatin1StringView(mimeTypeTagC) ? ParseMimeType : ParseError;
    case ParseMimeType:
    case ParseComment:
    case ParseGenericIcon:
    case ParseIcon:
    case ParseGlobPattern:
    case ParseGlobDeleteAll:
    case ParseSubClass:
    case ParseAlias:
    case ParseOtherMimeTypeSubTag:
    case ParseMagicMatchRule:
        if (startElement == QLatin1StringView(mimeTypeTagC)) // Sequence of <mime-type>
            return ParseMimeType;
        if (startElement == QLatin1StringView(commentTagC))
            return ParseComment;
        if (startElement == QLatin1StringView(genericIconTagC))
            return ParseGenericIcon;
        if (startElement == QLatin1StringView(iconTagC))
            return ParseIcon;
        if (startElement == QLatin1StringView(globTagC))
            return ParseGlobPattern;
        if (startElement == QLatin1StringView(globDeleteAllTagC))
            return ParseGlobDeleteAll;
        if (startElement == QLatin1StringView(subClassTagC))
            return ParseSubClass;
        if (startElement == QLatin1StringView(aliasTagC))
            return ParseAlias;
        if (startElement == QLatin1StringView(magicTagC))
            return ParseMagic;
        if (startElement == QLatin1StringView(matchTagC))
            return ParseMagicMatchRule;
        return ParseOtherMimeTypeSubTag;
    case ParseMagic:
        if (startElement == QLatin1StringView(matchTagC))
            return ParseMagicMatchRule;
        break;
    case ParseError:
        break;
    }
    return ParseError;
}
//  -----------------------------------------------------------------------

//  A QMimeTypeParserBase that Python can take functions over in. Every QMimeTypeParserBase
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(mimetype)
typedef bool (*CuteQMimeTypeParserBaseCall0)(const void *, const QMimeTypeXMLData *, QString *, int *);
#endif  // QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)
typedef bool (*CuteQMimeTypeParserBaseCall1)(const void *, const QMimeGlobPattern *, QString *, int *);
#endif  // QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)
typedef void (*CuteQMimeTypeParserBaseCall2)(const void *, const QString *, const QString *, int *);
#endif  // QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)
typedef void (*CuteQMimeTypeParserBaseCall3)(const void *, const QString *, const QString *, int *);
#endif  // QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)
typedef void (*CuteQMimeTypeParserBaseCall4)(const void *, const QMimeMagicRuleMatcher *, int *);
#endif  // QT_CONFIG(mimetype)
class CuteQMimeTypeParserBase : public QMimeTypeParserBase {
public:
  using QMimeTypeParserBase::QMimeTypeParserBase;
  void *taken[5] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(mimetype)
    if (!std::strcmp(key, "_ZN19QMimeTypeParserBase7processERK16QMimeTypeXMLDataP7QString")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)
    if (!std::strcmp(key, "_ZN19QMimeTypeParserBase7processERK16QMimeGlobPatternP7QString")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)
    if (!std::strcmp(key, "_ZN19QMimeTypeParserBase13processParentERK7QStringS2_")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)
    if (!std::strcmp(key, "_ZN19QMimeTypeParserBase12processAliasERK7QStringS2_")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)
    if (!std::strcmp(key, "_ZN19QMimeTypeParserBase19processMagicMatcherERK21QMimeMagicRuleMatcher")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(mimetype)
    return false;
  }

#if QT_CONFIG(mimetype)
  //  bool QMimeTypeParserBase::process(const QMimeTypeXMLData &t, QString
  //      *errorMessage)
  bool process(const QMimeTypeXMLData &t, QString *errorMessage) override {
    if (taken[0]) {
      int handled = 0;
      CuteQMimeTypeParserBaseCall0 call = reinterpret_cast<CuteQMimeTypeParserBaseCall0>(taken[0]);
      bool given = call(this, &t, errorMessage, &handled);
      if (handled) return given;
    }
    return {};
  }
#endif  // QT_CONFIG(mimetype)

#if QT_CONFIG(mimetype)
  //  bool QMimeTypeParserBase::process(const QMimeGlobPattern &t, QString
  //      *errorMessage)
  bool process(const QMimeGlobPattern &t, QString *errorMessage) override {
    if (taken[1]) {
      int handled = 0;
      CuteQMimeTypeParserBaseCall1 call = reinterpret_cast<CuteQMimeTypeParserBaseCall1>(taken[1]);
      bool given = call(this, &t, errorMessage, &handled);
      if (handled) return given;
    }
    return {};
  }
#endif  // QT_CONFIG(mimetype)

#if QT_CONFIG(mimetype)
  //  void QMimeTypeParserBase::processParent(const QString &child, const
  //      QString &parent)
  void processParent(const QString &child, const QString &parent) override {
    if (taken[2]) {
      int handled = 0;
      CuteQMimeTypeParserBaseCall2 call = reinterpret_cast<CuteQMimeTypeParserBaseCall2>(taken[2]);
      call(this, &child, &parent, &handled);
      if (handled) return;
    }
  }
#endif  // QT_CONFIG(mimetype)

#if QT_CONFIG(mimetype)
  //  void QMimeTypeParserBase::processAlias(const QString &alias, const
  //      QString &name)
  void processAlias(const QString &alias, const QString &name) override {
    if (taken[3]) {
      int handled = 0;
      CuteQMimeTypeParserBaseCall3 call = reinterpret_cast<CuteQMimeTypeParserBaseCall3>(taken[3]);
      call(this, &alias, &name, &handled);
      if (handled) return;
    }
  }
#endif  // QT_CONFIG(mimetype)

#if QT_CONFIG(mimetype)
  //  void QMimeTypeParserBase::processMagicMatcher(const
  //      QMimeMagicRuleMatcher &matcher)
  void processMagicMatcher(const QMimeMagicRuleMatcher &matcher) override {
    if (taken[4]) {
      int handled = 0;
      CuteQMimeTypeParserBaseCall4 call = reinterpret_cast<CuteQMimeTypeParserBaseCall4>(taken[4]);
      call(this, &matcher, &handled);
      if (handled) return;
    }
  }
#endif  // QT_CONFIG(mimetype)
};

//  QMimeTypeParserBase::QMimeTypeParserBase()
extern "C" Q_DECL_EXPORT
QMimeTypeParserBase *ritual_ZN19QMimeTypeParserBaseC1Ev() {
  return new CuteQMimeTypeParserBase();
}

//  QMimeTypeParserBase::~QMimeTypeParserBase()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QMimeTypeParserBaseD1Ev(QMimeTypeParserBase *self) {
  delete self;
}

//  bool QMimeTypeParserBase::parseNumber(QStringView n, int *target, QString
//      *errorMessage)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QMimeTypeParserBase11parseNumberE11QStringViewPiP7QString(
    const QString *n,
    int *target,
    QString *errorMessage) {
  return QMimeTypeParserBase::parseNumber(
      QStringView(*n),
      target,
      errorMessage);
}

//  bool QMimeTypeParserBase::process(const QMimeTypeXMLData &t, QString
//      *errorMessage)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QMimeTypeParserBase7processERK16QMimeTypeXMLDataP7QString(
    QMimeTypeParserBase *self,
    const QMimeTypeXMLData *t,
    QString *errorMessage) {
  return self->process(*t, errorMessage);
}

//  bool QMimeTypeParserBase::process(const QMimeGlobPattern &t, QString
//      *errorMessage)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QMimeTypeParserBase7processERK16QMimeGlobPatternP7QString(
    QMimeTypeParserBase *self,
    const QMimeGlobPattern *t,
    QString *errorMessage) {
  return self->process(*t, errorMessage);
}

//  void QMimeTypeParserBase::processParent(const QString &child, const
//      QString &parent)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QMimeTypeParserBase13processParentERK7QStringS2_(
    QMimeTypeParserBase *self,
    const QString *child,
    const QString *parent) {
  self->processParent(*child, *parent);
}

//  void QMimeTypeParserBase::processAlias(const QString &alias, const
//      QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QMimeTypeParserBase12processAliasERK7QStringS2_(
    QMimeTypeParserBase *self,
    const QString *alias,
    const QString *name) {
  self->processAlias(*alias, *name);
}

//  void QMimeTypeParserBase::processMagicMatcher(const QMimeMagicRuleMatcher
//      &matcher)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QMimeTypeParserBase19processMagicMatcherERK21QMimeMagicRuleMatcher(
    QMimeTypeParserBase *self,
    const QMimeMagicRuleMatcher *matcher) {
  self->processMagicMatcher(*matcher);
}

//  a Python function taken by a CuteQMimeTypeParserBase, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QMimeTypeParserBase(
    QMimeTypeParserBase *self,
    const char *key,
    void *call) {
  return static_cast<CuteQMimeTypeParserBase *>(self)->take(key, call);
}

#endif  // QT_CONFIG(mimetype)
#endif  // QT_CONFIG(mimetype)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)

//  ParseState QMimeTypeParserBase::nextState(ParseState currentState,
//      QStringView startElement)
extern "C" Q_DECL_EXPORT
QMimeTypeParserBase::ParseState ritual_ZN19QMimeTypeParserBase9nextStateENS_10ParseStateE11QStringView(
    QMimeTypeParserBase::ParseState currentState,
    const QString *startElement) {
  return QMimeTypeParserBase::nextState(
      currentState,
      QStringView(*startElement));
}

#endif  // QT_CONFIG(mimetype)
#endif  // QT_CONFIG(mimetype)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)

//  the QMetaType of QMimeTypeParserBase, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMimeTypeParserBase() {
  return new QMetaType(QMetaType::fromType<QMimeTypeParserBase>());
}

#endif  // QT_CONFIG(mimetype)
#endif  // QT_CONFIG(mimetype)
