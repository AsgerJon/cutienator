//  Written by dev_tooling.RitualGenerator from the records of QtMultimediaQu
//  ick/6.12.0/QtMultimediaQuick/private/qtmultimediaquicktypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimediaQuick/6.12.0/QtMultimediaQuick/private/qtmultimediaquickglobal_p.h>
#include <QtMultimediaQuick/QtMultimediaQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimediaQuick/6.12.0/QtMultimediaQuick/private/qtmultimediaquicktypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QtMultimediaPrivate::QMediaFormatForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate19QMediaFormatForeign20qt_qmlMarker_foreignEv(
    QtMultimediaPrivate::QMediaFormatForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QtMultimediaPrivate::QMediaFormatForeign::~QMediaFormatForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate19QMediaFormatForeignD1Ev(
    QtMultimediaPrivate::QMediaFormatForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtMultimediaPrivate::QMediaFormatForeign::QMediaFormatForeign()
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::QMediaFormatForeign *ritual_ZN19QtMultimediaPrivate19QMediaFormatForeignC1Ev() {
  return new QtMultimediaPrivate::QMediaFormatForeign();
}

//  QtMultimediaPrivate::QMediaFormatForeign::QMediaFormatForeign(const
//      QtMultimediaPrivate::QMediaFormatForeign &other)
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::QMediaFormatForeign *ritual_ZN19QtMultimediaPrivate19QMediaFormatForeignC1ERKS0_(
    const QtMultimediaPrivate::QMediaFormatForeign *other) {
  return new QtMultimediaPrivate::QMediaFormatForeign(*other);
}
