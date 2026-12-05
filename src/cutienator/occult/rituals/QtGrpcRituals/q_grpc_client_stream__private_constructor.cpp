//  Written by dev_tooling.RitualGenerator from the records of
//  QtGrpc/qgrpcstream.h, Qt 6.12.0. Changes made here are lost.
#include <QtGrpc/qgrpcstream.h>

//  QGrpcClientStream::PrivateConstructor::PrivateConstructor()
extern "C" Q_DECL_EXPORT
QGrpcClientStream::PrivateConstructor *ritual_ZN17QGrpcClientStream18PrivateConstructorC1Ev() {
  return new QGrpcClientStream::PrivateConstructor();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QGrpcClientStream::PrivateConstructor::~PrivateConstructor()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGrpcClientStream18PrivateConstructorD1Ev(
    QGrpcClientStream::PrivateConstructor *self) {
  delete self;
}
