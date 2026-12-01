//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qfilesystemiterator_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if !defined(QT_NO_FILESYSTEMITERATOR)
#if !(defined(Q_OS_WIN))
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/6.12.0/QtCore/private/qfilesystemiterator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QFileSystemIterator::DirStreamCloser::operator()(DIR *dir)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QFileSystemIterator15DirStreamCloserclEP11__dirstream(
    QFileSystemIterator::DirStreamCloser *self,
    DIR *dir) {
  self->operator()(dir);
}

//  QFileSystemIterator::DirStreamCloser::DirStreamCloser()
extern "C" Q_DECL_EXPORT
QFileSystemIterator::DirStreamCloser *ritual_ZN19QFileSystemIterator15DirStreamCloserC1Ev() {
  return new QFileSystemIterator::DirStreamCloser();
}

#endif  // !(defined(Q_OS_WIN))
#endif  // !defined(QT_NO_FILESYSTEMITERATOR)
