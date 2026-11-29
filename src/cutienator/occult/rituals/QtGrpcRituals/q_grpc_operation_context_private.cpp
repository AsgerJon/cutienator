//  Written by dev_tooling.RitualGenerator from the records of
//  QtGrpc/6.12.0/QtGrpc/private/qgrpcoperationcontext_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtGrpc/qgrpcoperationcontext.h>
#include <QtGrpc/QtGrpc>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGrpc/6.12.0/QtGrpc/private/qgrpcoperationcontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGrpc/qgrpccalloptions.h>

//  QGrpcOperationContext *QGrpcOperationContextPrivate::q_func()
extern "C" Q_DECL_EXPORT
QGrpcOperationContext *ritual_ZN28QGrpcOperationContextPrivate6q_funcEv(
    QGrpcOperationContextPrivate *self) {
  return self->q_func();
}

//  const QGrpcOperationContext *QGrpcOperationContextPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QGrpcOperationContext *ritual_ZNK28QGrpcOperationContextPrivate6q_funcEv(
    const QGrpcOperationContextPrivate *self) {
  return self->q_func();
}

//  QGrpcOperationContextPrivate::QGrpcOperationContextPrivate(QtGrpc::RpcDes
//      criptor &&descriptor_, QGrpcCallOptions options_,
//      std::shared_ptr<QAbstractProtobufSerializer> &&serializer_, quint64
//      operationId_)
extern "C" Q_DECL_EXPORT
QGrpcOperationContextPrivate *ritual_ZN28QGrpcOperationContextPrivateC1EON6QtGrpc13RpcDescriptorE16QGrpcCallOptionsOSt10shared_ptrI27QAbstractProtobufSerializerEy(
    QtGrpc::RpcDescriptor *descriptor_,
    const QGrpcCallOptions *options_,
    std::shared_ptr<QAbstractProtobufSerializer> *serializer_,
    quint64 operationId_) {
  return new QGrpcOperationContextPrivate(
      std::move(*descriptor_),
      *options_,
      std::move(*serializer_),
      operationId_);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGrpc/qtgrpcnamespace.h>
#include <QtCore/qmetatype.h>

//  reads the data member QtGrpc::RpcDescriptor
//      QGrpcOperationContextPrivate::descriptor
extern "C" Q_DECL_EXPORT
QtGrpc::RpcDescriptor *ritual_get_28QGrpcOperationContextPrivate10descriptor(
    QGrpcOperationContextPrivate *self) {
  return &self->descriptor;
}

//  writes the data member QtGrpc::RpcDescriptor
//      QGrpcOperationContextPrivate::descriptor
extern "C" Q_DECL_EXPORT
void ritual_set_28QGrpcOperationContextPrivate10descriptor(
    QGrpcOperationContextPrivate *self,
    const QtGrpc::RpcDescriptor *value) {
  self->descriptor = *value;
}

//  reads the data member QGrpcCallOptions
//      QGrpcOperationContextPrivate::options
extern "C" Q_DECL_EXPORT
QGrpcCallOptions *ritual_get_28QGrpcOperationContextPrivate7options(
    QGrpcOperationContextPrivate *self) {
  return &self->options;
}

//  writes the data member QGrpcCallOptions
//      QGrpcOperationContextPrivate::options
extern "C" Q_DECL_EXPORT
void ritual_set_28QGrpcOperationContextPrivate7options(
    QGrpcOperationContextPrivate *self,
    const QGrpcCallOptions *value) {
  self->options = *value;
}

//  reads the data member QMetaType
//      QGrpcOperationContextPrivate::responseMetaType
extern "C" Q_DECL_EXPORT
QMetaType *ritual_get_28QGrpcOperationContextPrivate16responseMetaType(
    QGrpcOperationContextPrivate *self) {
  return &self->responseMetaType;
}

//  writes the data member QMetaType
//      QGrpcOperationContextPrivate::responseMetaType
extern "C" Q_DECL_EXPORT
void ritual_set_28QGrpcOperationContextPrivate16responseMetaType(
    QGrpcOperationContextPrivate *self,
    const QMetaType *value) {
  self->responseMetaType = *value;
}

//  reads the data member const quint64
//      QGrpcOperationContextPrivate::operationId
extern "C" Q_DECL_EXPORT
quint64 ritual_get_28QGrpcOperationContextPrivate11operationId(
    QGrpcOperationContextPrivate *self) {
  return self->operationId;
}
