//  Written by dev_tooling.RitualGenerator from the records of QtHttpServer/6
//  .12.0/QtHttpServer/private/qhttpserverhttp2protocolhandler_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtNetwork/qtnetworkglobal.h>
#include <QtHttpServer/qthttpserverglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(http) && QT_CONFIG(ssl)
#if QT_CONFIG(http)
#if QT_CONFIG(ssl)
#include <QtCore/private/qglobal_p.h>
#include <QtHttpServer/QtHttpServer>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtHttpServer/private/qhttpserverhttp2protocolhandler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QHttpServerHttp2Queue::~QHttpServerHttp2Queue()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QHttpServerHttp2QueueD1Ev(QHttpServerHttp2Queue *self) {
  delete self;
}

#endif  // QT_CONFIG(ssl)
#endif  // QT_CONFIG(http)
#endif  // QT_CONFIG(http) && QT_CONFIG(ssl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(http) && QT_CONFIG(ssl)
#if QT_CONFIG(http)
#if QT_CONFIG(ssl)

//  QHttpServerHttp2Queue::QHttpServerHttp2Queue()
extern "C" Q_DECL_EXPORT
QHttpServerHttp2Queue *ritual_ZN21QHttpServerHttp2QueueC1Ev() {
  return new QHttpServerHttp2Queue();
}

//  QHttpServerHttp2Queue::QHttpServerHttp2Queue(const QHttpServerHttp2Queue
//      &other)
extern "C" Q_DECL_EXPORT
QHttpServerHttp2Queue *ritual_ZN21QHttpServerHttp2QueueC1ERKS_(
    const QHttpServerHttp2Queue *other) {
  return new QHttpServerHttp2Queue(*other);
}

//  reads the data member bool QHttpServerHttp2Queue::allEnqueued
extern "C" Q_DECL_EXPORT
bool ritual_get_21QHttpServerHttp2Queue11allEnqueued(
    QHttpServerHttp2Queue *self) {
  return self->allEnqueued;
}

//  writes the data member bool QHttpServerHttp2Queue::allEnqueued
extern "C" Q_DECL_EXPORT
void ritual_set_21QHttpServerHttp2Queue11allEnqueued(
    QHttpServerHttp2Queue *self,
    bool value) {
  self->allEnqueued = value;
}

#endif  // QT_CONFIG(ssl)
#endif  // QT_CONFIG(http)
#endif  // QT_CONFIG(http) && QT_CONFIG(ssl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

#if QT_CONFIG(http) && QT_CONFIG(ssl)
#if QT_CONFIG(http)
#if QT_CONFIG(ssl)

//  QHash<quint32, QHttpServerHttp2Queue>: QHash<quint32,
//      QHttpServerHttp2Queue>()
extern "C" Q_DECL_EXPORT
QHash<quint32, QHttpServerHttp2Queue> *ritual_map_make_QHash_quint32_QHttpServerHttp2Queue() {
  return new QHash<quint32, QHttpServerHttp2Queue>();
}

//  QHash<quint32, QHttpServerHttp2Queue>: insert(const Key &key, const T
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_quint32_QHttpServerHttp2Queue(
    QHash<quint32, QHttpServerHttp2Queue> *self,
    quint32 key,
    const QHttpServerHttp2Queue *value) {
  self->insert(key, *value);
}

//  QHash<quint32, QHttpServerHttp2Queue>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_quint32_QHttpServerHttp2Queue(
    const QHash<quint32, QHttpServerHttp2Queue> *self) {
  return self->size();
}

//  QHash<quint32, QHttpServerHttp2Queue>: the key at a place
extern "C" Q_DECL_EXPORT
quint32 ritual_map_key_QHash_quint32_QHttpServerHttp2Queue(
    const QHash<quint32, QHttpServerHttp2Queue> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<quint32, QHttpServerHttp2Queue>: the value at a place
extern "C" Q_DECL_EXPORT
QHttpServerHttp2Queue *ritual_map_value_QHash_quint32_QHttpServerHttp2Queue(
    const QHash<quint32, QHttpServerHttp2Queue> *self,
    long long index) {
  return new QHttpServerHttp2Queue(*std::next(self->constBegin(), index));
}

//  QHash<quint32, QHttpServerHttp2Queue>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_quint32_QHttpServerHttp2Queue(
    const QHash<quint32, QHttpServerHttp2Queue> *self,
    quint32 key) {
  return self->contains(key);
}

//  QHash<quint32, QHttpServerHttp2Queue>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QHttpServerHttp2Queue *ritual_map_get_QHash_quint32_QHttpServerHttp2Queue(
    const QHash<quint32, QHttpServerHttp2Queue> *self,
    quint32 key) {
  return new QHttpServerHttp2Queue(self->value(key));
}

//  QHash<quint32, QHttpServerHttp2Queue>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_quint32_QHttpServerHttp2Queue(
    QHash<quint32, QHttpServerHttp2Queue> *self) {
  delete self;
}

#endif  // QT_CONFIG(ssl)
#endif  // QT_CONFIG(http)
#endif  // QT_CONFIG(http) && QT_CONFIG(ssl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(http) && QT_CONFIG(ssl)
#if QT_CONFIG(http)
#if QT_CONFIG(ssl)

//  the QMetaType of QHttpServerHttp2Queue, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHttpServerHttp2Queue() {
  return new QMetaType(QMetaType::fromType<QHttpServerHttp2Queue>());
}

//  the QMetaType of QHash<quint32, QHttpServerHttp2Queue>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_quint32_QHttpServerHttp2Queue() {
  return new QMetaType(QMetaType::fromType<QHash<quint32, QHttpServerHttp2Queue>>());
}

//  the QMetaAssociation of QHash<quint32, QHttpServerHttp2Queue>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_quint32_QHttpServerHttp2Queue() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<quint32, QHttpServerHttp2Queue>>());
}

#endif  // QT_CONFIG(ssl)
#endif  // QT_CONFIG(http)
#endif  // QT_CONFIG(http) && QT_CONFIG(ssl)
