//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qdirentryinfo_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qdirentryinfo_p.h>
#include <QtCore/private/qfilesystementry_p.h>
#include <QtCore/private/qfilesystemmetadata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qfilesystementry_p.h>
#include <QtCore/qdir.h>
#include <QtCore/private/qdir_p.h>
#include <QtCore/qfile.h>
#include <QtCore/private/qfsfileengine_p.h>
#ifdef Q_OS_WIN
#include <QtCore/qstringbuilder.h>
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

//  from src/corelib/io/qfilesystementry.cpp, line 46, as _ZN16QFileSystemEntryC1Ev
inline QFileSystemEntry::QFileSystemEntry()
    : m_lastSeparator(-1),
    m_firstDotInFileName(-1),
    m_lastDotInFileName(-1)
{
}
//  -----------------------------------------------------------------------

//  QDirEntryInfo::Native::Native()
extern "C" Q_DECL_EXPORT
QDirEntryInfo::Native *ritual_ZN13QDirEntryInfo6NativeC1Ev() {
  return new QDirEntryInfo::Native();
}

//  reads the data member QFileSystemEntry QDirEntryInfo::Native::entry
extern "C" Q_DECL_EXPORT
QFileSystemEntry *ritual_get_13QDirEntryInfo6Native5entry(
    QDirEntryInfo::Native *self) {
  return &self->entry;
}

//  writes the data member QFileSystemEntry QDirEntryInfo::Native::entry
extern "C" Q_DECL_EXPORT
void ritual_set_13QDirEntryInfo6Native5entry(
    QDirEntryInfo::Native *self,
    const QFileSystemEntry *value) {
  self->entry = *value;
}

//  reads the data member QFileSystemMetaData QDirEntryInfo::Native::metaData
extern "C" Q_DECL_EXPORT
QFileSystemMetaData *ritual_get_13QDirEntryInfo6Native8metaData(
    QDirEntryInfo::Native *self) {
  return &self->metaData;
}

//  writes the data member QFileSystemMetaData
//      QDirEntryInfo::Native::metaData
extern "C" Q_DECL_EXPORT
void ritual_set_13QDirEntryInfo6Native8metaData(
    QDirEntryInfo::Native *self,
    const QFileSystemMetaData *value) {
  self->metaData = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QDirEntryInfo::Native::~Native()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDirEntryInfo6NativeD1Ev(QDirEntryInfo::Native *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QDirEntryInfo::Native, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDirEntryInfo_Native() {
  return new QMetaType(QMetaType::fromType<QDirEntryInfo::Native>());
}
