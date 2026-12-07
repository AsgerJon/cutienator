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

//  QHttpServerHttp2Data::~QHttpServerHttp2Data()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QHttpServerHttp2DataD1Ev(QHttpServerHttp2Data *self) {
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

//  QHttpServerHttp2Data::QHttpServerHttp2Data()
extern "C" Q_DECL_EXPORT
QHttpServerHttp2Data *ritual_ZN20QHttpServerHttp2DataC1Ev() {
  return new QHttpServerHttp2Data();
}

//  QHttpServerHttp2Data::QHttpServerHttp2Data(const QHttpServerHttp2Data
//      &other)
extern "C" Q_DECL_EXPORT
QHttpServerHttp2Data *ritual_ZN20QHttpServerHttp2DataC1ERKS_(
    const QHttpServerHttp2Data *other) {
  return new QHttpServerHttp2Data(*other);
}

//  reads the data member qsizetype QHttpServerHttp2Data::numberOfHeaders
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_20QHttpServerHttp2Data15numberOfHeaders(
    QHttpServerHttp2Data *self) {
  return self->numberOfHeaders;
}

//  writes the data member qsizetype QHttpServerHttp2Data::numberOfHeaders
extern "C" Q_DECL_EXPORT
void ritual_set_20QHttpServerHttp2Data15numberOfHeaders(
    QHttpServerHttp2Data *self,
    qsizetype value) {
  self->numberOfHeaders = value;
}

//  reads the data member qsizetype QHttpServerHttp2Data::headersSize
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_20QHttpServerHttp2Data11headersSize(
    QHttpServerHttp2Data *self) {
  return self->headersSize;
}

//  writes the data member qsizetype QHttpServerHttp2Data::headersSize
extern "C" Q_DECL_EXPORT
void ritual_set_20QHttpServerHttp2Data11headersSize(
    QHttpServerHttp2Data *self,
    qsizetype value) {
  self->headersSize = value;
}

//  reads the data member qsizetype QHttpServerHttp2Data::dataSize
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_20QHttpServerHttp2Data8dataSize(
    QHttpServerHttp2Data *self) {
  return self->dataSize;
}

//  writes the data member qsizetype QHttpServerHttp2Data::dataSize
extern "C" Q_DECL_EXPORT
void ritual_set_20QHttpServerHttp2Data8dataSize(
    QHttpServerHttp2Data *self,
    qsizetype value) {
  self->dataSize = value;
}

//  reads the data member bool QHttpServerHttp2Data::done
extern "C" Q_DECL_EXPORT
bool ritual_get_20QHttpServerHttp2Data4done(QHttpServerHttp2Data *self) {
  return self->done;
}

//  writes the data member bool QHttpServerHttp2Data::done
extern "C" Q_DECL_EXPORT
void ritual_set_20QHttpServerHttp2Data4done(
    QHttpServerHttp2Data *self,
    bool value) {
  self->done = value;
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

//  QHash<quint32, QHttpServerHttp2Data>: QHash<quint32,
//      QHttpServerHttp2Data>()
extern "C" Q_DECL_EXPORT
QHash<quint32, QHttpServerHttp2Data> *ritual_map_make_QHash_quint32_QHttpServerHttp2Data() {
  return new QHash<quint32, QHttpServerHttp2Data>();
}

//  QHash<quint32, QHttpServerHttp2Data>: insert(const Key &key, const T
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_quint32_QHttpServerHttp2Data(
    QHash<quint32, QHttpServerHttp2Data> *self,
    quint32 key,
    const QHttpServerHttp2Data *value) {
  self->insert(key, *value);
}

//  QHash<quint32, QHttpServerHttp2Data>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_quint32_QHttpServerHttp2Data(
    const QHash<quint32, QHttpServerHttp2Data> *self) {
  return self->size();
}

//  QHash<quint32, QHttpServerHttp2Data>: the key at a place
extern "C" Q_DECL_EXPORT
quint32 ritual_map_key_QHash_quint32_QHttpServerHttp2Data(
    const QHash<quint32, QHttpServerHttp2Data> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<quint32, QHttpServerHttp2Data>: the value at a place
extern "C" Q_DECL_EXPORT
QHttpServerHttp2Data *ritual_map_value_QHash_quint32_QHttpServerHttp2Data(
    const QHash<quint32, QHttpServerHttp2Data> *self,
    long long index) {
  return new QHttpServerHttp2Data(*std::next(self->constBegin(), index));
}

//  QHash<quint32, QHttpServerHttp2Data>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_quint32_QHttpServerHttp2Data(
    const QHash<quint32, QHttpServerHttp2Data> *self,
    quint32 key) {
  return self->contains(key);
}

//  QHash<quint32, QHttpServerHttp2Data>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QHttpServerHttp2Data *ritual_map_get_QHash_quint32_QHttpServerHttp2Data(
    const QHash<quint32, QHttpServerHttp2Data> *self,
    quint32 key) {
  return new QHttpServerHttp2Data(self->value(key));
}

//  QHash<quint32, QHttpServerHttp2Data>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_quint32_QHttpServerHttp2Data(
    QHash<quint32, QHttpServerHttp2Data> *self) {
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

//  the QMetaType of QHttpServerHttp2Data, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHttpServerHttp2Data() {
  return new QMetaType(QMetaType::fromType<QHttpServerHttp2Data>());
}

//  the QMetaType of QHash<quint32, QHttpServerHttp2Data>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_quint32_QHttpServerHttp2Data() {
  return new QMetaType(QMetaType::fromType<QHash<quint32, QHttpServerHttp2Data>>());
}

//  the QMetaAssociation of QHash<quint32, QHttpServerHttp2Data>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_quint32_QHttpServerHttp2Data() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<quint32, QHttpServerHttp2Data>>());
}

#endif  // QT_CONFIG(ssl)
#endif  // QT_CONFIG(http)
#endif  // QT_CONFIG(http) && QT_CONFIG(ssl)
