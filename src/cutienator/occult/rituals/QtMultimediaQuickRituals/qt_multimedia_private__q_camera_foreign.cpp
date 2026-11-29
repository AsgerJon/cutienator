//  Written by dev_tooling.RitualGenerator from the records of QtMultimediaQu
//  ick/6.12.0/QtMultimediaQuick/private/qtmultimediaquicktypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimediaQuick/6.12.0/QtMultimediaQuick/private/qtmultimediaquickglobal_p.h>
#include <QtMultimediaQuick/QtMultimediaQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimediaQuick/6.12.0/QtMultimediaQuick/private/qtmultimediaquicktypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QtMultimediaPrivate::QCameraForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate14QCameraForeign20qt_qmlMarker_foreignEv(
    QtMultimediaPrivate::QCameraForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QtMultimediaPrivate::QCameraForeign::~QCameraForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate14QCameraForeignD1Ev(
    QtMultimediaPrivate::QCameraForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtMultimediaPrivate::QCameraForeign::QCameraForeign()
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::QCameraForeign *ritual_ZN19QtMultimediaPrivate14QCameraForeignC1Ev() {
  return new QtMultimediaPrivate::QCameraForeign();
}

//  QtMultimediaPrivate::QCameraForeign::QCameraForeign(const
//      QtMultimediaPrivate::QCameraForeign &other)
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::QCameraForeign *ritual_ZN19QtMultimediaPrivate14QCameraForeignC1ERKS0_(
    const QtMultimediaPrivate::QCameraForeign *other) {
  return new QtMultimediaPrivate::QCameraForeign(*other);
}
