//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qfilesystemwatcher_win_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-30: the copy of the constructor of Handle is
//  taken out: the ritual file of QWindowsFileSystemWatcherEngine now carries
//  the whole of qfilesystemwatcher_win.cpp, the one definition of each of
//  its functions. Kept as it is when the generator runs again.
#include <QtCore/qglobal.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if QT_CONFIG(filesystemwatcher) && defined(Q_OS_WIN)
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/6.12.0/QtCore/private/qfilesystemwatcher_win_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qfilesystemwatcher.h>
#include <QtCore/private/qfilesystemwatcher_win_p.h>
#include <QtCore/qdebug.h>
#include <QtCore/qfileinfo.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qset.h>
#include <QtCore/qscopeguard.h>
#include <QtCore/qdatetime.h>
#include <QtCore/qdir.h>
#include <QtCore/qtextstream.h>
#include <QtCore/private/qlocking_p.h>
#include <QtCore/qt_windows.h>
#  include <QtCore/qabstractnativeeventfilter.h>
#  include <QtCore/qcoreapplication.h>
#  include <QtCore/qdir.h>
#  include <QtCore/private/qeventdispatcher_win_p.h>
#  include <QtCore/private/qthread_p.h>
#  include <dbt.h>
#  include <algorithm>
#  include <vector>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qfilesystemwatcher.h>
#include <QtCore/private/qfilesystemwatcher_win_p.h>
#include <QtCore/qdebug.h>
#include <QtCore/qfileinfo.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qset.h>
#include <QtCore/qscopeguard.h>
#include <QtCore/qdatetime.h>
#include <QtCore/qdir.h>
#include <QtCore/qtextstream.h>
#include <QtCore/private/qlocking_p.h>
#include <QtCore/qt_windows.h>
#  include <QtCore/qabstractnativeeventfilter.h>
#  include <QtCore/qcoreapplication.h>
#  include <QtCore/qdir.h>
#  include <QtCore/private/qeventdispatcher_win_p.h>
#  include <QtCore/private/qthread_p.h>
#  include <dbt.h>
#  include <algorithm>
#  include <vector>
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

//  from src/corelib/io/qfilesystemwatcher_win.cpp, line 293, as _ZN31QWindowsFileSystemWatcherEngine6HandleC1Ev
inline QWindowsFileSystemWatcherEngine::Handle::Handle()
    : handle(INVALID_HANDLE_VALUE), flags(0u)
{
}
//  -----------------------------------------------------------------------

using namespace Qt::StringLiterals;

//  QWindowsFileSystemWatcherEngine::Handle::Handle()
extern "C" Q_DECL_EXPORT
QWindowsFileSystemWatcherEngine::Handle *ritual_ZN31QWindowsFileSystemWatcherEngine6HandleC1Ev() {
  return new QWindowsFileSystemWatcherEngine::Handle();
}

//  QWindowsFileSystemWatcherEngine::Handle::~Handle()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QWindowsFileSystemWatcherEngine6HandleD1Ev(
    QWindowsFileSystemWatcherEngine::Handle *self) {
  delete self;
}

#endif  // QT_CONFIG(filesystemwatcher) && defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(filesystemwatcher) && defined(Q_OS_WIN)

//  QWindowsFileSystemWatcherEngine::Handle::Handle(const
//      QWindowsFileSystemWatcherEngine::Handle &other)
extern "C" Q_DECL_EXPORT
QWindowsFileSystemWatcherEngine::Handle *ritual_ZN31QWindowsFileSystemWatcherEngine6HandleC1ERKS0_(
    const QWindowsFileSystemWatcherEngine::Handle *other) {
  return new QWindowsFileSystemWatcherEngine::Handle(*other);
}

//  reads the data member Qt::HANDLE
//      QWindowsFileSystemWatcherEngine::Handle::handle
extern "C" Q_DECL_EXPORT
Qt::HANDLE ritual_get_31QWindowsFileSystemWatcherEngine6Handle6handle(
    QWindowsFileSystemWatcherEngine::Handle *self) {
  return self->handle;
}

//  writes the data member Qt::HANDLE
//      QWindowsFileSystemWatcherEngine::Handle::handle
extern "C" Q_DECL_EXPORT
void ritual_set_31QWindowsFileSystemWatcherEngine6Handle6handle(
    QWindowsFileSystemWatcherEngine::Handle *self,
    Qt::HANDLE value) {
  self->handle = value;
}

//  reads the data member uint QWindowsFileSystemWatcherEngine::Handle::flags
extern "C" Q_DECL_EXPORT
uint ritual_get_31QWindowsFileSystemWatcherEngine6Handle5flags(
    QWindowsFileSystemWatcherEngine::Handle *self) {
  return self->flags;
}

//  writes the data member uint
//      QWindowsFileSystemWatcherEngine::Handle::flags
extern "C" Q_DECL_EXPORT
void ritual_set_31QWindowsFileSystemWatcherEngine6Handle5flags(
    QWindowsFileSystemWatcherEngine::Handle *self,
    uint value) {
  self->flags = value;
}

#endif  // QT_CONFIG(filesystemwatcher) && defined(Q_OS_WIN)
