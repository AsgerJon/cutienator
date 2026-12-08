//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qfilesystemiterator_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if !defined(QT_NO_FILESYSTEMITERATOR)
#if !(defined(Q_OS_WIN))
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qfilesystemiterator_p.h>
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if !defined(QT_NO_FILESYSTEMITERATOR)
#if !(defined(Q_OS_WIN))

//  QFileSystemIterator::DirStreamCloser::~DirStreamCloser()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QFileSystemIterator15DirStreamCloserD1Ev(
    QFileSystemIterator::DirStreamCloser *self) {
  delete self;
}

#endif  // !(defined(Q_OS_WIN))
#endif  // !defined(QT_NO_FILESYSTEMITERATOR)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_FILESYSTEMITERATOR)
#if !(defined(Q_OS_WIN))

//  the QMetaType of QFileSystemIterator::DirStreamCloser, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFileSystemIterator_DirStreamCloser() {
  return new QMetaType(QMetaType::fromType<QFileSystemIterator::DirStreamCloser>());
}

#endif  // !(defined(Q_OS_WIN))
#endif  // !defined(QT_NO_FILESYSTEMITERATOR)
