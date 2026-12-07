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
#include <QtCore/qstring.h>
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

//  from src/corelib/mimetypes/qmimetypeparser.cpp, line 324, as _ZN16QMimeTypeXMLData5clearEv
inline void QMimeTypeXMLData::clear()
{
    hasGlobDeleteAll = false;
    name.clear();
    localeComments.clear();
    genericIconName.clear();
    iconName.clear();
    globPatterns.clear();
}

//  from src/corelib/mimetypes/qmimetypeparser.cpp, line 334, as _ZN16QMimeTypeXMLData14addGlobPatternERK7QString
inline void QMimeTypeXMLData::addGlobPattern(const QString &pattern)
{
    globPatterns.append(pattern);
}
//  -----------------------------------------------------------------------

//  void QMimeTypeXMLData::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QMimeTypeXMLData5clearEv(QMimeTypeXMLData *self) {
  self->clear();
}

//  void QMimeTypeXMLData::addGlobPattern(const QString &pattern)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QMimeTypeXMLData14addGlobPatternERK7QString(
    QMimeTypeXMLData *self,
    const QString *pattern) {
  self->addGlobPattern(*pattern);
}

//  QMimeTypeXMLData::~QMimeTypeXMLData()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QMimeTypeXMLDataD1Ev(QMimeTypeXMLData *self) {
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

//  QMimeTypeXMLData::QMimeTypeXMLData()
extern "C" Q_DECL_EXPORT
QMimeTypeXMLData *ritual_ZN16QMimeTypeXMLDataC1Ev() {
  return new QMimeTypeXMLData();
}

//  QMimeTypeXMLData::QMimeTypeXMLData(const QMimeTypeXMLData &other)
extern "C" Q_DECL_EXPORT
QMimeTypeXMLData *ritual_ZN16QMimeTypeXMLDataC1ERKS_(
    const QMimeTypeXMLData *other) {
  return new QMimeTypeXMLData(*other);
}

//  reads the data member bool QMimeTypeXMLData::hasGlobDeleteAll
extern "C" Q_DECL_EXPORT
bool ritual_get_16QMimeTypeXMLData16hasGlobDeleteAll(
    QMimeTypeXMLData *self) {
  return self->hasGlobDeleteAll;
}

//  writes the data member bool QMimeTypeXMLData::hasGlobDeleteAll
extern "C" Q_DECL_EXPORT
void ritual_set_16QMimeTypeXMLData16hasGlobDeleteAll(
    QMimeTypeXMLData *self,
    bool value) {
  self->hasGlobDeleteAll = value;
}

//  reads the data member QString QMimeTypeXMLData::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_16QMimeTypeXMLData4name(QMimeTypeXMLData *self) {
  return new QString(self->name);
}

//  writes the data member QString QMimeTypeXMLData::name
extern "C" Q_DECL_EXPORT
void ritual_set_16QMimeTypeXMLData4name(
    QMimeTypeXMLData *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member QString QMimeTypeXMLData::genericIconName
extern "C" Q_DECL_EXPORT
QString *ritual_get_16QMimeTypeXMLData15genericIconName(
    QMimeTypeXMLData *self) {
  return new QString(self->genericIconName);
}

//  writes the data member QString QMimeTypeXMLData::genericIconName
extern "C" Q_DECL_EXPORT
void ritual_set_16QMimeTypeXMLData15genericIconName(
    QMimeTypeXMLData *self,
    const QString *value) {
  self->genericIconName = *value;
}

//  reads the data member QString QMimeTypeXMLData::iconName
extern "C" Q_DECL_EXPORT
QString *ritual_get_16QMimeTypeXMLData8iconName(QMimeTypeXMLData *self) {
  return new QString(self->iconName);
}

//  writes the data member QString QMimeTypeXMLData::iconName
extern "C" Q_DECL_EXPORT
void ritual_set_16QMimeTypeXMLData8iconName(
    QMimeTypeXMLData *self,
    const QString *value) {
  self->iconName = *value;
}

//  reads the data member QStringList QMimeTypeXMLData::globPatterns
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_16QMimeTypeXMLData12globPatterns(
    QMimeTypeXMLData *self) {
  return &self->globPatterns;
}

//  writes the data member QStringList QMimeTypeXMLData::globPatterns
extern "C" Q_DECL_EXPORT
void ritual_set_16QMimeTypeXMLData12globPatterns(
    QMimeTypeXMLData *self,
    const QList<QString> *value) {
  self->globPatterns = *value;
}

#endif  // QT_CONFIG(mimetype)
#endif  // QT_CONFIG(mimetype)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)

//  the QMetaType of QMimeTypeXMLData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMimeTypeXMLData() {
  return new QMetaType(QMetaType::fromType<QMimeTypeXMLData>());
}

#endif  // QT_CONFIG(mimetype)
#endif  // QT_CONFIG(mimetype)
