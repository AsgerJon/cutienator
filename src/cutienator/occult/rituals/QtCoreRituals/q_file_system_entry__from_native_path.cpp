//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qfilesystementry_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/6.12.0/QtCore/private/qfilesystementry_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QFileSystemEntry::FromNativePath::~FromNativePath()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QFileSystemEntry14FromNativePathD1Ev(
    QFileSystemEntry::FromNativePath *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QFileSystemEntry::FromNativePath::FromNativePath()
extern "C" Q_DECL_EXPORT
QFileSystemEntry::FromNativePath *ritual_ZN16QFileSystemEntry14FromNativePathC1Ev() {
  return new QFileSystemEntry::FromNativePath();
}

//  QFileSystemEntry::FromNativePath::FromNativePath(const
//      QFileSystemEntry::FromNativePath &other)
extern "C" Q_DECL_EXPORT
QFileSystemEntry::FromNativePath *ritual_ZN16QFileSystemEntry14FromNativePathC1ERKS0_(
    const QFileSystemEntry::FromNativePath *other) {
  return new QFileSystemEntry::FromNativePath(*other);
}
