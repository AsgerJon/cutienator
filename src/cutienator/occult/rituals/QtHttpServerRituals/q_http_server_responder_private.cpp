//  Written by dev_tooling.RitualGenerator from the records of
//  QtHttpServer/6.12.0/QtHttpServer/private/qhttpserverresponder_p.h, Qt
//  6.12.0.
//  Edited by hand on 2026-11-26: added are 8 rituals that lean on what moc
//  writes for a class of the part Qt keeps to itself, whose ritual file
//  carries moc's output, drafted by a copy of the generator that lets those
//  names through. A copy of a meta-object is a second one: 'qobject_cast'
//  between it and Qt's own does not match. Kept as it is when the generator
//  runs again.
#include <QtCore/private/qglobal_p.h>
#include <QtHttpServer/QtHttpServer>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtHttpServer/private/qhttpserverresponder_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtNetwork/qhttpheaders.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtHttpServer/qhttpserverresponder.h>
#include <QtHttpServer/qhttpserverrequest.h>
#include <QtHttpServer/qhttpserverresponse.h>
#include <QtHttpServer/private/qhttpserverresponder_p.h>
#include <QtHttpServer/private/qhttpserverliterals_p.h>
#include <QtHttpServer/private/qhttpserverrequest_p.h>
#include <QtHttpServer/private/qhttpserverresponse_p.h>
#include <QtHttpServer/private/qhttpserverstream_p.h>
#include <QtCore/qjsondocument.h>
#include <QtCore/qloggingcategory.h>
#include <memory>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qthttpserver/src/httpserver/qhttpserverresponder.cpp, line 106, as _ZN27QHttpServerResponderPrivateC1EP17QHttpServerStream
inline QHttpServerResponderPrivate::QHttpServerResponderPrivate(QHttpServerStream *stream) : stream(stream)
{
    Q_ASSERT(stream);
    QMetaObject::invokeMethod(stream, &QHttpServerStream::startHandlingRequest);
}

//  from ../qthttpserver/src/httpserver/qhttpserverresponder.cpp, line 115, as _ZN27QHttpServerResponderPrivateD1Ev
inline QHttpServerResponderPrivate::~QHttpServerResponderPrivate()
{
    Q_ASSERT(stream);
    QMetaObject::invokeMethod(stream, &QHttpServerStream::responderDestroyed, m_streamId);
}

//  from ../qthttpserver/src/httpserver/qhttpserverresponder.cpp, line 145, as _ZN27QHttpServerResponderPrivate5writeERK10QByteArrayRK12QHttpHeadersN20QHttpServerResponder10StatusCodeE
inline void QHttpServerResponderPrivate::write(const QByteArray &body, const QHttpHeaders &headers,
                                        QHttpServerResponder::StatusCode status)
{
    if (canceled)
        return;
    Q_ASSERT(stream);
    QMetaObject::invokeMethod(
            stream,
            qOverload<const QByteArray &, const QHttpHeaders &, QHttpServerResponder::StatusCode,
                      quint32>(&QHttpServerStream::write),
            body, headers, status, m_streamId);
}

//  from ../qthttpserver/src/httpserver/qhttpserverresponder.cpp, line 132, as _ZN27QHttpServerResponderPrivate5writeEN20QHttpServerResponder10StatusCodeE
inline void QHttpServerResponderPrivate::write(QHttpServerResponder::StatusCode status)
{
    if (canceled)
        return;
    Q_ASSERT(stream);
    QMetaObject::invokeMethod(
            stream, qOverload<QHttpServerResponder::StatusCode, quint32>(&QHttpServerStream::write),
            status, m_streamId);
}

//  from ../qthttpserver/src/httpserver/qhttpserverresponder.cpp, line 161, as _ZN27QHttpServerResponderPrivate5writeEP9QIODeviceRK12QHttpHeadersN20QHttpServerResponder10StatusCodeE
inline void QHttpServerResponderPrivate::write(QIODevice *data, const QHttpHeaders &headers,
                                        QHttpServerResponder::StatusCode status)
{
    if (canceled)
        return;
    Q_ASSERT(stream);
    Q_ASSERT(data);
    data->setParent(nullptr);
    data->moveToThread(stream->thread());
    QMetaObject::invokeMethod(
            stream,
            qOverload<QIODevice *, const QHttpHeaders &, QHttpServerResponder::StatusCode, quint32>(
                    &QHttpServerStream::write),
            data, headers, status, m_streamId);
}

