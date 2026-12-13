//  Written by dev_tooling.RitualGenerator from the records of
//  QtGrpc/qgrpcoperationcontext.h, Qt 6.12.0. Changes made here are lost,
//  save ritual_cute_operation_context_serializer,
//  ritual_cute_operation_context_set_server_initial_metadata and
//  ritual_cute_operation_context_set_server_trailing_metadata, written by
//  hand on 2026-12-06 and kept by hand; see bin/dev_tooling/by_hand.txt.
//  Changed by hand on 2026-12-12 and kept by hand, see
//  bin/dev_tooling/by_hand.txt:
//  ritual_ZNKR21QGrpcOperationContext14serverMetadataEv,
//  ritual_ZNKR21QGrpcOperationContext21serverInitialMetadataEv,
//  ritual_ZNKR21QGrpcOperationContext22serverTrailingMetadataEv, each giving
//  a copy of the map.
#include <QtGrpc/qgrpcoperationcontext.h>
#include <QtCore/qstring.h>
#include <QtGrpc/qtgrpcnamespace.h>
#include <QtGrpc/qgrpccalloptions.h>
#include <QtCore/qlatin1stringview.h>
#include <QtCore/qmetatype.h>
#include <QtGrpc/qgrpcstatus.h>
#include <QtCore/qbytearray.h>
#include <QtGrpc/QtGrpc>
#include <QtGrpc/QGrpcCallOptions>
#include <memory>
#include <QtProtobuf/QAbstractProtobufSerializer>
#include <QtGrpc/QGrpcOperationContext>

//  const QMetaObject *QGrpcOperationContext::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK21QGrpcOperationContext10metaObjectEv(
    const QGrpcOperationContext *self) {
  return self->metaObject();
}

//  void *QGrpcOperationContext::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN21QGrpcOperationContext11qt_metacastEPKc(
    QGrpcOperationContext *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QGrpcOperationContext::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN21QGrpcOperationContext11qt_metacallEN11QMetaObject4CallEiPPv(
    QGrpcOperationContext *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QGrpcOperationContext::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN21QGrpcOperationContext2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QGrpcOperationContext::tr(s, c, n));
}


//  QGrpcOperationContext::~QGrpcOperationContext()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGrpcOperationContextD1Ev(QGrpcOperationContext *self) {
  delete self;
}

//  QLatin1StringView QGrpcOperationContext::method() const
extern "C" Q_DECL_EXPORT
QLatin1String *ritual_ZNK21QGrpcOperationContext6methodEv(
    const QGrpcOperationContext *self) {
  return new QLatin1String(self->method());
}

//  QLatin1StringView QGrpcOperationContext::service() const
extern "C" Q_DECL_EXPORT
QLatin1String *ritual_ZNK21QGrpcOperationContext7serviceEv(
    const QGrpcOperationContext *self) {
  return new QLatin1String(self->service());
}

//  QtGrpc::RpcDescriptor QGrpcOperationContext::descriptor() const
extern "C" Q_DECL_EXPORT
QtGrpc::RpcDescriptor *ritual_ZNK21QGrpcOperationContext10descriptorEv(
    const QGrpcOperationContext *self) {
  return new QtGrpc::RpcDescriptor(self->descriptor());
}

//  const QGrpcCallOptions &QGrpcOperationContext::callOptions() const
extern "C" Q_DECL_EXPORT
QGrpcCallOptions *ritual_ZNKR21QGrpcOperationContext11callOptionsEv(
    const QGrpcOperationContext *self) {
  return new QGrpcCallOptions(self->callOptions());
}

#if QT_DEPRECATED_SINCE(6, 13)
//  const QHash<QByteArray, QByteArray>
//      &QGrpcOperationContext::serverMetadata() const
//  By hand on 2026-12-12: a copy for Python, as the cute function takes
//  what it is given as its own. The address of Qt's own map was given
//  before, and Python freed it.
extern "C" Q_DECL_EXPORT
const QHash<QByteArray, QByteArray> *ritual_ZNKR21QGrpcOperationContext14serverMetadataEv(
    const QGrpcOperationContext *self) {
  return new QHash<QByteArray, QByteArray>(self->serverMetadata());
}
#endif  // QT_DEPRECATED_SINCE(6, 13)

#if QT_DEPRECATED_SINCE(6, 13)
//  void QGrpcOperationContext::setServerMetadata(const QHash<QByteArray,
//      QByteArray> &metadata)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGrpcOperationContext17setServerMetadataERK5QHashI10QByteArrayS1_E(
    QGrpcOperationContext *self,
    const QHash<QByteArray, QByteArray> *metadata) {
  self->setServerMetadata(*metadata);
}
#endif  // QT_DEPRECATED_SINCE(6, 13)

