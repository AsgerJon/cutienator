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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qbytearray.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member QMultiHash<QByteArray, QByteArray>
//      QGrpcOperationContextPrivate::serverInitialMetadata
extern "C" Q_DECL_EXPORT
QMultiHash<QByteArray, QByteArray> *ritual_get_28QGrpcOperationContextPrivate21serverInitialMetadata(
    QGrpcOperationContextPrivate *self) {
  return &self->serverInitialMetadata;
}

//  writes the data member QMultiHash<QByteArray, QByteArray>
//      QGrpcOperationContextPrivate::serverInitialMetadata
extern "C" Q_DECL_EXPORT
void ritual_set_28QGrpcOperationContextPrivate21serverInitialMetadata(
    QGrpcOperationContextPrivate *self,
    const QMultiHash<QByteArray, QByteArray> *value) {
  self->serverInitialMetadata = *value;
}

#if QT_DEPRECATED_SINCE(6, 13)
//  reads the data member QHash<QByteArray, QByteArray>
//      QGrpcOperationContextPrivate::deprServerInitialMetadata
extern "C" Q_DECL_EXPORT
QHash<QByteArray, QByteArray> *ritual_get_28QGrpcOperationContextPrivate25deprServerInitialMetadata(
    QGrpcOperationContextPrivate *self) {
  return &self->deprServerInitialMetadata;
}
#endif  // QT_DEPRECATED_SINCE(6, 13)

#if QT_DEPRECATED_SINCE(6, 13)
//  writes the data member QHash<QByteArray, QByteArray>
//      QGrpcOperationContextPrivate::deprServerInitialMetadata
extern "C" Q_DECL_EXPORT
void ritual_set_28QGrpcOperationContextPrivate25deprServerInitialMetadata(
    QGrpcOperationContextPrivate *self,
    const QHash<QByteArray, QByteArray> *value) {
  self->deprServerInitialMetadata = *value;
}
#endif  // QT_DEPRECATED_SINCE(6, 13)

//  reads the data member QMultiHash<QByteArray, QByteArray>
//      QGrpcOperationContextPrivate::serverTrailingMetadata
extern "C" Q_DECL_EXPORT
QMultiHash<QByteArray, QByteArray> *ritual_get_28QGrpcOperationContextPrivate22serverTrailingMetadata(
    QGrpcOperationContextPrivate *self) {
  return &self->serverTrailingMetadata;
}

//  writes the data member QMultiHash<QByteArray, QByteArray>
//      QGrpcOperationContextPrivate::serverTrailingMetadata
extern "C" Q_DECL_EXPORT
void ritual_set_28QGrpcOperationContextPrivate22serverTrailingMetadata(
    QGrpcOperationContextPrivate *self,
    const QMultiHash<QByteArray, QByteArray> *value) {
  self->serverTrailingMetadata = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtProtobuf/qabstractprotobufserializer.h>

//  reads the data member std::shared_ptr<QAbstractProtobufSerializer>
//      QGrpcOperationContextPrivate::serializer
extern "C" Q_DECL_EXPORT
std::shared_ptr<QAbstractProtobufSerializer> *ritual_get_28QGrpcOperationContextPrivate10serializer(
    QGrpcOperationContextPrivate *self) {
  return new std::shared_ptr<QAbstractProtobufSerializer>(self->serializer);
}

//  writes the data member std::shared_ptr<QAbstractProtobufSerializer>
//      QGrpcOperationContextPrivate::serializer
extern "C" Q_DECL_EXPORT
void ritual_set_28QGrpcOperationContextPrivate10serializer(
    QGrpcOperationContextPrivate *self,
    const std::shared_ptr<QAbstractProtobufSerializer> *value) {
  self->serializer = value ? *value : std::shared_ptr<QAbstractProtobufSerializer>();
}

//  a std::shared_ptr<QAbstractProtobufSerializer> Python holds (get)
extern "C" Q_DECL_EXPORT
QAbstractProtobufSerializer *ritual_get_QGrpcOperationContextPrivate__ssp_QAbstractProtobufSerializer(
    std::shared_ptr<QAbstractProtobufSerializer> *self) {
  return self->get();
}

//  a std::shared_ptr<QAbstractProtobufSerializer> Python holds (share)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QAbstractProtobufSerializer> *ritual_share_QGrpcOperationContextPrivate__ssp_QAbstractProtobufSerializer(
    QAbstractProtobufSerializer *self) {
  return new std::shared_ptr<QAbstractProtobufSerializer>(self);
}

//  a std::shared_ptr<QAbstractProtobufSerializer> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QGrpcOperationContextPrivate__ssp_QAbstractProtobufSerializer(
    std::shared_ptr<QAbstractProtobufSerializer> *self) {
  delete self;
}
