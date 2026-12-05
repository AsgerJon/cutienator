//  Written by dev_tooling.RitualGenerator from the records of
//  QtGrpc/qgrpcstream.h, Qt 6.12.0. Changes made here are lost.
#include <QtGrpc/qgrpcstream.h>

//  QGrpcBidiStream::PrivateConstructor::PrivateConstructor()
extern "C" Q_DECL_EXPORT
QGrpcBidiStream::PrivateConstructor *ritual_ZN15QGrpcBidiStream18PrivateConstructorC1Ev() {
  return new QGrpcBidiStream::PrivateConstructor();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QGrpcBidiStream::PrivateConstructor::~PrivateConstructor()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGrpcBidiStream18PrivateConstructorD1Ev(
    QGrpcBidiStream::PrivateConstructor *self) {
  delete self;
}
