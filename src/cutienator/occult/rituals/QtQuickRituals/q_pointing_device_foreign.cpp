//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickitemsmodule_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquickitemsmodule_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QPointingDeviceForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QPointingDeviceForeign20qt_qmlMarker_foreignEv(
    QPointingDeviceForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QPointingDeviceForeign::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QPointingDeviceForeign24qt_qmlMarker_uncreatableEv(
    QPointingDeviceForeign *self) {
  self->qt_qmlMarker_uncreatable();
}

//  QPointingDeviceForeign::~QPointingDeviceForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QPointingDeviceForeignD1Ev(QPointingDeviceForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QPointingDeviceForeign::QPointingDeviceForeign()
extern "C" Q_DECL_EXPORT
QPointingDeviceForeign *ritual_ZN22QPointingDeviceForeignC1Ev() {
  return new QPointingDeviceForeign();
}

//  QPointingDeviceForeign::QPointingDeviceForeign(const
//      QPointingDeviceForeign &other)
extern "C" Q_DECL_EXPORT
QPointingDeviceForeign *ritual_ZN22QPointingDeviceForeignC1ERKS_(
    const QPointingDeviceForeign *other) {
  return new QPointingDeviceForeign(*other);
}
