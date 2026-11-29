//  Written by dev_tooling.RitualGenerator from the records of QtQuickDialogs
//  2QuickImpl/6.12.0/QtQuickDialogs2QuickImpl/private/qtquickdialogs2quickim
//  plforeign_p.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuickDialogs2QuickImpl/6.12.0/QtQuickDialogs2QuickImpl/private/qtquickdialogs2quickimplglobal_p.h>
#include <QtQuickDialogs2QuickImpl/QtQuickDialogs2QuickImpl>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickDialogs2QuickImpl/6.12.0/QtQuickDialogs2QuickImpl/private/qtquickdialogs2quickimplforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQuickControlForeign::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickControlForeign22qt_qmlMarker_anonymousEv(
    QQuickControlForeign *self) {
  self->qt_qmlMarker_anonymous();
}

//  void QQuickControlForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickControlForeign20qt_qmlMarker_foreignEv(
    QQuickControlForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QQuickControlForeign::~QQuickControlForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickControlForeignD1Ev(QQuickControlForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickControlForeign::QQuickControlForeign()
extern "C" Q_DECL_EXPORT
QQuickControlForeign *ritual_ZN20QQuickControlForeignC1Ev() {
  return new QQuickControlForeign();
}

//  QQuickControlForeign::QQuickControlForeign(const QQuickControlForeign
//      &other)
extern "C" Q_DECL_EXPORT
QQuickControlForeign *ritual_ZN20QQuickControlForeignC1ERKS_(
    const QQuickControlForeign *other) {
  return new QQuickControlForeign(*other);
}
