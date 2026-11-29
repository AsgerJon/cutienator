//  Written by dev_tooling.RitualGenerator from the records of
//  QtCoap/6.12.0/QtCoap/private/qcoapprotocol_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCoap/QtCoap>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCoap/6.12.0/QtCoap/private/qcoapprotocol_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  CoapExchangeData::~CoapExchangeData()
extern "C" Q_DECL_EXPORT
void ritual_ZN16CoapExchangeDataD1Ev(CoapExchangeData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  CoapExchangeData::CoapExchangeData()
extern "C" Q_DECL_EXPORT
CoapExchangeData *ritual_ZN16CoapExchangeDataC1Ev() {
  return new CoapExchangeData();
}

//  CoapExchangeData::CoapExchangeData(const CoapExchangeData &other)
extern "C" Q_DECL_EXPORT
CoapExchangeData *ritual_ZN16CoapExchangeDataC1ERKS_(
    const CoapExchangeData *other) {
  return new CoapExchangeData(*other);
}