#if QT_DEPRECATED_SINCE(6, 13)
//  void QGrpcOperationContext::setServerMetadata(QHash<QByteArray,
//      QByteArray> &&metadata)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGrpcOperationContext17setServerMetadataEO5QHashI10QByteArrayS1_E(
    QGrpcOperationContext *self,
    QHash<QByteArray, QByteArray> *metadata) {
  self->setServerMetadata(std::move(*metadata));
}
#endif  // QT_DEPRECATED_SINCE(6, 13)

//  const QMultiHash<QByteArray, QByteArray>
//      &QGrpcOperationContext::serverInitialMetadata() const
//  By hand on 2026-12-12: a copy for Python, as the cute function takes
//  what it is given as its own. The address of Qt's own map was given
//  before, and Python freed it.
extern "C" Q_DECL_EXPORT
const QMultiHash<QByteArray, QByteArray> *ritual_ZNKR21QGrpcOperationContext21serverInitialMetadataEv(
    const QGrpcOperationContext *self) {
  return new QMultiHash<QByteArray, QByteArray>(
      self->serverInitialMetadata());
}

//  void
//      QGrpcOperationContext::setServerInitialMetadata(QMultiHash<QByteArray
//      , QByteArray> &&metadata)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGrpcOperationContext24setServerInitialMetadataEO10QMultiHashI10QByteArrayS1_E(
    QGrpcOperationContext *self,
    QMultiHash<QByteArray, QByteArray> *metadata) {
  self->setServerInitialMetadata(std::move(*metadata));
}

//  const QMultiHash<QByteArray, QByteArray>
//      &QGrpcOperationContext::serverTrailingMetadata() const
//  By hand on 2026-12-12: a copy for Python, as the cute function takes
//  what it is given as its own. The address of Qt's own map was given
//  before, and Python freed it.
extern "C" Q_DECL_EXPORT
const QMultiHash<QByteArray, QByteArray> *ritual_ZNKR21QGrpcOperationContext22serverTrailingMetadataEv(
    const QGrpcOperationContext *self) {
  return new QMultiHash<QByteArray, QByteArray>(
      self->serverTrailingMetadata());
}

//  void
//      QGrpcOperationContext::setServerTrailingMetadata(QMultiHash<QByteArra
//      y, QByteArray> &&metadata)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGrpcOperationContext25setServerTrailingMetadataEO10QMultiHashI10QByteArrayS1_E(
    QGrpcOperationContext *self,
    QMultiHash<QByteArray, QByteArray> *metadata) {
  self->setServerTrailingMetadata(std::move(*metadata));
}

//  QMetaType QGrpcOperationContext::responseMetaType() const
extern "C" Q_DECL_EXPORT
QMetaType *ritual_ZNK21QGrpcOperationContext16responseMetaTypeEv(
    const QGrpcOperationContext *self) {
  return new QMetaType(self->responseMetaType());
}

//  void QGrpcOperationContext::setResponseMetaType(QMetaType metaType)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGrpcOperationContext19setResponseMetaTypeE9QMetaType(
    QGrpcOperationContext *self,
    const QMetaType *metaType) {
  self->setResponseMetaType(*metaType);
}

//  std::shared_ptr<const QAbstractProtobufSerializer>
//      QGrpcOperationContext::serializer() const
extern "C" Q_DECL_EXPORT
std::shared_ptr<const QAbstractProtobufSerializer> *ritual_ZNK21QGrpcOperationContext10serializerEv(
    const QGrpcOperationContext *self) {
  return new std::shared_ptr<const QAbstractProtobufSerializer>(
      self->serializer());
}

//  quint64 QGrpcOperationContext::operationId() const
extern "C" Q_DECL_EXPORT
quint64 ritual_ZNK21QGrpcOperationContext11operationIdEv(
    const QGrpcOperationContext *self) {
  return self->operationId();
}

//  void QGrpcOperationContext::finished(const QGrpcStatus &status)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGrpcOperationContext8finishedERK11QGrpcStatus(
    QGrpcOperationContext *self,
    const QGrpcStatus *status) {
  self->finished(*status);
}

//  void QGrpcOperationContext::messageReceived(const QByteArray &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGrpcOperationContext15messageReceivedERK10QByteArray(
    QGrpcOperationContext *self,
    const QByteArray *data) {
  self->messageReceived(*data);
}

