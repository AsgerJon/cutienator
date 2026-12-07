//  Written by dev_tooling.RitualGenerator from the records of
//  QtGrpc/qgrpcinterceptor.h, Qt 6.12.0. Changes made here are lost.
#include <QtGrpc/qgrpcinterceptor.h>
#include <QtGrpc/qtgrpcnamespace.h>
#include <QtGrpc/qgrpccalloptions.h>

//  QGrpcInterceptionContext::~QGrpcInterceptionContext()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QGrpcInterceptionContextD1Ev(
    QGrpcInterceptionContext *self) {
  delete self;
}

//  quint32 QGrpcInterceptionContext::version() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK24QGrpcInterceptionContext7versionEv(
    const QGrpcInterceptionContext *self) {
  return self->version();
}

//  const QAbstractGrpcChannel &QGrpcInterceptionContext::channel() const
extern "C" Q_DECL_EXPORT
const QAbstractGrpcChannel *ritual_ZNKR24QGrpcInterceptionContext7channelEv(
    const QGrpcInterceptionContext *self) {
  return &(self->channel());
}

//  QtGrpc::RpcDescriptor QGrpcInterceptionContext::descriptor() const
extern "C" Q_DECL_EXPORT
QtGrpc::RpcDescriptor *ritual_ZNK24QGrpcInterceptionContext10descriptorEv(
    const QGrpcInterceptionContext *self) {
  return new QtGrpc::RpcDescriptor(self->descriptor());
}

//  const QGrpcCallOptions &QGrpcInterceptionContext::callOptions() const
extern "C" Q_DECL_EXPORT
QGrpcCallOptions *ritual_ZNKR24QGrpcInterceptionContext11callOptionsEv(
    const QGrpcInterceptionContext *self) {
  return new QGrpcCallOptions(self->callOptions());
}

//  quint64 QGrpcInterceptionContext::operationId() const
extern "C" Q_DECL_EXPORT
quint64 ritual_ZNK24QGrpcInterceptionContext11operationIdEv(
    const QGrpcInterceptionContext *self) {
  return self->operationId();
}

//  QGrpcInterceptionContext::QGrpcInterceptionContext(const
//      QAbstractGrpcChannel &channel, QGrpcOperationContext &context)
extern "C" Q_DECL_EXPORT
QGrpcInterceptionContext *ritual_ZN24QGrpcInterceptionContextC1ERK20QAbstractGrpcChannelR21QGrpcOperationContext(
    const QAbstractGrpcChannel *channel,
    QGrpcOperationContext *context) {
  return new QGrpcInterceptionContext(*channel, *context);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member const quint32 QGrpcInterceptionContext::m_version
extern "C" Q_DECL_EXPORT
quint32 ritual_get_24QGrpcInterceptionContext9m_version(
    QGrpcInterceptionContext *self) {
  return self->m_version;
}

//  reads the data member const QAbstractGrpcChannel *
//      QGrpcInterceptionContext::m_channel
extern "C" Q_DECL_EXPORT
const QAbstractGrpcChannel *ritual_get_24QGrpcInterceptionContext9m_channel(
    QGrpcInterceptionContext *self) {
  return self->m_channel;
}

//  writes the data member const QAbstractGrpcChannel *
//      QGrpcInterceptionContext::m_channel
extern "C" Q_DECL_EXPORT
void ritual_set_24QGrpcInterceptionContext9m_channel(
    QGrpcInterceptionContext *self,
    const QAbstractGrpcChannel *value) {
  self->m_channel = value;
}

//  reads the data member QGrpcOperationContext *
//      QGrpcInterceptionContext::m_operationContext
extern "C" Q_DECL_EXPORT
QGrpcOperationContext *ritual_get_24QGrpcInterceptionContext18m_operationContext(
    QGrpcInterceptionContext *self) {
  return self->m_operationContext;
}

//  writes the data member QGrpcOperationContext *
//      QGrpcInterceptionContext::m_operationContext
extern "C" Q_DECL_EXPORT
void ritual_set_24QGrpcInterceptionContext18m_operationContext(
    QGrpcInterceptionContext *self,
    QGrpcOperationContext *value) {
  self->m_operationContext = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGrpcInterceptionContext, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGrpcInterceptionContext() {
  return new QMetaType(QMetaType::fromType<QGrpcInterceptionContext>());
}
