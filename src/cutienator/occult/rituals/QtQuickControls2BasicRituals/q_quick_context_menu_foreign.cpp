//  Written by dev_tooling.RitualGenerator from the records of QtQuickControl
//  s2Basic/6.12.0/QtQuickControls2Basic/private/qtquickcontrols2basicforeign
//  _p.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtQuickControls2Basic/QtQuickControls2Basic>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickControls2Basic/6.12.0/QtQuickControls2Basic/private/qtquickcontrols2basicforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQuickContextMenuForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuickContextMenuForeign20qt_qmlMarker_foreignEv(
    QQuickContextMenuForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QQuickContextMenuForeign::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuickContextMenuForeign24qt_qmlMarker_uncreatableEv(
    QQuickContextMenuForeign *self) {
  self->qt_qmlMarker_uncreatable();
}

//  QQuickContextMenuForeign::~QQuickContextMenuForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuickContextMenuForeignD1Ev(
    QQuickContextMenuForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickContextMenuForeign::QQuickContextMenuForeign()
extern "C" Q_DECL_EXPORT
QQuickContextMenuForeign *ritual_ZN24QQuickContextMenuForeignC1Ev() {
  return new QQuickContextMenuForeign();
}

//  QQuickContextMenuForeign::QQuickContextMenuForeign(const
//      QQuickContextMenuForeign &other)
extern "C" Q_DECL_EXPORT
QQuickContextMenuForeign *ritual_ZN24QQuickContextMenuForeignC1ERKS_(
    const QQuickContextMenuForeign *other) {
  return new QQuickContextMenuForeign(*other);
}
