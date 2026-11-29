//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qfilesystemiterator_p.h, Qt 6.12.0. Changes
//  made here are lost.
//  Edited by hand on 2026-11-29: 'dirEntry' is Qt's 'QT_DIRENT *',
//  which on Linux is 'struct dirent64 *', not 'struct dirent *': its
//  two rituals take and give a 'QT_DIRENT *', as the one of
//  'QFileSystemMetaData::fillFromDirEnt' does.
#include <QtCore/qglobal.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if !defined(QT_NO_FILESYSTEMITERATOR)
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/6.12.0/QtCore/private/qfilesystemiterator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

#endif  // !defined(QT_NO_FILESYSTEMITERATOR)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_FILESYSTEMITERATOR)
#include <QtCore/qstring.h>

//  reads the data member QString QFileSystemIterator::dirPath
extern "C" Q_DECL_EXPORT
QString *ritual_get_19QFileSystemIterator7dirPath(
    QFileSystemIterator *self) {
  return new QString(self->dirPath);
}

//  writes the data member QString QFileSystemIterator::dirPath
extern "C" Q_DECL_EXPORT
void ritual_set_19QFileSystemIterator7dirPath(
    QFileSystemIterator *self,
    const QString *value) {
  self->dirPath = *value;
}

#if !(defined(Q_OS_WIN))
//  reads the data member struct dirent * QFileSystemIterator::dirEntry
extern "C" Q_DECL_EXPORT
QT_DIRENT *ritual_get_19QFileSystemIterator8dirEntry(
    QFileSystemIterator *self) {
  return self->dirEntry;
}
#endif  // !(defined(Q_OS_WIN))

#if !(defined(Q_OS_WIN))
//  writes the data member struct dirent * QFileSystemIterator::dirEntry
extern "C" Q_DECL_EXPORT
void ritual_set_19QFileSystemIterator8dirEntry(
    QFileSystemIterator *self,
    QT_DIRENT *value) {
  self->dirEntry = value;
}
#endif  // !(defined(Q_OS_WIN))

#if !(defined(Q_OS_WIN))
//  reads the data member int QFileSystemIterator::lastError
extern "C" Q_DECL_EXPORT
int ritual_get_19QFileSystemIterator9lastError(QFileSystemIterator *self) {
  return self->lastError;
}
#endif  // !(defined(Q_OS_WIN))

#if !(defined(Q_OS_WIN))
//  writes the data member int QFileSystemIterator::lastError
extern "C" Q_DECL_EXPORT
void ritual_set_19QFileSystemIterator9lastError(
    QFileSystemIterator *self,
    int value) {
  self->lastError = value;
}
#endif  // !(defined(Q_OS_WIN))

#endif  // !defined(QT_NO_FILESYSTEMITERATOR)
