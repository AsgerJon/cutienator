//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qtcpsocket_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtNetwork/6.12.0/QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/qtcpsocket.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/6.12.0/QtNetwork/private/qtcpsocket_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QTcpSocket *QTcpSocketPrivate::q_func()
extern "C" Q_DECL_EXPORT
QTcpSocket *ritual_ZN17QTcpSocketPrivate6q_funcEv(QTcpSocketPrivate *self) {
  return self->q_func();
}

//  const QTcpSocket *QTcpSocketPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QTcpSocket *ritual_ZNK17QTcpSocketPrivate6q_funcEv(
    const QTcpSocketPrivate *self) {
  return self->q_func();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QTcpSocketPrivate::QTcpSocketPrivate()
extern "C" Q_DECL_EXPORT
QTcpSocketPrivate *ritual_ZN17QTcpSocketPrivateC1Ev() {
  return new QTcpSocketPrivate();
}
