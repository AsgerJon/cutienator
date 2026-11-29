//  Written by dev_tooling.RitualGenerator from the records of
//  QtBluetooth/qbluetoothuuid.h, Qt 6.12.0. Changes made here are lost.
#include <QtBluetooth/qtbluetoothglobal.h>
#if !defined(QT_SUPPORTS_INT128)
#include <QtBluetooth/qbluetoothuuid.h>

//  quint128::~quint128()
extern "C" Q_DECL_EXPORT
void ritual_ZN8quint128D1Ev(quint128 *self) {
  delete self;
}

#endif  // !defined(QT_SUPPORTS_INT128)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_SUPPORTS_INT128)

//  quint128::quint128()
extern "C" Q_DECL_EXPORT
quint128 *ritual_ZN8quint128C1Ev() {
  return new quint128();
}

//  quint128::quint128(const quint128 &other)
extern "C" Q_DECL_EXPORT
quint128 *ritual_ZN8quint128C1ERKS_(const quint128 *other) {
  return new quint128(*other);
}

#endif  // !defined(QT_SUPPORTS_INT128)
