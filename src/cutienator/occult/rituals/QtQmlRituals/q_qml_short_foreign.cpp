//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlShortForeign::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlShortForeign22qt_qmlMarker_anonymousEv(
    QQmlShortForeign *self) {
  self->qt_qmlMarker_anonymous();
}

//  void QQmlShortForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlShortForeign20qt_qmlMarker_foreignEv(
    QQmlShortForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QQmlShortForeign::~QQmlShortForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlShortForeignD1Ev(QQmlShortForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlShortForeign::QQmlShortForeign()
extern "C" Q_DECL_EXPORT
QQmlShortForeign *ritual_ZN16QQmlShortForeignC1Ev() {
  return new QQmlShortForeign();
}

//  QQmlShortForeign::QQmlShortForeign(const QQmlShortForeign &other)
extern "C" Q_DECL_EXPORT
QQmlShortForeign *ritual_ZN16QQmlShortForeignC1ERKS_(
    const QQmlShortForeign *other) {
  return new QQmlShortForeign(*other);
}
