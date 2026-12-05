//  Written by dev_tooling.RitualGenerator from the records of
//  QtGrpc/qgrpccallreply.h, Qt 6.12.0. Changes made here are lost.
#include <QtGrpc/qgrpccallreply.h>

//  QGrpcCallReply::PrivateConstructor::PrivateConstructor()
extern "C" Q_DECL_EXPORT
QGrpcCallReply::PrivateConstructor *ritual_ZN14QGrpcCallReply18PrivateConstructorC1Ev() {
  return new QGrpcCallReply::PrivateConstructor();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QGrpcCallReply::PrivateConstructor::~PrivateConstructor()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QGrpcCallReply18PrivateConstructorD1Ev(
    QGrpcCallReply::PrivateConstructor *self) {
  delete self;
}
