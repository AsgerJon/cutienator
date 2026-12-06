//  Written by dev_tooling.RitualGenerator from the records of
//  QtRemoteObjects/qconnectionfactories.h, Qt 6.12.0. Changes made here are
//  lost. Edited by hand on 2026-12-06: ritual_cute_register_server_type, for
//  QtROServerFactory.registerType.
#include <QtCore/private/qglobal_p.h>
#include <QtRemoteObjects/qconnectionfactories.h>
#include <QtCore/qurl.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtRemoteObjects/private/qconnection_tcpip_backend_p.h>
#include <QtNetwork/qhostinfo.h>
#include <QtRemoteObjects/private/qconnection_local_backend_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtremoteobjects/src/remoteobjects/qconnection_tcpip_backend.cpp, line 115, as _ZN13TcpServerImplC1EP7QObject
inline TcpServerImpl::TcpServerImpl(QObject *parent)
    : QConnectionAbstractServer(parent)
{
    connect(&m_server, &QTcpServer::newConnection, this, &QConnectionAbstractServer::newConnection);
}

//  from ../qtremoteobjects/src/remoteobjects/qconnection_local_backend.cpp, line 113, as _ZN15LocalServerImplC1EP7QObject
inline LocalServerImpl::LocalServerImpl(QObject *parent)
    : QConnectionAbstractServer(parent)
{
    connect(&m_server, &QLocalServer::newConnection, this, &QConnectionAbstractServer::newConnection);
}

//  from ../qtremoteobjects/src/remoteobjects/qconnection_local_backend.cpp, line 187, as _ZN23AbstractLocalServerImplC1EP7QObject
#if defined(Q_OS_LINUX)
inline AbstractLocalServerImpl::AbstractLocalServerImpl(QObject *parent)
    : LocalServerImpl(parent)
{
    m_server.setSocketOptions(QLocalServer::AbstractNamespaceOption);
}
#endif  // defined(Q_OS_LINUX)

//  from ../qtremoteobjects/src/remoteobjects/qconnection_local_backend.cpp, line 119, as _ZN15LocalServerImplD2Ev
inline LocalServerImpl::~LocalServerImpl()
{
    m_server.close();
}
//  -----------------------------------------------------------------------

//  QtROServerFactory *QtROServerFactory::instance()
extern "C" Q_DECL_EXPORT
QtROServerFactory *ritual_ZN17QtROServerFactory8instanceEv() {
  return QtROServerFactory::instance();
}

//  QConnectionAbstractServer *QtROServerFactory::create(const QUrl &url,
//      QObject *parent)
extern "C" Q_DECL_EXPORT
QConnectionAbstractServer *ritual_ZN17QtROServerFactory6createERK4QUrlP7QObject(
    QtROServerFactory *self,
    const QUrl *url,
    QObject *parent) {
  return self->create(*url, parent);
}

//  bool QtROServerFactory::isValid(const QUrl &url)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QtROServerFactory7isValidERK4QUrl(
    QtROServerFactory *self,
    const QUrl *url) {
  return self->isValid(*url);
}

//  QtROServerFactory::~QtROServerFactory()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QtROServerFactoryD1Ev(QtROServerFactory *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtROServerFactory::QtROServerFactory(const QtROServerFactory &other)
extern "C" Q_DECL_EXPORT
QtROServerFactory *ritual_ZN17QtROServerFactoryC1ERKS_(
    const QtROServerFactory *other) {
  return new QtROServerFactory(*other);
}

//  QtROServerFactory::registerType<T>(id), written by hand on 2026-12-06,
//  for QtROServerFactory.registerType. Qt's template keeps, under the id, a
//  function of C++ that makes a T with the parent it is handed, and can keep
//  nothing but the address of such a function. For a class of Python that
//  function is one Python hands over: called with the parent, it makes an
//  object of the class and gives its address, or none. So this keeps it
//  where Qt's template keeps its own, in the factory's own table.
extern "C" Q_DECL_EXPORT
void ritual_cute_register_server_type(
    QtROServerFactory *self,
    const QString *id,
    QConnectionAbstractServer *(*creator)(QObject *)) {
  self->m_creatorFuncs[*id] = creator;
}
