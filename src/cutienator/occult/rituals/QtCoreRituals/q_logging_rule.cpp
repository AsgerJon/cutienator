//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qloggingregistry_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qloggingregistry_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstringview.h>
#include <QtCore/qstring.h>
#include <QtCore/qlatin1stringview.h>
#include <QtCore/qlist.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qloggingregistry_p.h>
#include <QtCore/qfile.h>
#include <QtCore/qlibraryinfo.h>
#include <QtCore/private/qlocking_p.h>
#include <QtCore/qscopedvaluerollback.h>
#include <QtCore/qstandardpaths.h>
#include <QtCore/qstringtokenizer.h>
#include <QtCore/qdir.h>
#include <QtCore/qcoreapplication.h>
#include <qplatformdefs.h>
#if QT_CONFIG(settings)
#include <QtCore/qsettings.h>
#include <QtCore/private/qsettings_p.h>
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

//  from src/corelib/io/qloggingregistry.cpp, line 39, as _ZN12QLoggingRuleC1Ev
inline QLoggingRule::QLoggingRule()
{
}

//  from src/corelib/io/qloggingregistry.cpp, line 47, as _ZN12QLoggingRuleC1E11QStringViewb
inline QLoggingRule::QLoggingRule(QStringView pattern, bool enabled) : enabled(enabled)
{
    parse(pattern);
}

//  from src/corelib/io/qloggingregistry.cpp, line 57, as _ZNK12QLoggingRule4passE13QLatin1String9QtMsgType
inline int QLoggingRule::pass(QLatin1StringView cat, QtMsgType msgType) const
{
    // check message type
    if (messageType > -1 && messageType != msgType)
        return 0;

    if (flags == FullText) {
        // full match
        if (category == cat)
            return (enabled ? 1 : -1);
        else
            return 0;
    }

    const qsizetype idx = cat.indexOf(category);
    if (idx >= 0) {
        if (flags == MidFilter) {
            // matches somewhere
            return (enabled ? 1 : -1);
        } else if (flags == LeftFilter) {
            // matches left
            if (idx == 0)
                return (enabled ? 1 : -1);
        } else if (flags == RightFilter) {
            // matches right
            if (idx == (cat.size() - category.size()))
                return (enabled ? 1 : -1);
        }
    }
    return 0;
}

//  from src/corelib/io/qloggingregistry.cpp, line 98, as _ZN12QLoggingRule5parseE11QStringView
inline void QLoggingRule::parse(QStringView pattern)
{
    QStringView p;

    // strip trailing ".messagetype"
    if (pattern.endsWith(".debug"_L1)) {
        p = pattern.chopped(6); // strlen(".debug")
        messageType = QtDebugMsg;
    } else if (pattern.endsWith(".info"_L1)) {
        p = pattern.chopped(5); // strlen(".info")
        messageType = QtInfoMsg;
    } else if (pattern.endsWith(".warning"_L1)) {
        p = pattern.chopped(8); // strlen(".warning")
        messageType = QtWarningMsg;
    } else if (pattern.endsWith(".critical"_L1)) {
        p = pattern.chopped(9); // strlen(".critical")
        messageType = QtCriticalMsg;
    } else {
        p = pattern;
    }

    const QChar asterisk = u'*';
    if (!p.contains(asterisk)) {
        flags = FullText;
    } else {
        if (p.endsWith(asterisk)) {
            flags |= LeftFilter;
            p = p.chopped(1);
        }
        if (p.startsWith(asterisk)) {
            flags |= RightFilter;
            p = p.mid(1);
        }
        if (p.contains(asterisk)) // '*' only supported at start/end
            flags = PatternFlags();
    }

    category = p.toString();
}
//  -----------------------------------------------------------------------

//  QLoggingRule::QLoggingRule()
extern "C" Q_DECL_EXPORT
QLoggingRule *ritual_ZN12QLoggingRuleC1Ev() {
  return new QLoggingRule();
}

//  QLoggingRule::QLoggingRule(QStringView pattern, bool enabled)
extern "C" Q_DECL_EXPORT
QLoggingRule *ritual_ZN12QLoggingRuleC1E11QStringViewb(
    const QString *pattern,
    bool enabled) {
  return new QLoggingRule(QStringView(*pattern), enabled);
}

