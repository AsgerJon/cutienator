//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickwindowmodule_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquickwindowmodule_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QWindowForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QWindowForeign20qt_qmlMarker_foreignEv(
    QWindowForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QWindowForeign::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QWindowForeign22qt_qmlMarker_anonymousEv(
    QWindowForeign *self) {
  self->qt_qmlMarker_anonymous();
}

//  QWindowForeign::~QWindowForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QWindowForeignD1Ev(QWindowForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QWindowForeign::QWindowForeign()
extern "C" Q_DECL_EXPORT
QWindowForeign *ritual_ZN14QWindowForeignC1Ev() {
  return new QWindowForeign();
}

//  QWindowForeign::QWindowForeign(const QWindowForeign &other)
extern "C" Q_DECL_EXPORT
QWindowForeign *ritual_ZN14QWindowForeignC1ERKS_(
    const QWindowForeign *other) {
  return new QWindowForeign(*other);
}
