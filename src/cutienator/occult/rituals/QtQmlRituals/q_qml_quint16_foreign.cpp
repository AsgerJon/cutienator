//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlQuint16Foreign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlQuint16Foreign20qt_qmlMarker_foreignEv(
    QQmlQuint16Foreign *self) {
  self->qt_qmlMarker_foreign();
}

//  QQmlQuint16Foreign::~QQmlQuint16Foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlQuint16ForeignD1Ev(QQmlQuint16Foreign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlQuint16Foreign::QQmlQuint16Foreign()
extern "C" Q_DECL_EXPORT
QQmlQuint16Foreign *ritual_ZN18QQmlQuint16ForeignC1Ev() {
  return new QQmlQuint16Foreign();
}

//  QQmlQuint16Foreign::QQmlQuint16Foreign(const QQmlQuint16Foreign &other)
extern "C" Q_DECL_EXPORT
QQmlQuint16Foreign *ritual_ZN18QQmlQuint16ForeignC1ERKS_(
    const QQmlQuint16Foreign *other) {
  return new QQmlQuint16Foreign(*other);
}
