//  Written by dev_tooling.RitualGenerator from the records of QtQuickDialogs
//  2QuickImpl/6.12.0/QtQuickDialogs2QuickImpl/private/qtquickdialogs2quickim
//  plforeign_p.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuickDialogs2QuickImpl/6.12.0/QtQuickDialogs2QuickImpl/private/qtquickdialogs2quickimplglobal_p.h>
#include <QtQuickDialogs2QuickImpl/QtQuickDialogs2QuickImpl>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickDialogs2QuickImpl/6.12.0/QtQuickDialogs2QuickImpl/private/qtquickdialogs2quickimplforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQuickDialogForeign::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickDialogForeign22qt_qmlMarker_anonymousEv(
    QQuickDialogForeign *self) {
  self->qt_qmlMarker_anonymous();
}

//  void QQuickDialogForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickDialogForeign20qt_qmlMarker_foreignEv(
    QQuickDialogForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QQuickDialogForeign::~QQuickDialogForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickDialogForeignD1Ev(QQuickDialogForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickDialogForeign::QQuickDialogForeign()
extern "C" Q_DECL_EXPORT
QQuickDialogForeign *ritual_ZN19QQuickDialogForeignC1Ev() {
  return new QQuickDialogForeign();
}

//  QQuickDialogForeign::QQuickDialogForeign(const QQuickDialogForeign
//      &other)
extern "C" Q_DECL_EXPORT
QQuickDialogForeign *ritual_ZN19QQuickDialogForeignC1ERKS_(
    const QQuickDialogForeign *other) {
  return new QQuickDialogForeign(*other);
}