//  from ../qthttpserver/src/httpserver/qhttpserverresponder.cpp, line 180, as _ZN27QHttpServerResponderPrivate17writeBeginChunkedERK12QHttpHeadersN20QHttpServerResponder10StatusCodeE
inline void QHttpServerResponderPrivate::writeBeginChunked(const QHttpHeaders &headers,
                                                    QHttpServerResponder::StatusCode status)
{
    if (canceled)
        return;
    Q_ASSERT(stream);
    QMetaObject::invokeMethod(stream, &QHttpServerStream::writeBeginChunked, headers, status,
                              m_streamId);
}

//  from ../qthttpserver/src/httpserver/qhttpserverresponder.cpp, line 193, as _ZN27QHttpServerResponderPrivate10writeChunkERK10QByteArray
inline void QHttpServerResponderPrivate::writeChunk(const QByteArray &data)
{
    if (canceled)
        return;
    Q_ASSERT(stream);
    QMetaObject::invokeMethod(stream, &QHttpServerStream::writeChunk, data, m_streamId);
}

//  from ../qthttpserver/src/httpserver/qhttpserverresponder.cpp, line 204, as _ZN27QHttpServerResponderPrivate15writeEndChunkedERK10QByteArrayRK12QHttpHeaders
inline void QHttpServerResponderPrivate::writeEndChunked(const QByteArray &data,
                                                  const QHttpHeaders &trailers)
{
    if (canceled)
        return;
    Q_ASSERT(stream);
    QMetaObject::invokeMethod(stream, &QHttpServerStream::writeEndChunked, data, trailers,
                              m_streamId);
}

//  from ../qthttpserver/src/httpserver/qhttpserverresponder.cpp, line 124, as _ZN27QHttpServerResponderPrivate6cancelEv
inline void QHttpServerResponderPrivate::cancel()
{
    canceled = true;
}
//  -----------------------------------------------------------------------

//  QHttpServerResponderPrivate::QHttpServerResponderPrivate(QHttpServerStrea
//      m *stream)
extern "C" Q_DECL_EXPORT
QHttpServerResponderPrivate *ritual_ZN27QHttpServerResponderPrivateC1EP17QHttpServerStream(
    QHttpServerStream *stream) {
  return new QHttpServerResponderPrivate(stream);
}

//  QHttpServerResponderPrivate::~QHttpServerResponderPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QHttpServerResponderPrivateD1Ev(
    QHttpServerResponderPrivate *self) {
  delete self;
}

//  void QHttpServerResponderPrivate::write(const QByteArray &body, const
//      QHttpHeaders &headers, QHttpServerResponder::StatusCode status)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QHttpServerResponderPrivate5writeERK10QByteArrayRK12QHttpHeadersN20QHttpServerResponder10StatusCodeE(
    QHttpServerResponderPrivate *self,
    const QByteArray *body,
    const QHttpHeaders *headers,
    QHttpServerResponder::StatusCode status) {
  self->write(*body, *headers, status);
}

//  void QHttpServerResponderPrivate::write(QHttpServerResponder::StatusCode
//      status)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QHttpServerResponderPrivate5writeEN20QHttpServerResponder10StatusCodeE(
    QHttpServerResponderPrivate *self,
    QHttpServerResponder::StatusCode status) {
  self->write(status);
}

//  void QHttpServerResponderPrivate::write(QIODevice *data, const
//      QHttpHeaders &headers, QHttpServerResponder::StatusCode status)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QHttpServerResponderPrivate5writeEP9QIODeviceRK12QHttpHeadersN20QHttpServerResponder10StatusCodeE(
    QHttpServerResponderPrivate *self,
    QIODevice *data,
    const QHttpHeaders *headers,
    QHttpServerResponder::StatusCode status) {
  self->write(data, *headers, status);
}

//  void QHttpServerResponderPrivate::writeBeginChunked(const QHttpHeaders
//      &headers, QHttpServerResponder::StatusCode status)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QHttpServerResponderPrivate17writeBeginChunkedERK12QHttpHeadersN20QHttpServerResponder10StatusCodeE(
    QHttpServerResponderPrivate *self,
    const QHttpHeaders *headers,
    QHttpServerResponder::StatusCode status) {
  self->writeBeginChunked(*headers, status);
}

//  void QHttpServerResponderPrivate::writeChunk(const QByteArray &body)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QHttpServerResponderPrivate10writeChunkERK10QByteArray(
    QHttpServerResponderPrivate *self,
    const QByteArray *body) {
  self->writeChunk(*body);
}

//  void QHttpServerResponderPrivate::writeEndChunked(const QByteArray &data,
//      const QHttpHeaders &trailers)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QHttpServerResponderPrivate15writeEndChunkedERK10QByteArrayRK12QHttpHeaders(
    QHttpServerResponderPrivate *self,
    const QByteArray *data,
    const QHttpHeaders *trailers) {
  self->writeEndChunked(*data, *trailers);
}

