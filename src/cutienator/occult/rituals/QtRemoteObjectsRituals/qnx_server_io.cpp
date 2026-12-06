//  Written by dev_tooling.RitualGenerator from the records of QtRemoteObject
//  s/6.12.0/QtRemoteObjects/private/qconnection_qnx_backend_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtRemoteObjects/qtremoteobjectglobal.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if defined(Q_OS_QNX)
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtRemoteObjects/QtRemoteObjects>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtRemoteObjects/6.12.0/QtRemoteObjects/private/qconnection_qnx_backend_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/QSharedPointer>
#include <QtRemoteObjects/QIOQnxSource>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtRemoteObjects/private/qconnection_qnx_backend_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtremoteobjects/src/remoteobjects/qconnection_qnx_backend.cpp, line 87, as _ZN11QnxServerIoC1E14QSharedPointerI12QIOQnxSourceEP7QObject
inline QnxServerIo::QnxServerIo(QSharedPointer<QIOQnxSource> conn, QObject *parent)
    : QtROServerIoDevice(parent), m_connection(conn)
{
    connect(conn.data(), &QIODevice::readyRead, this, &QtROServerIoDevice::readyRead);
    connect(conn.data(), &QIOQnxSource::disconnected, this, &QtROServerIoDevice::disconnected);
}

//  from ../qtremoteobjects/src/remoteobjects/qconnection_qnx_backend.cpp, line 94, as _ZNK11QnxServerIo10connectionEv
inline QIODevice *QnxServerIo::connection() const
{
    return m_connection.data();
}

//  from ../qtremoteobjects/src/remoteobjects/qconnection_qnx_backend.cpp, line 99, as _ZN11QnxServerIo7doCloseEv
inline void QnxServerIo::doClose()
{
    m_connection->close();
}
//  -----------------------------------------------------------------------

//  QnxServerIo::QnxServerIo(QSharedPointer<QIOQnxSource> conn, QObject
//      *parent)
extern "C" Q_DECL_EXPORT
QnxServerIo *ritual_ZN11QnxServerIoC1E14QSharedPointerI12QIOQnxSourceEP7QObject(
    const QSharedPointer<QIOQnxSource> *conn,
    QObject *parent) {
  return new QnxServerIo(*conn, parent);
}

//  QIODevice *QnxServerIo::connection() const
extern "C" Q_DECL_EXPORT
QIODevice *ritual_ZNK11QnxServerIo10connectionEv(const QnxServerIo *self) {
  return self->connection();
}

//  void QnxServerIo::doClose()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QnxServerIo7doCloseEv(QnxServerIo *self) {
  self->doClose();
}

#endif  // defined(Q_OS_QNX)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if defined(Q_OS_QNX)

//  reads the data member QSharedPointer<QIOQnxSource>
//      QnxServerIo::m_connection
extern "C" Q_DECL_EXPORT
QSharedPointer<QIOQnxSource> *ritual_get_11QnxServerIo12m_connection(
    QnxServerIo *self) {
  return new QSharedPointer<QIOQnxSource>(self->m_connection);
}

//  writes the data member QSharedPointer<QIOQnxSource>
//      QnxServerIo::m_connection
extern "C" Q_DECL_EXPORT
void ritual_set_11QnxServerIo12m_connection(
    QnxServerIo *self,
    const QSharedPointer<QIOQnxSource> *value) {
  self->m_connection = value ? *value : QSharedPointer<QIOQnxSource>();
}

//  a QSharedPointer<QIOQnxSource> Python holds (get)
extern "C" Q_DECL_EXPORT
QIOQnxSource *ritual_get_QnxServerIo__qsp_QIOQnxSource(
    QSharedPointer<QIOQnxSource> *self) {
  return self->get();
}

//  a QSharedPointer<QIOQnxSource> Python holds (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<QIOQnxSource> *ritual_share_QnxServerIo__qsp_QIOQnxSource(
    QIOQnxSource *self) {
  return new QSharedPointer<QIOQnxSource>(self);
}

//  a QSharedPointer<QIOQnxSource> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QnxServerIo__qsp_QIOQnxSource(
    QSharedPointer<QIOQnxSource> *self) {
  delete self;
}

#endif  // defined(Q_OS_QNX)
