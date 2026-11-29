//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qdeclarativegeoserviceprovider_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtLocation/6.12.0/QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/6.12.0/QtLocation/private/qdeclarativegeoserviceprovider_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QDeclarativePluginParameterForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN34QDeclarativePluginParameterForeign20qt_qmlMarker_foreignEv(
    QDeclarativePluginParameterForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QDeclarativePluginParameterForeign::~QDeclarativePluginParameterForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN34QDeclarativePluginParameterForeignD1Ev(
    QDeclarativePluginParameterForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QDeclarativePluginParameterForeign::QDeclarativePluginParameterForeign()
extern "C" Q_DECL_EXPORT
QDeclarativePluginParameterForeign *ritual_ZN34QDeclarativePluginParameterForeignC1Ev() {
  return new QDeclarativePluginParameterForeign();
}

//  QDeclarativePluginParameterForeign::QDeclarativePluginParameterForeign(co
//      nst QDeclarativePluginParameterForeign &other)
extern "C" Q_DECL_EXPORT
QDeclarativePluginParameterForeign *ritual_ZN34QDeclarativePluginParameterForeignC1ERKS_(
    const QDeclarativePluginParameterForeign *other) {
  return new QDeclarativePluginParameterForeign(*other);
}