//  void QHttpServerResponderPrivate::cancel()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QHttpServerResponderPrivate6cancelEv(
    QHttpServerResponderPrivate *self) {
  self->cancel();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QHttpServerResponderPrivate::QHttpServerResponderPrivate(const
//      QHttpServerResponderPrivate &other)
extern "C" Q_DECL_EXPORT
QHttpServerResponderPrivate *ritual_ZN27QHttpServerResponderPrivateC1ERKS_(
    const QHttpServerResponderPrivate *other) {
  return new QHttpServerResponderPrivate(*other);
}

//  reads the data member quint32 QHttpServerResponderPrivate::m_streamId
extern "C" Q_DECL_EXPORT
quint32 ritual_get_27QHttpServerResponderPrivate10m_streamId(
    QHttpServerResponderPrivate *self) {
  return self->m_streamId;
}

//  writes the data member quint32 QHttpServerResponderPrivate::m_streamId
extern "C" Q_DECL_EXPORT
void ritual_set_27QHttpServerResponderPrivate10m_streamId(
    QHttpServerResponderPrivate *self,
    quint32 value) {
  self->m_streamId = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

#if !(defined(QT_DEBUG))
//  reads the data member QHttpServerStream *const
//      QHttpServerResponderPrivate::stream
extern "C" Q_DECL_EXPORT
QHttpServerStream *ritual_get_27QHttpServerResponderPrivate6stream(
    QHttpServerResponderPrivate *self) {
  return self->stream;
}
#endif  // !(defined(QT_DEBUG))

//  QHash<quint32, QHttpServerResponderPrivate *>: QHash<quint32,
//      QHttpServerResponderPrivate *>()
extern "C" Q_DECL_EXPORT
QHash<quint32, QHttpServerResponderPrivate *> *ritual_map_make_QHash_quint32_QHttpServerResponderPrivate_ptr() {
  return new QHash<quint32, QHttpServerResponderPrivate *>();
}

//  QHash<quint32, QHttpServerResponderPrivate *>: insert(const Key &key,
//      const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_quint32_QHttpServerResponderPrivate_ptr(
    QHash<quint32, QHttpServerResponderPrivate *> *self,
    quint32 key,
    QHttpServerResponderPrivate *value) {
  self->insert(key, value);
}

//  QHash<quint32, QHttpServerResponderPrivate *>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_quint32_QHttpServerResponderPrivate_ptr(
    const QHash<quint32, QHttpServerResponderPrivate *> *self) {
  return self->size();
}

//  QHash<quint32, QHttpServerResponderPrivate *>: the key at a place
extern "C" Q_DECL_EXPORT
quint32 ritual_map_key_QHash_quint32_QHttpServerResponderPrivate_ptr(
    const QHash<quint32, QHttpServerResponderPrivate *> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<quint32, QHttpServerResponderPrivate *>: the value at a place
extern "C" Q_DECL_EXPORT
QHttpServerResponderPrivate *ritual_map_value_QHash_quint32_QHttpServerResponderPrivate_ptr(
    const QHash<quint32, QHttpServerResponderPrivate *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<quint32, QHttpServerResponderPrivate *>: contains(const Key &key)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_quint32_QHttpServerResponderPrivate_ptr(
    const QHash<quint32, QHttpServerResponderPrivate *> *self,
    quint32 key) {
  return self->contains(key);
}

//  QHash<quint32, QHttpServerResponderPrivate *>: value(const Key &key)
//      const
extern "C" Q_DECL_EXPORT
QHttpServerResponderPrivate *ritual_map_get_QHash_quint32_QHttpServerResponderPrivate_ptr(
    const QHash<quint32, QHttpServerResponderPrivate *> *self,
    quint32 key) {
  return self->value(key);
}

//  QHash<quint32, QHttpServerResponderPrivate *>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_quint32_QHttpServerResponderPrivate_ptr(
    QHash<quint32, QHttpServerResponderPrivate *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QHttpServerResponderPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHttpServerResponderPrivate() {
  return new QMetaType(QMetaType::fromType<QHttpServerResponderPrivate>());
}

//  the QMetaType of QHash<quint32, QHttpServerResponderPrivate *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_quint32_QHttpServerResponderPrivate_ptr() {
  return new QMetaType(QMetaType::fromType<QHash<quint32, QHttpServerResponderPrivate *>>());
}

//  the QMetaAssociation of QHash<quint32, QHttpServerResponderPrivate *>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_quint32_QHttpServerResponderPrivate_ptr() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<quint32, QHttpServerResponderPrivate *>>());
}
