//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlQint16Foreign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlQint16Foreign20qt_qmlMarker_foreignEv(
    QQmlQint16Foreign *self) {
  self->qt_qmlMarker_foreign();
}

//  QQmlQint16Foreign::~QQmlQint16Foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlQint16ForeignD1Ev(QQmlQint16Foreign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlQint16Foreign::QQmlQint16Foreign()
extern "C" Q_DECL_EXPORT
QQmlQint16Foreign *ritual_ZN17QQmlQint16ForeignC1Ev() {
  return new QQmlQint16Foreign();
}

//  QQmlQint16Foreign::QQmlQint16Foreign(const QQmlQint16Foreign &other)
extern "C" Q_DECL_EXPORT
QQmlQint16Foreign *ritual_ZN17QQmlQint16ForeignC1ERKS_(
    const QQmlQint16Foreign *other) {
  return new QQmlQint16Foreign(*other);
}
