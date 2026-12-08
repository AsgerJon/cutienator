//  Written by dev_tooling.RitualGenerator from the records of
//  QtGrpc/qgrpcstream.h, Qt 6.12.0. Changes made here are lost.
#include <QtGrpc/qgrpcstream.h>

//  QGrpcServerStream::PrivateConstructor::PrivateConstructor()
extern "C" Q_DECL_EXPORT
QGrpcServerStream::PrivateConstructor *ritual_ZN17QGrpcServerStream18PrivateConstructorC1Ev() {
  return new QGrpcServerStream::PrivateConstructor();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QGrpcServerStream::PrivateConstructor::~PrivateConstructor()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGrpcServerStream18PrivateConstructorD1Ev(
    QGrpcServerStream::PrivateConstructor *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGrpcServerStream::PrivateConstructor, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGrpcServerStream_PrivateConstructor() {
  return new QMetaType(QMetaType::fromType<QGrpcServerStream::PrivateConstructor>());
}
