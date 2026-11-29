//  Written by dev_tooling.RitualGenerator from the records of QtMultimediaQu
//  ick/6.12.0/QtMultimediaQuick/private/qtmultimediaquicktypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimediaQuick/6.12.0/QtMultimediaQuick/private/qtmultimediaquickglobal_p.h>
#include <QtMultimediaQuick/QtMultimediaQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimediaQuick/6.12.0/QtMultimediaQuick/private/qtmultimediaquicktypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QtMultimediaPrivate::QCameraDeviceForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate20QCameraDeviceForeign20qt_qmlMarker_foreignEv(
    QtMultimediaPrivate::QCameraDeviceForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QtMultimediaPrivate::QCameraDeviceForeign::~QCameraDeviceForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate20QCameraDeviceForeignD1Ev(
    QtMultimediaPrivate::QCameraDeviceForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtMultimediaPrivate::QCameraDeviceForeign::QCameraDeviceForeign()
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::QCameraDeviceForeign *ritual_ZN19QtMultimediaPrivate20QCameraDeviceForeignC1Ev() {
  return new QtMultimediaPrivate::QCameraDeviceForeign();
}

//  QtMultimediaPrivate::QCameraDeviceForeign::QCameraDeviceForeign(const
//      QtMultimediaPrivate::QCameraDeviceForeign &other)
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::QCameraDeviceForeign *ritual_ZN19QtMultimediaPrivate20QCameraDeviceForeignC1ERKS0_(
    const QtMultimediaPrivate::QCameraDeviceForeign *other) {
  return new QtMultimediaPrivate::QCameraDeviceForeign(*other);
}
