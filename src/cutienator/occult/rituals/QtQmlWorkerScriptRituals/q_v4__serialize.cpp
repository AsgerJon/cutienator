//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlWorkerScript/6.12.0/QtQmlWorkerScript/private/qv4serialize_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQmlWorkerScript/6.12.0/QtQmlWorkerScript/private/qtqmlworkerscriptglobal_p.h>
#include <QtQmlWorkerScript/QtQmlWorkerScript>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlWorkerScript/6.12.0/QtQmlWorkerScript/private/qv4serialize_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Serialize::~Serialize()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV49SerializeD1Ev(QV4::Serialize *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Serialize::Serialize()
extern "C" Q_DECL_EXPORT
QV4::Serialize *ritual_ZN3QV49SerializeC1Ev() {
  return new QV4::Serialize();
}

//  QV4::Serialize::Serialize(const QV4::Serialize &other)
extern "C" Q_DECL_EXPORT
QV4::Serialize *ritual_ZN3QV49SerializeC1ERKS0_(
    const QV4::Serialize *other) {
  return new QV4::Serialize(*other);
}
