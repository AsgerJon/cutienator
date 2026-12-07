//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qfilesystemwatcher_p.h, Qt 6.12.0. Edited by
//  hand on 2026-11-27: code taken from Qt's source no longer stands under
//  defined(Q_OS_LINUX), which Qt does not write there; its rituals no longer
//  stand under defined(Q_OS_LINUX), as the code taken from Qt they call no
//  longer does. Kept as it is when the generator runs again.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(filesystemwatcher)
#if QT_CONFIG(filesystemwatcher)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/qfilesystemwatcher.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qfilesystemwatcher_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qfilesystemwatcher.h>
#include <QtCore/private/qfilesystemwatcher_p.h>
#include <QtCore/qdatetime.h>
#include <QtCore/qdir.h>
#include <QtCore/qfileinfo.h>
#include <QtCore/qloggingcategory.h>
#include <QtCore/qset.h>
#include <QtCore/private/qfilesystemwatcher_polling_p.h>
#if defined(Q_OS_WIN)
#  include <QtCore/private/qfilesystemwatcher_win_p.h>
#elif defined(USE_INOTIFY)
#  include <QtCore/private/qfilesystemwatcher_inotify_p.h>
#elif defined(Q_OS_FREEBSD) || defined(Q_OS_NETBSD) || defined(Q_OS_OPENBSD) || defined(QT_PLATFORM_UIKIT)
#  include <QtCore/private/qfilesystemwatcher_kqueue_p.h>
#elif defined(Q_OS_MACOS)
#  include <QtCore/private/qfilesystemwatcher_fsevents_p.h>
#endif
#include <algorithm>
#include <iterator>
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

//  from src/corelib/io/qfilesystemwatcher.cpp, line 38, as _ZN25QFileSystemWatcherPrivate18createNativeEngineEP7QObject
inline QFileSystemWatcherEngine *QFileSystemWatcherPrivate::createNativeEngine(QObject *parent)
{
#if defined(Q_OS_WIN)
    return new QWindowsFileSystemWatcherEngine(parent);
#elif defined(USE_INOTIFY)
    // there is a chance that inotify may fail on Linux pre-2.6.13 (August
    // 2005), so we can't just new inotify directly.
    return QInotifyFileSystemWatcherEngine::create(parent);
#elif defined(Q_OS_FREEBSD) || defined(Q_OS_NETBSD) || defined(Q_OS_OPENBSD) || defined(QT_PLATFORM_UIKIT)
    return QKqueueFileSystemWatcherEngine::create(parent);
#elif defined(Q_OS_MACOS)
    return QFseventsFileSystemWatcherEngine::create(parent);
#else
    Q_UNUSED(parent);
    return 0;
#endif
}

//  from src/corelib/io/qfilesystemwatcher.cpp, line 56, as _ZN25QFileSystemWatcherPrivateC1Ev
inline QFileSystemWatcherPrivate::QFileSystemWatcherPrivate()
    : native(nullptr), poller(nullptr)
{
}
//  -----------------------------------------------------------------------

//  QFileSystemWatcher *QFileSystemWatcherPrivate::q_func()
extern "C" Q_DECL_EXPORT
QFileSystemWatcher *ritual_ZN25QFileSystemWatcherPrivate6q_funcEv(
    QFileSystemWatcherPrivate *self) {
  return self->q_func();
}

//  const QFileSystemWatcher *QFileSystemWatcherPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QFileSystemWatcher *ritual_ZNK25QFileSystemWatcherPrivate6q_funcEv(
    const QFileSystemWatcherPrivate *self) {
  return self->q_func();
}

//  QFileSystemWatcherEngine
//      *QFileSystemWatcherPrivate::createNativeEngine(QObject *parent)
extern "C" Q_DECL_EXPORT
QFileSystemWatcherEngine *ritual_ZN25QFileSystemWatcherPrivate18createNativeEngineEP7QObject(
    QObject *parent) {
  return QFileSystemWatcherPrivate::createNativeEngine(parent);
}

//  QFileSystemWatcherPrivate::QFileSystemWatcherPrivate()
extern "C" Q_DECL_EXPORT
QFileSystemWatcherPrivate *ritual_ZN25QFileSystemWatcherPrivateC1Ev() {
  return new QFileSystemWatcherPrivate();
}

#endif  // QT_CONFIG(filesystemwatcher)
#endif  // QT_CONFIG(filesystemwatcher)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(filesystemwatcher)
#if QT_CONFIG(filesystemwatcher)
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  reads the data member QFileSystemWatcherEngine *
//      QFileSystemWatcherPrivate::native
extern "C" Q_DECL_EXPORT
QFileSystemWatcherEngine *ritual_get_25QFileSystemWatcherPrivate6native(
    QFileSystemWatcherPrivate *self) {
  return self->native;
}

//  writes the data member QFileSystemWatcherEngine *
//      QFileSystemWatcherPrivate::native
extern "C" Q_DECL_EXPORT
void ritual_set_25QFileSystemWatcherPrivate6native(
    QFileSystemWatcherPrivate *self,
    QFileSystemWatcherEngine *value) {
  self->native = value;
}

//  reads the data member QFileSystemWatcherEngine *
//      QFileSystemWatcherPrivate::poller
extern "C" Q_DECL_EXPORT
QFileSystemWatcherEngine *ritual_get_25QFileSystemWatcherPrivate6poller(
    QFileSystemWatcherPrivate *self) {
  return self->poller;
}

//  writes the data member QFileSystemWatcherEngine *
//      QFileSystemWatcherPrivate::poller
extern "C" Q_DECL_EXPORT
void ritual_set_25QFileSystemWatcherPrivate6poller(
    QFileSystemWatcherPrivate *self,
    QFileSystemWatcherEngine *value) {
  self->poller = value;
}

//  reads the data member QStringList QFileSystemWatcherPrivate::files
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_25QFileSystemWatcherPrivate5files(
    QFileSystemWatcherPrivate *self) {
  return &self->files;
}

//  writes the data member QStringList QFileSystemWatcherPrivate::files
extern "C" Q_DECL_EXPORT
void ritual_set_25QFileSystemWatcherPrivate5files(
    QFileSystemWatcherPrivate *self,
    const QList<QString> *value) {
  self->files = *value;
}

//  reads the data member QStringList QFileSystemWatcherPrivate::directories
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_25QFileSystemWatcherPrivate11directories(
    QFileSystemWatcherPrivate *self) {
  return &self->directories;
}

//  writes the data member QStringList QFileSystemWatcherPrivate::directories
extern "C" Q_DECL_EXPORT
void ritual_set_25QFileSystemWatcherPrivate11directories(
    QFileSystemWatcherPrivate *self,
    const QList<QString> *value) {
  self->directories = *value;
}

#endif  // QT_CONFIG(filesystemwatcher)
#endif  // QT_CONFIG(filesystemwatcher)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(filesystemwatcher)
#if QT_CONFIG(filesystemwatcher)

//  the QMetaType of QFileSystemWatcherPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFileSystemWatcherPrivate() {
  return new QMetaType(QMetaType::fromType<QFileSystemWatcherPrivate>());
}

#endif  // QT_CONFIG(filesystemwatcher)
#endif  // QT_CONFIG(filesystemwatcher)
