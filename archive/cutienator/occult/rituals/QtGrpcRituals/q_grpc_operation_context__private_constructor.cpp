//  Written by dev_tooling.RitualGenerator from the records of
//  QtGrpc/qgrpcoperationcontext.h, Qt 6.12.0. Changes made here are lost.
#include <QtGrpc/qgrpcoperationcontext.h>

//  QGrpcOperationContext::PrivateConstructor::PrivateConstructor()
extern "C" Q_DECL_EXPORT
QGrpcOperationContext::PrivateConstructor *ritual_ZN21QGrpcOperationContext18PrivateConstructorC1Ev() {
  return new QGrpcOperationContext::PrivateConstructor();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QGrpcOperationContext::PrivateConstructor::~PrivateConstructor()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGrpcOperationContext18PrivateConstructorD1Ev(
    QGrpcOperationContext::PrivateConstructor *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGrpcOperationContext::PrivateConstructor, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGrpcOperationContext_PrivateConstructor() {
  return new QMetaType(QMetaType::fromType<QGrpcOperationContext::PrivateConstructor>());
}
