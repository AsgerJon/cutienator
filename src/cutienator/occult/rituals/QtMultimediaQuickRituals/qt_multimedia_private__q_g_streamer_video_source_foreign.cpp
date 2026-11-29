//  Written by dev_tooling.RitualGenerator from the records of QtMultimediaQu
//  ick/6.12.0/QtMultimediaQuick/private/qtmultimediaquicktypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimedia/qtmultimediaglobal.h>
#include <QtMultimediaQuick/qtmultimediaquickglobal.h>
#include <QtMultimediaQuick/6.12.0/QtMultimediaQuick/private/qtmultimediaquickglobal_p.h>
#if QT_CONFIG(gstreamer_qt_api)
#include <QtMultimediaQuick/6.12.0/QtMultimediaQuick/private/qtmultimediaquickglobal_p.h>
#include <QtMultimediaQuick/QtMultimediaQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimediaQuick/6.12.0/QtMultimediaQuick/private/qtmultimediaquicktypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QtMultimediaPrivate::QGStreamerVideoSourceForeign::qt_qmlMarker_anon
//      ymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate28QGStreamerVideoSourceForeign22qt_qmlMarker_anonymousEv(
    QtMultimediaPrivate::QGStreamerVideoSourceForeign *self) {
  self->qt_qmlMarker_anonymous();
}

//  void
//      QtMultimediaPrivate::QGStreamerVideoSourceForeign::qt_qmlMarker_forei
//      gn()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate28QGStreamerVideoSourceForeign20qt_qmlMarker_foreignEv(
    QtMultimediaPrivate::QGStreamerVideoSourceForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QtMultimediaPrivate::QGStreamerVideoSourceForeign::~QGStreamerVideoSource
//      Foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate28QGStreamerVideoSourceForeignD1Ev(
    QtMultimediaPrivate::QGStreamerVideoSourceForeign *self) {
  delete self;
}

#endif  // QT_CONFIG(gstreamer_qt_api)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(gstreamer_qt_api)

//  QtMultimediaPrivate::QGStreamerVideoSourceForeign::QGStreamerVideoSourceF
//      oreign()
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::QGStreamerVideoSourceForeign *ritual_ZN19QtMultimediaPrivate28QGStreamerVideoSourceForeignC1Ev() {
  return new QtMultimediaPrivate::QGStreamerVideoSourceForeign();
}

//  QtMultimediaPrivate::QGStreamerVideoSourceForeign::QGStreamerVideoSourceF
//      oreign(const QtMultimediaPrivate::QGStreamerVideoSourceForeign
//      &other)
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::QGStreamerVideoSourceForeign *ritual_ZN19QtMultimediaPrivate28QGStreamerVideoSourceForeignC1ERKS0_(
    const QtMultimediaPrivate::QGStreamerVideoSourceForeign *other) {
  return new QtMultimediaPrivate::QGStreamerVideoSourceForeign(*other);
}

#endif  // QT_CONFIG(gstreamer_qt_api)