//  int QLoggingRule::pass(QLatin1StringView categoryName, QtMsgType type)
//      const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QLoggingRule4passE13QLatin1String9QtMsgType(
    const QLoggingRule *self,
    const QLatin1String *categoryName,
    QtMsgType type) {
  return self->pass(*categoryName, type);
}

//  void QLoggingRule::parse(QStringView pattern)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QLoggingRule5parseE11QStringView(
    QLoggingRule *self,
    const QString *pattern) {
  self->parse(QStringView(*pattern));
}

//  QLoggingRule::~QLoggingRule()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QLoggingRuleD1Ev(QLoggingRule *self) {
  delete self;
}

//  QList<QLoggingRule>::QList()
extern "C" Q_DECL_EXPORT
QList<QLoggingRule> *ritual_list_make_QLoggingRule() {
  return new QList<QLoggingRule>();
}

//  void QList<QLoggingRule>::append(const QLoggingRule &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QLoggingRule(
    QList<QLoggingRule> *self,
    const QLoggingRule *element) {
  self->append(*element);
}

//  qsizetype QList<QLoggingRule>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QLoggingRule(const QList<QLoggingRule> *self) {
  return self->size();
}

//  const QLoggingRule &QList<QLoggingRule>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QLoggingRule *ritual_list_at_QLoggingRule(
    const QList<QLoggingRule> *self,
    long long index) {
  return new QLoggingRule(self->at(index));
}

//  QList<QLoggingRule>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QLoggingRule(QList<QLoggingRule> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QLoggingRule::QLoggingRule(const QLoggingRule &other)
extern "C" Q_DECL_EXPORT
QLoggingRule *ritual_ZN12QLoggingRuleC1ERKS_(const QLoggingRule *other) {
  return new QLoggingRule(*other);
}

//  reads the data member QString QLoggingRule::category
extern "C" Q_DECL_EXPORT
QString *ritual_get_12QLoggingRule8category(QLoggingRule *self) {
  return new QString(self->category);
}

//  writes the data member QString QLoggingRule::category
extern "C" Q_DECL_EXPORT
void ritual_set_12QLoggingRule8category(
    QLoggingRule *self,
    const QString *value) {
  self->category = *value;
}

//  reads the data member int QLoggingRule::messageType
extern "C" Q_DECL_EXPORT
int ritual_get_12QLoggingRule11messageType(QLoggingRule *self) {
  return self->messageType;
}

//  writes the data member int QLoggingRule::messageType
extern "C" Q_DECL_EXPORT
void ritual_set_12QLoggingRule11messageType(QLoggingRule *self, int value) {
  self->messageType = value;
}

//  reads the data member PatternFlags QLoggingRule::flags
extern "C" Q_DECL_EXPORT
int ritual_get_12QLoggingRule5flags(QLoggingRule *self) {
  return static_cast<int>(self->flags.toInt());
}

//  writes the data member PatternFlags QLoggingRule::flags
extern "C" Q_DECL_EXPORT
void ritual_set_12QLoggingRule5flags(QLoggingRule *self, int value) {
  self->flags = QFlags<QLoggingRule::PatternFlag>::fromInt(value);
}

//  reads the data member bool QLoggingRule::enabled
extern "C" Q_DECL_EXPORT
bool ritual_get_12QLoggingRule7enabled(QLoggingRule *self) {
  return self->enabled;
}

//  writes the data member bool QLoggingRule::enabled
extern "C" Q_DECL_EXPORT
void ritual_set_12QLoggingRule7enabled(QLoggingRule *self, bool value) {
  self->enabled = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QLoggingRule, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLoggingRule() {
  return new QMetaType(QMetaType::fromType<QLoggingRule>());
}

//  the QMetaType of QList<QLoggingRule>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QLoggingRule() {
  return new QMetaType(QMetaType::fromType<QList<QLoggingRule>>());
}

//  the QMetaSequence of QList<QLoggingRule>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QLoggingRule() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QLoggingRule>>());
}
