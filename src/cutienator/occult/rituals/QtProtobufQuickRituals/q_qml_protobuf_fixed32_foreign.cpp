//  Written by dev_tooling.RitualGenerator from the records of
//  QtProtobufQuick/6.12.0/QtProtobufQuick/private/qqmlprotobuftypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtProtobufQuick/QtProtobufQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtProtobufQuick/6.12.0/QtProtobufQuick/private/qqmlprotobuftypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlProtobufFixed32Foreign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQmlProtobufFixed32Foreign20qt_qmlMarker_foreignEv(
    QQmlProtobufFixed32Foreign *self) {
  self->qt_qmlMarker_foreign();
}

//  QQmlProtobufFixed32Foreign::~QQmlProtobufFixed32Foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQmlProtobufFixed32ForeignD1Ev(
    QQmlProtobufFixed32Foreign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlProtobufFixed32Foreign::QQmlProtobufFixed32Foreign()
extern "C" Q_DECL_EXPORT
QQmlProtobufFixed32Foreign *ritual_ZN26QQmlProtobufFixed32ForeignC1Ev() {
  return new QQmlProtobufFixed32Foreign();
}

//  QQmlProtobufFixed32Foreign::QQmlProtobufFixed32Foreign(const
//      QQmlProtobufFixed32Foreign &other)
extern "C" Q_DECL_EXPORT
QQmlProtobufFixed32Foreign *ritual_ZN26QQmlProtobufFixed32ForeignC1ERKS_(
    const QQmlProtobufFixed32Foreign *other) {
  return new QQmlProtobufFixed32Foreign(*other);
}
