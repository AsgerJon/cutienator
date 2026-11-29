//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4proxy_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4proxy_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Heap::ProxyData::~ProxyData()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Heap9ProxyDataD1Ev(QV4::Heap::ProxyData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Heap::ProxyData::ProxyData()
extern "C" Q_DECL_EXPORT
QV4::Heap::ProxyData *ritual_ZN3QV44Heap9ProxyDataC1Ev() {
  return new QV4::Heap::ProxyData();
}

//  QV4::Heap::ProxyData::ProxyData(const QV4::Heap::ProxyData &other)
extern "C" Q_DECL_EXPORT
QV4::Heap::ProxyData *ritual_ZN3QV44Heap9ProxyDataC1ERKS1_(
    const QV4::Heap::ProxyData *other) {
  return new QV4::Heap::ProxyData(*other);
}
