//  Written by hand on 2026-12-02: the functions of Qt's
//  QDBusConnectionInterface that give a 'QDBusReply<T>', a template
//  ClassGenerator has no class for (gap category 29 of the ledger). Each
//  ritual runs Qt's function and gives the error of its reply, a new
//  QDBusError Python owns, and puts the value where Python said: a new
//  list, map or text of Qt Python owns, or a number. A reply that
//  failed has no value: the place gets none. The cute class 'QDBusReply'
//  of QtDBus holds both. Kept as it is when the generator runs again;
//  see bin/dev_tooling/by_hand.txt.
#include <QtCore/qglobal.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qvariant.h>
#include <QtDBus/qdbusconnectioninterface.h>
#include <QtDBus/qdbuserror.h>
#include <QtDBus/qdbusreply.h>

#ifndef QT_NO_DBUS

//  The error of a reply, valid or not, as a new QDBusError.
template <typename T>
static QDBusError *cuteErrorOf(const QDBusReply<T> &reply) {
  return new QDBusError(reply.error());
}

//  QDBusReply<QStringList>
//      QDBusConnectionInterface::activatableServiceNames() const
extern "C" Q_DECL_EXPORT
QDBusError *ritual_cute_dbus_activatableServiceNames(
    const QDBusConnectionInterface *self,
    void **value) {
  QDBusReply<QStringList> reply = self->activatableServiceNames();
  *value = reply.isValid() ? new QStringList(reply.value()) : nullptr;
  return cuteErrorOf(reply);
}

//  QDBusReply<bool> QDBusConnectionInterface::isServiceRegistered(const
//      QString &serviceName) const
extern "C" Q_DECL_EXPORT
QDBusError *ritual_cute_dbus_isServiceRegistered(
    const QDBusConnectionInterface *self,
    const QString *serviceName,
    long long *value) {
  QDBusReply<bool> reply = self->isServiceRegistered(*serviceName);
  *value = reply.isValid() ? (reply.value() ? 1 : 0) : 0;
  return cuteErrorOf(reply);
}

//  QDBusReply<QDBusConnectionInterface::RegisterServiceReply>
//      QDBusConnectionInterface::registerService(const QString
//      &serviceName, ServiceQueueOptions qoption,
//      ServiceReplacementOptions roption)
extern "C" Q_DECL_EXPORT
QDBusError *ritual_cute_dbus_registerService(
    QDBusConnectionInterface *self,
    const QString *serviceName,
    int qoption,
    int roption,
    long long *value) {
  QDBusReply<QDBusConnectionInterface::RegisterServiceReply> reply =
      self->registerService(
          *serviceName,
          QDBusConnectionInterface::ServiceQueueOptions(qoption),
          QDBusConnectionInterface::ServiceReplacementOptions(roption));
  *value = reply.isValid() ? static_cast<long long>(reply.value()) : 0;
  return cuteErrorOf(reply);
}

//  QDBusReply<QStringList>
//      QDBusConnectionInterface::registeredServiceNames() const
extern "C" Q_DECL_EXPORT
QDBusError *ritual_cute_dbus_registeredServiceNames(
    const QDBusConnectionInterface *self,
    void **value) {
  QDBusReply<QStringList> reply = self->registeredServiceNames();
  *value = reply.isValid() ? new QStringList(reply.value()) : nullptr;
  return cuteErrorOf(reply);
}

//  QDBusReply<QVariantMap> QDBusConnectionInterface::serviceCredentials(
//      const QString &serviceName) const
extern "C" Q_DECL_EXPORT
QDBusError *ritual_cute_dbus_serviceCredentials(
    const QDBusConnectionInterface *self,
    const QString *serviceName,
    void **value) {
  QDBusReply<QVariantMap> reply = self->serviceCredentials(*serviceName);
  *value = reply.isValid() ? new QVariantMap(reply.value()) : nullptr;
  return cuteErrorOf(reply);
}

//  QDBusReply<QString> QDBusConnectionInterface::serviceOwner(const
//      QString &name) const
extern "C" Q_DECL_EXPORT
QDBusError *ritual_cute_dbus_serviceOwner(
    const QDBusConnectionInterface *self,
    const QString *name,
    void **value) {
  QDBusReply<QString> reply = self->serviceOwner(*name);
  *value = reply.isValid() ? new QString(reply.value()) : nullptr;
  return cuteErrorOf(reply);
}

//  QDBusReply<uint> QDBusConnectionInterface::servicePid(const QString
//      &serviceName) const
extern "C" Q_DECL_EXPORT
QDBusError *ritual_cute_dbus_servicePid(
    const QDBusConnectionInterface *self,
    const QString *serviceName,
    long long *value) {
  QDBusReply<uint> reply = self->servicePid(*serviceName);
  *value = reply.isValid() ? static_cast<long long>(reply.value()) : 0;
  return cuteErrorOf(reply);
}

//  QDBusReply<uint> QDBusConnectionInterface::serviceUid(const QString
//      &serviceName) const
extern "C" Q_DECL_EXPORT
QDBusError *ritual_cute_dbus_serviceUid(
    const QDBusConnectionInterface *self,
    const QString *serviceName,
    long long *value) {
  QDBusReply<uint> reply = self->serviceUid(*serviceName);
  *value = reply.isValid() ? static_cast<long long>(reply.value()) : 0;
  return cuteErrorOf(reply);
}

//  QDBusReply<void> QDBusConnectionInterface::startService(const QString
//      &name)
extern "C" Q_DECL_EXPORT
QDBusError *ritual_cute_dbus_startService(
    QDBusConnectionInterface *self,
    const QString *name) {
  QDBusReply<void> reply = self->startService(*name);
  return cuteErrorOf(reply);
}

//  QDBusReply<bool> QDBusConnectionInterface::unregisterService(const
//      QString &serviceName)
extern "C" Q_DECL_EXPORT
QDBusError *ritual_cute_dbus_unregisterService(
    QDBusConnectionInterface *self,
    const QString *serviceName,
    long long *value) {
  QDBusReply<bool> reply = self->unregisterService(*serviceName);
  *value = reply.isValid() ? (reply.value() ? 1 : 0) : 0;
  return cuteErrorOf(reply);
}

#endif  // QT_NO_DBUS
