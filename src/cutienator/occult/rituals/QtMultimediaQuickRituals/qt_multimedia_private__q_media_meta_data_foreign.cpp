//  Written by dev_tooling.RitualGenerator from the records of QtMultimediaQu
//  ick/6.12.0/QtMultimediaQuick/private/qtmultimediaquicktypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimediaQuick/6.12.0/QtMultimediaQuick/private/qtmultimediaquickglobal_p.h>
#include <QtMultimediaQuick/QtMultimediaQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimediaQuick/6.12.0/QtMultimediaQuick/private/qtmultimediaquicktypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QtMultimediaPrivate::QMediaMetaDataForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate21QMediaMetaDataForeign20qt_qmlMarker_foreignEv(
    QtMultimediaPrivate::QMediaMetaDataForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QtMultimediaPrivate::QMediaMetaDataForeign::~QMediaMetaDataForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate21QMediaMetaDataForeignD1Ev(
    QtMultimediaPrivate::QMediaMetaDataForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtMultimediaPrivate::QMediaMetaDataForeign::QMediaMetaDataForeign()
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::QMediaMetaDataForeign *ritual_ZN19QtMultimediaPrivate21QMediaMetaDataForeignC1Ev() {
  return new QtMultimediaPrivate::QMediaMetaDataForeign();
}

//  QtMultimediaPrivate::QMediaMetaDataForeign::QMediaMetaDataForeign(const
//      QtMultimediaPrivate::QMediaMetaDataForeign &other)
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::QMediaMetaDataForeign *ritual_ZN19QtMultimediaPrivate21QMediaMetaDataForeignC1ERKS0_(
    const QtMultimediaPrivate::QMediaMetaDataForeign *other) {
  return new QtMultimediaPrivate::QMediaMetaDataForeign(*other);
}
