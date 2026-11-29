//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickitemsmodule_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquickitemsmodule_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QInputDeviceForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QInputDeviceForeign20qt_qmlMarker_foreignEv(
    QInputDeviceForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QInputDeviceForeign::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QInputDeviceForeign24qt_qmlMarker_uncreatableEv(
    QInputDeviceForeign *self) {
  self->qt_qmlMarker_uncreatable();
}

//  QInputDeviceForeign::~QInputDeviceForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QInputDeviceForeignD1Ev(QInputDeviceForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QInputDeviceForeign::QInputDeviceForeign()
extern "C" Q_DECL_EXPORT
QInputDeviceForeign *ritual_ZN19QInputDeviceForeignC1Ev() {
  return new QInputDeviceForeign();
}

//  QInputDeviceForeign::QInputDeviceForeign(const QInputDeviceForeign
//      &other)
extern "C" Q_DECL_EXPORT
QInputDeviceForeign *ritual_ZN19QInputDeviceForeignC1ERKS_(
    const QInputDeviceForeign *other) {
  return new QInputDeviceForeign(*other);
}
