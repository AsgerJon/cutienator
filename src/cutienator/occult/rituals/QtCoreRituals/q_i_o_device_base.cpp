//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qiodevicebase.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qiodevicebase.h>

//  QIODeviceBase::~QIODeviceBase()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QIODeviceBaseD1Ev(QIODeviceBase *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QIODeviceBase::QIODeviceBase()
extern "C" Q_DECL_EXPORT
QIODeviceBase *ritual_ZN13QIODeviceBaseC1Ev() {
  return new QIODeviceBase();
}
