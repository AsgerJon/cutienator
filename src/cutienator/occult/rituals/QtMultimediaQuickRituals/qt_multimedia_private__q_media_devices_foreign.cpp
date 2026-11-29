//  Written by dev_tooling.RitualGenerator from the records of QtMultimediaQu
//  ick/6.12.0/QtMultimediaQuick/private/qtmultimediaquicktypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimediaQuick/6.12.0/QtMultimediaQuick/private/qtmultimediaquickglobal_p.h>
#include <QtMultimediaQuick/QtMultimediaQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimediaQuick/6.12.0/QtMultimediaQuick/private/qtmultimediaquicktypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QtMultimediaPrivate::QMediaDevicesForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate20QMediaDevicesForeign20qt_qmlMarker_foreignEv(
    QtMultimediaPrivate::QMediaDevicesForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QtMultimediaPrivate::QMediaDevicesForeign::~QMediaDevicesForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate20QMediaDevicesForeignD1Ev(
    QtMultimediaPrivate::QMediaDevicesForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtMultimediaPrivate::QMediaDevicesForeign::QMediaDevicesForeign()
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::QMediaDevicesForeign *ritual_ZN19QtMultimediaPrivate20QMediaDevicesForeignC1Ev() {
  return new QtMultimediaPrivate::QMediaDevicesForeign();
}

//  QtMultimediaPrivate::QMediaDevicesForeign::QMediaDevicesForeign(const
//      QtMultimediaPrivate::QMediaDevicesForeign &other)
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::QMediaDevicesForeign *ritual_ZN19QtMultimediaPrivate20QMediaDevicesForeignC1ERKS0_(
    const QtMultimediaPrivate::QMediaDevicesForeign *other) {
  return new QtMultimediaPrivate::QMediaDevicesForeign(*other);
}
