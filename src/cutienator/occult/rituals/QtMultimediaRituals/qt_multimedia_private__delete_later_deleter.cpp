//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qmultimediautils_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtMultimedia/6.12.0/QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/6.12.0/QtMultimedia/private/qmultimediautils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QtMultimediaPrivate::DeleteLaterDeleter::operator()(QObject *ptr)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK19QtMultimediaPrivate18DeleteLaterDeleterclEP7QObject(
    const QtMultimediaPrivate::DeleteLaterDeleter *self,
    QObject *ptr) {
  self->operator()(ptr);
}

//  QtMultimediaPrivate::DeleteLaterDeleter::~DeleteLaterDeleter()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate18DeleteLaterDeleterD1Ev(
    QtMultimediaPrivate::DeleteLaterDeleter *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtMultimediaPrivate::DeleteLaterDeleter::DeleteLaterDeleter()
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::DeleteLaterDeleter *ritual_ZN19QtMultimediaPrivate18DeleteLaterDeleterC1Ev() {
  return new QtMultimediaPrivate::DeleteLaterDeleter();
}

//  QtMultimediaPrivate::DeleteLaterDeleter::DeleteLaterDeleter(const
//      QtMultimediaPrivate::DeleteLaterDeleter &other)
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::DeleteLaterDeleter *ritual_ZN19QtMultimediaPrivate18DeleteLaterDeleterC1ERKS0_(
    const QtMultimediaPrivate::DeleteLaterDeleter *other) {
  return new QtMultimediaPrivate::DeleteLaterDeleter(*other);
}
