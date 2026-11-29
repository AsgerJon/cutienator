//  Written by dev_tooling.RitualGenerator from the records of QtMultimediaQu
//  ick/6.12.0/QtMultimediaQuick/private/qtmultimediaquicktypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimediaQuick/6.12.0/QtMultimediaQuick/private/qtmultimediaquickglobal_p.h>
#include <QtMultimediaQuick/QtMultimediaQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimediaQuick/6.12.0/QtMultimediaQuick/private/qtmultimediaquicktypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void
//      QtMultimediaPrivate::QMediaCaptureSessionForeign::qt_qmlMarker_foreig
//      n()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate27QMediaCaptureSessionForeign20qt_qmlMarker_foreignEv(
    QtMultimediaPrivate::QMediaCaptureSessionForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QtMultimediaPrivate::QMediaCaptureSessionForeign::~QMediaCaptureSessionFo
//      reign()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate27QMediaCaptureSessionForeignD1Ev(
    QtMultimediaPrivate::QMediaCaptureSessionForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtMultimediaPrivate::QMediaCaptureSessionForeign::QMediaCaptureSessionFor
//      eign()
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::QMediaCaptureSessionForeign *ritual_ZN19QtMultimediaPrivate27QMediaCaptureSessionForeignC1Ev() {
  return new QtMultimediaPrivate::QMediaCaptureSessionForeign();
}

//  QtMultimediaPrivate::QMediaCaptureSessionForeign::QMediaCaptureSessionFor
//      eign(const QtMultimediaPrivate::QMediaCaptureSessionForeign &other)
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::QMediaCaptureSessionForeign *ritual_ZN19QtMultimediaPrivate27QMediaCaptureSessionForeignC1ERKS0_(
    const QtMultimediaPrivate::QMediaCaptureSessionForeign *other) {
  return new QtMultimediaPrivate::QMediaCaptureSessionForeign(*other);
}
