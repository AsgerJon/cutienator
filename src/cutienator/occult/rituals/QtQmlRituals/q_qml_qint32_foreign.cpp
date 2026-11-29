//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlQint32Foreign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlQint32Foreign20qt_qmlMarker_foreignEv(
    QQmlQint32Foreign *self) {
  self->qt_qmlMarker_foreign();
}

//  QQmlQint32Foreign::~QQmlQint32Foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlQint32ForeignD1Ev(QQmlQint32Foreign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlQint32Foreign::QQmlQint32Foreign()
extern "C" Q_DECL_EXPORT
QQmlQint32Foreign *ritual_ZN17QQmlQint32ForeignC1Ev() {
  return new QQmlQint32Foreign();
}

//  QQmlQint32Foreign::QQmlQint32Foreign(const QQmlQint32Foreign &other)
extern "C" Q_DECL_EXPORT
QQmlQint32Foreign *ritual_ZN17QQmlQint32ForeignC1ERKS_(
    const QQmlQint32Foreign *other) {
  return new QQmlQint32Foreign(*other);
}
