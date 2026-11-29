//  Written by dev_tooling.RitualGenerator from the records of
//  QtProtobufQuick/6.12.0/QtProtobufQuick/private/qqmlprotobuftypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtProtobufQuick/QtProtobufQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtProtobufQuick/6.12.0/QtProtobufQuick/private/qqmlprotobuftypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlProtobufInt32Foreign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQmlProtobufInt32Foreign20qt_qmlMarker_foreignEv(
    QQmlProtobufInt32Foreign *self) {
  self->qt_qmlMarker_foreign();
}

//  QQmlProtobufInt32Foreign::~QQmlProtobufInt32Foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQmlProtobufInt32ForeignD1Ev(
    QQmlProtobufInt32Foreign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlProtobufInt32Foreign::QQmlProtobufInt32Foreign()
extern "C" Q_DECL_EXPORT
QQmlProtobufInt32Foreign *ritual_ZN24QQmlProtobufInt32ForeignC1Ev() {
  return new QQmlProtobufInt32Foreign();
}

//  QQmlProtobufInt32Foreign::QQmlProtobufInt32Foreign(const
//      QQmlProtobufInt32Foreign &other)
extern "C" Q_DECL_EXPORT
QQmlProtobufInt32Foreign *ritual_ZN24QQmlProtobufInt32ForeignC1ERKS_(
    const QQmlProtobufInt32Foreign *other) {
  return new QQmlProtobufInt32Foreign(*other);
}
