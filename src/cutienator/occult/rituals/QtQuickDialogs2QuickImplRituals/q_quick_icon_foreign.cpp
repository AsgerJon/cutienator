//  Written by dev_tooling.RitualGenerator from the records of QtQuickDialogs
//  2QuickImpl/6.12.0/QtQuickDialogs2QuickImpl/private/qtquickdialogs2quickim
//  plforeign_p.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuickDialogs2QuickImpl/6.12.0/QtQuickDialogs2QuickImpl/private/qtquickdialogs2quickimplglobal_p.h>
#include <QtQuickDialogs2QuickImpl/QtQuickDialogs2QuickImpl>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickDialogs2QuickImpl/6.12.0/QtQuickDialogs2QuickImpl/private/qtquickdialogs2quickimplforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQuickIconForeign::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickIconForeign22qt_qmlMarker_anonymousEv(
    QQuickIconForeign *self) {
  self->qt_qmlMarker_anonymous();
}

//  void QQuickIconForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickIconForeign20qt_qmlMarker_foreignEv(
    QQuickIconForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QQuickIconForeign::~QQuickIconForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickIconForeignD1Ev(QQuickIconForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickIconForeign::QQuickIconForeign()
extern "C" Q_DECL_EXPORT
QQuickIconForeign *ritual_ZN17QQuickIconForeignC1Ev() {
  return new QQuickIconForeign();
}

//  QQuickIconForeign::QQuickIconForeign(const QQuickIconForeign &other)
extern "C" Q_DECL_EXPORT
QQuickIconForeign *ritual_ZN17QQuickIconForeignC1ERKS_(
    const QQuickIconForeign *other) {
  return new QQuickIconForeign(*other);
}
