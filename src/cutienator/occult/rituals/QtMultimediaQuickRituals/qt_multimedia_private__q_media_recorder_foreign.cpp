//  Written by dev_tooling.RitualGenerator from the records of QtMultimediaQu
//  ick/6.12.0/QtMultimediaQuick/private/qtmultimediaquicktypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimediaQuick/6.12.0/QtMultimediaQuick/private/qtmultimediaquickglobal_p.h>
#include <QtMultimediaQuick/QtMultimediaQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimediaQuick/6.12.0/QtMultimediaQuick/private/qtmultimediaquicktypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QtMultimediaPrivate::QMediaRecorderForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate21QMediaRecorderForeign20qt_qmlMarker_foreignEv(
    QtMultimediaPrivate::QMediaRecorderForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QtMultimediaPrivate::QMediaRecorderForeign::~QMediaRecorderForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate21QMediaRecorderForeignD1Ev(
    QtMultimediaPrivate::QMediaRecorderForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtMultimediaPrivate::QMediaRecorderForeign::QMediaRecorderForeign()
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::QMediaRecorderForeign *ritual_ZN19QtMultimediaPrivate21QMediaRecorderForeignC1Ev() {
  return new QtMultimediaPrivate::QMediaRecorderForeign();
}

//  QtMultimediaPrivate::QMediaRecorderForeign::QMediaRecorderForeign(const
//      QtMultimediaPrivate::QMediaRecorderForeign &other)
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::QMediaRecorderForeign *ritual_ZN19QtMultimediaPrivate21QMediaRecorderForeignC1ERKS0_(
    const QtMultimediaPrivate::QMediaRecorderForeign *other) {
  return new QtMultimediaPrivate::QMediaRecorderForeign(*other);
}
