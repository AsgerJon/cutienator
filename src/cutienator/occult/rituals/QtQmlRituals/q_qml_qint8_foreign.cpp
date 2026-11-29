//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlQint8Foreign::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlQint8Foreign22qt_qmlMarker_anonymousEv(
    QQmlQint8Foreign *self) {
  self->qt_qmlMarker_anonymous();
}

//  void QQmlQint8Foreign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlQint8Foreign20qt_qmlMarker_foreignEv(
    QQmlQint8Foreign *self) {
  self->qt_qmlMarker_foreign();
}

//  QQmlQint8Foreign::~QQmlQint8Foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlQint8ForeignD1Ev(QQmlQint8Foreign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlQint8Foreign::QQmlQint8Foreign()
extern "C" Q_DECL_EXPORT
QQmlQint8Foreign *ritual_ZN16QQmlQint8ForeignC1Ev() {
  return new QQmlQint8Foreign();
}

//  QQmlQint8Foreign::QQmlQint8Foreign(const QQmlQint8Foreign &other)
extern "C" Q_DECL_EXPORT
QQmlQint8Foreign *ritual_ZN16QQmlQint8ForeignC1ERKS_(
    const QQmlQint8Foreign *other) {
  return new QQmlQint8Foreign(*other);
}
