//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlUrlForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlUrlForeign20qt_qmlMarker_foreignEv(
    QQmlUrlForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QQmlUrlForeign::~QQmlUrlForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlUrlForeignD1Ev(QQmlUrlForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlUrlForeign::QQmlUrlForeign()
extern "C" Q_DECL_EXPORT
QQmlUrlForeign *ritual_ZN14QQmlUrlForeignC1Ev() {
  return new QQmlUrlForeign();
}

//  QQmlUrlForeign::QQmlUrlForeign(const QQmlUrlForeign &other)
extern "C" Q_DECL_EXPORT
QQmlUrlForeign *ritual_ZN14QQmlUrlForeignC1ERKS_(
    const QQmlUrlForeign *other) {
  return new QQmlUrlForeign(*other);
}