//  void QGrpcOperationContext::cancelRequested()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGrpcOperationContext15cancelRequestedEv(
    QGrpcOperationContext *self) {
  self->cancelRequested();
}

//  void QGrpcOperationContext::writeMessageRequested(const QByteArray &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGrpcOperationContext21writeMessageRequestedERK10QByteArray(
    QGrpcOperationContext *self,
    const QByteArray *data) {
  self->writeMessageRequested(*data);
}

//  void QGrpcOperationContext::writesDoneRequested()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGrpcOperationContext19writesDoneRequestedEv(
    QGrpcOperationContext *self) {
  self->writesDoneRequested();
}






//  bool QGrpcOperationContext::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QGrpcOperationContext5eventEP6QEvent(
    QGrpcOperationContext *self,
    QEvent *event) {
  return self->event(event);
}

//  a std::shared_ptr<const QAbstractProtobufSerializer> a ritual of
//      QGrpcOperationContext gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QGrpcOperationContext__std_shared_ptr_const_QAbstractProtobufSerializer(
    std::shared_ptr<const QAbstractProtobufSerializer> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtProtobuf/qabstractprotobufserializer.h>

//  a std::shared_ptr<QAbstractProtobufSerializer> Python holds (get)
extern "C" Q_DECL_EXPORT
QAbstractProtobufSerializer *ritual_get_QGrpcOperationContext__ssp_QAbstractProtobufSerializer(
    std::shared_ptr<QAbstractProtobufSerializer> *self) {
  return self->get();
}

//  a std::shared_ptr<QAbstractProtobufSerializer> Python holds (share)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QAbstractProtobufSerializer> *ritual_share_QGrpcOperationContext__ssp_QAbstractProtobufSerializer(
    QAbstractProtobufSerializer *self) {
  return new std::shared_ptr<QAbstractProtobufSerializer>(self);
}

//  a std::shared_ptr<QAbstractProtobufSerializer> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QGrpcOperationContext__ssp_QAbstractProtobufSerializer(
    std::shared_ptr<QAbstractProtobufSerializer> *self) {
  delete self;
}

//  Written by hand on 2026-12-06. Qt's two setters of the metadata the
//  server sent take the map as 'QMultiHash<QByteArray, QByteArray> &&',
//  which C++ may empty. Python keeps its own map valid, so each ritual
//  hands Qt a copy of it and leaves the one Python gave as it was.
#include <QtCore/qhash.h>
#include <utility>

//  void QGrpcOperationContext::setServerInitialMetadata(
//      QMultiHash<QByteArray, QByteArray> &&metadata), on a copy of the map
extern "C" Q_DECL_EXPORT
void ritual_cute_operation_context_set_server_initial_metadata(
    QGrpcOperationContext *self,
    const QMultiHash<QByteArray, QByteArray> *metadata) {
  QMultiHash<QByteArray, QByteArray> copy(*metadata);
  self->setServerInitialMetadata(std::move(copy));
}

//  void QGrpcOperationContext::setServerTrailingMetadata(
//      QMultiHash<QByteArray, QByteArray> &&metadata), on a copy of the map
extern "C" Q_DECL_EXPORT
void ritual_cute_operation_context_set_server_trailing_metadata(
    QGrpcOperationContext *self,
    const QMultiHash<QByteArray, QByteArray> *metadata) {
  QMultiHash<QByteArray, QByteArray> copy(*metadata);
  self->setServerTrailingMetadata(std::move(copy));
}

//  Written by hand on 2026-12-06. Qt's serializer() gives a
//  'std::shared_ptr<const QAbstractProtobufSerializer>'. Python has no
//  const, and holds the serializer of a channel by the pointer without
//  const (QAbstractGrpcChannel::serializer() gives that one, to the same
//  object), so this ritual gives a new copy of the pointer Qt gave, as
//  that type: it shares the count of Qt's own, and the rituals
//  ritual_get_QGrpcOperationContext__ssp_QAbstractProtobufSerializer and
//  ritual_drop_QGrpcOperationContext__ssp_QAbstractProtobufSerializer
//  above read it and let go of it. A pointer to none gives a pointer to
//  none.
//  std::shared_ptr<const QAbstractProtobufSerializer>
//      QGrpcOperationContext::serializer() const
extern "C" Q_DECL_EXPORT
std::shared_ptr<QAbstractProtobufSerializer> *
ritual_cute_operation_context_serializer(
    const QGrpcOperationContext *self) {
  return new std::shared_ptr<QAbstractProtobufSerializer>(
      std::const_pointer_cast<QAbstractProtobufSerializer>(
          self->serializer()));
}
