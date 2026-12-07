//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qmimeglobpattern_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qmimeglobpattern_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qmimeglobpattern_p.h>
#if QT_CONFIG(regularexpression)
#include <QtCore/QRegularExpression>
#endif
#include <QtCore/QStringList>
#include <QtCore/QDebug>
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

//  from src/corelib/mimetypes/qmimeglobpattern.cpp, line 26, as _ZN20QMimeGlobMatchResult8addMatchERK7QStringiS2_x
inline void QMimeGlobMatchResult::addMatch(const QString &mimeType, int weight, const QString &pattern,
                                    qsizetype knownSuffixLength)
{
    if (m_allMatchingMimeTypes.contains(mimeType))
        return;
    // Is this a lower-weight pattern than the last match? Skip this match then.
    if (weight < m_weight) {
        m_allMatchingMimeTypes.append(mimeType);
        return;
    }
    bool replace = weight > m_weight;
    if (!replace) {
        // Compare the length of the match
        if (pattern.size() < m_matchingPatternLength)
            return; // too short, ignore
        else if (pattern.size() > m_matchingPatternLength) {
            // longer: clear any previous match (like *.bz2, when pattern is *.tar.bz2)
            replace = true;
        }
    }
    if (replace) {
        m_matchingMimeTypes.clear();
        // remember the new "longer" length
        m_matchingPatternLength = pattern.size();
        m_weight = weight;
    }
    if (!m_matchingMimeTypes.contains(mimeType)) {
        m_matchingMimeTypes.append(mimeType);
        if (replace)
            m_allMatchingMimeTypes.prepend(mimeType); // highest-weight first
        else
            m_allMatchingMimeTypes.append(mimeType);
        m_knownSuffixLength = knownSuffixLength;
    }
}
//  -----------------------------------------------------------------------

//  void QMimeGlobMatchResult::addMatch(const QString &mimeType, int weight,
//      const QString &pattern, qsizetype knownSuffixLength)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QMimeGlobMatchResult8addMatchERK7QStringiS2_x(
    QMimeGlobMatchResult *self,
    const QString *mimeType,
    int weight,
    const QString *pattern,
    qsizetype knownSuffixLength) {
  self->addMatch(*mimeType, weight, *pattern, knownSuffixLength);
}

//  QMimeGlobMatchResult::~QMimeGlobMatchResult()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QMimeGlobMatchResultD1Ev(QMimeGlobMatchResult *self) {
  delete self;
}

#endif  // QT_CONFIG(mimetype)
#endif  // QT_CONFIG(mimetype)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)
#include <QtCore/qlist.h>

//  QMimeGlobMatchResult::QMimeGlobMatchResult()
extern "C" Q_DECL_EXPORT
QMimeGlobMatchResult *ritual_ZN20QMimeGlobMatchResultC1Ev() {
  return new QMimeGlobMatchResult();
}

//  QMimeGlobMatchResult::QMimeGlobMatchResult(const QMimeGlobMatchResult
//      &other)
extern "C" Q_DECL_EXPORT
QMimeGlobMatchResult *ritual_ZN20QMimeGlobMatchResultC1ERKS_(
    const QMimeGlobMatchResult *other) {
  return new QMimeGlobMatchResult(*other);
}

//  reads the data member QStringList
//      QMimeGlobMatchResult::m_matchingMimeTypes
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_20QMimeGlobMatchResult19m_matchingMimeTypes(
    QMimeGlobMatchResult *self) {
  return &self->m_matchingMimeTypes;
}

//  writes the data member QStringList
//      QMimeGlobMatchResult::m_matchingMimeTypes
extern "C" Q_DECL_EXPORT
void ritual_set_20QMimeGlobMatchResult19m_matchingMimeTypes(
    QMimeGlobMatchResult *self,
    const QList<QString> *value) {
  self->m_matchingMimeTypes = *value;
}

//  reads the data member QStringList
//      QMimeGlobMatchResult::m_allMatchingMimeTypes
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_20QMimeGlobMatchResult22m_allMatchingMimeTypes(
    QMimeGlobMatchResult *self) {
  return &self->m_allMatchingMimeTypes;
}

//  writes the data member QStringList
//      QMimeGlobMatchResult::m_allMatchingMimeTypes
extern "C" Q_DECL_EXPORT
void ritual_set_20QMimeGlobMatchResult22m_allMatchingMimeTypes(
    QMimeGlobMatchResult *self,
    const QList<QString> *value) {
  self->m_allMatchingMimeTypes = *value;
}

//  reads the data member int QMimeGlobMatchResult::m_weight
extern "C" Q_DECL_EXPORT
int ritual_get_20QMimeGlobMatchResult8m_weight(QMimeGlobMatchResult *self) {
  return self->m_weight;
}

//  writes the data member int QMimeGlobMatchResult::m_weight
extern "C" Q_DECL_EXPORT
void ritual_set_20QMimeGlobMatchResult8m_weight(
    QMimeGlobMatchResult *self,
    int value) {
  self->m_weight = value;
}

//  reads the data member qsizetype
//      QMimeGlobMatchResult::m_matchingPatternLength
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_20QMimeGlobMatchResult23m_matchingPatternLength(
    QMimeGlobMatchResult *self) {
  return self->m_matchingPatternLength;
}

//  writes the data member qsizetype
//      QMimeGlobMatchResult::m_matchingPatternLength
extern "C" Q_DECL_EXPORT
void ritual_set_20QMimeGlobMatchResult23m_matchingPatternLength(
    QMimeGlobMatchResult *self,
    qsizetype value) {
  self->m_matchingPatternLength = value;
}

//  reads the data member qsizetype QMimeGlobMatchResult::m_knownSuffixLength
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_20QMimeGlobMatchResult19m_knownSuffixLength(
    QMimeGlobMatchResult *self) {
  return self->m_knownSuffixLength;
}

//  writes the data member qsizetype
//      QMimeGlobMatchResult::m_knownSuffixLength
extern "C" Q_DECL_EXPORT
void ritual_set_20QMimeGlobMatchResult19m_knownSuffixLength(
    QMimeGlobMatchResult *self,
    qsizetype value) {
  self->m_knownSuffixLength = value;
}

#endif  // QT_CONFIG(mimetype)
#endif  // QT_CONFIG(mimetype)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)

//  the QMetaType of QMimeGlobMatchResult, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMimeGlobMatchResult() {
  return new QMetaType(QMetaType::fromType<QMimeGlobMatchResult>());
}

#endif  // QT_CONFIG(mimetype)
#endif  // QT_CONFIG(mimetype)
