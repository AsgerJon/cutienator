//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qnativesocketengine_p_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtNetwork/6.12.0/QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/6.12.0/QtNetwork/private/qnativesocketengine_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  qt_sockaddr::~qt_sockaddr()
extern "C" Q_DECL_EXPORT
void ritual_ZN11qt_sockaddrD1Ev(qt_sockaddr *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  qt_sockaddr::qt_sockaddr()
extern "C" Q_DECL_EXPORT
qt_sockaddr *ritual_ZN11qt_sockaddrC1Ev() {
  return new qt_sockaddr();
}

//  qt_sockaddr::qt_sockaddr(const qt_sockaddr &other)
extern "C" Q_DECL_EXPORT
qt_sockaddr *ritual_ZN11qt_sockaddrC1ERKS_(const qt_sockaddr *other) {
  return new qt_sockaddr(*other);
}
