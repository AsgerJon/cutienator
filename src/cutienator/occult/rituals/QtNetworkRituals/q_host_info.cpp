//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/qhostinfo.h, Qt 6.12.0. Changes made here are lost.
//  Edited by hand on 2026-12-17: ritual_cute_host_info_lookup.
#include <QtNetwork/qhostinfo.h>
#include <QtCore/qstring.h>
#include <QtNetwork/qhostaddress.h>
#include <QtCore/qlist.h>
#include <QtCore/qmetatype.h>
#include <memory>

//  QHostInfo::QHostInfo(int lookupId)
extern "C" Q_DECL_EXPORT
QHostInfo *ritual_ZN9QHostInfoC1Ei(int lookupId) {
  return new QHostInfo(lookupId);
}

//  QHostInfo::QHostInfo(const QHostInfo &d)
extern "C" Q_DECL_EXPORT
QHostInfo *ritual_ZN9QHostInfoC1ERKS_(const QHostInfo *d) {
  return new QHostInfo(*d);
}

//  QHostInfo::QHostInfo(QHostInfo &&other)
extern "C" Q_DECL_EXPORT
QHostInfo *ritual_ZN9QHostInfoC1EOS_(QHostInfo *other) {
  return new QHostInfo(std::move(*other));
}

//  QHostInfo &QHostInfo::operator=(const QHostInfo &d)
extern "C" Q_DECL_EXPORT
QHostInfo *ritual_ZN9QHostInfoaSERKS_(QHostInfo *self, const QHostInfo *d) {
  return &(self->operator=(*d));
}

//  QHostInfo &QHostInfo::operator=(QHostInfo &&other)
extern "C" Q_DECL_EXPORT
QHostInfo *ritual_ZN9QHostInfoaSEOS_(QHostInfo *self, QHostInfo *other) {
  return &(self->operator=(std::move(*other)));
}

//  QHostInfo::~QHostInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QHostInfoD1Ev(QHostInfo *self) {
  delete self;
}

//  void QHostInfo::swap(QHostInfo &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QHostInfo4swapERS_(QHostInfo *self, QHostInfo *other) {
  self->swap(*other);
}

//  QString QHostInfo::hostName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK9QHostInfo8hostNameEv(const QHostInfo *self) {
  return new QString(self->hostName());
}

//  void QHostInfo::setHostName(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QHostInfo11setHostNameERK7QString(
    QHostInfo *self,
    const QString *name) {
  self->setHostName(*name);
}

//  QList<QHostAddress> QHostInfo::addresses() const
extern "C" Q_DECL_EXPORT
QList<QHostAddress> *ritual_ZNK9QHostInfo9addressesEv(
    const QHostInfo *self) {
  return new QList<QHostAddress>(self->addresses());
}

//  void QHostInfo::setAddresses(const QList<QHostAddress> &addresses)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QHostInfo12setAddressesERK5QListI12QHostAddressE(
    QHostInfo *self,
    const QList<QHostAddress> *addresses) {
  self->setAddresses(*addresses);
}

//  HostInfoError QHostInfo::error() const
extern "C" Q_DECL_EXPORT
QHostInfo::HostInfoError ritual_ZNK9QHostInfo5errorEv(
    const QHostInfo *self) {
  return self->error();
}

//  void QHostInfo::setError(HostInfoError error)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QHostInfo8setErrorENS_13HostInfoErrorE(
    QHostInfo *self,
    QHostInfo::HostInfoError error) {
  self->setError(error);
}

//  QString QHostInfo::errorString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK9QHostInfo11errorStringEv(const QHostInfo *self) {
  return new QString(self->errorString());
}

//  void QHostInfo::setErrorString(const QString &errorString)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QHostInfo14setErrorStringERK7QString(
    QHostInfo *self,
    const QString *errorString) {
  self->setErrorString(*errorString);
}

//  void QHostInfo::setLookupId(int id)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QHostInfo11setLookupIdEi(QHostInfo *self, int id) {
  self->setLookupId(id);
}

//  int QHostInfo::lookupId() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QHostInfo8lookupIdEv(const QHostInfo *self) {
  return self->lookupId();
}

//  int QHostInfo::lookupHost(const QString &name, const QObject *receiver,
//      const char *member)
extern "C" Q_DECL_EXPORT
int ritual_ZN9QHostInfo10lookupHostERK7QStringPK7QObjectPKc(
    const QString *name,
    const QObject *receiver,
    const char *member) {
  return QHostInfo::lookupHost(*name, receiver, member);
}

//  void QHostInfo::abortHostLookup(int lookupId)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QHostInfo15abortHostLookupEi(int lookupId) {
  QHostInfo::abortHostLookup(lookupId);
}

//  QHostInfo QHostInfo::fromName(const QString &name)
extern "C" Q_DECL_EXPORT
QHostInfo *ritual_ZN9QHostInfo8fromNameERK7QString(const QString *name) {
  return new QHostInfo(QHostInfo::fromName(*name));
}

//  QString QHostInfo::localHostName()
extern "C" Q_DECL_EXPORT
QString *ritual_ZN9QHostInfo13localHostNameEv() {
  return new QString(QHostInfo::localHostName());
}

//  QString QHostInfo::localDomainName()
extern "C" Q_DECL_EXPORT
QString *ritual_ZN9QHostInfo15localDomainNameEv() {
  return new QString(QHostInfo::localDomainName());
}

//  void QHostInfo::clearCache()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QHostInfo10clearCacheEv() {
  QHostInfo::clearCache();
}

//  the QMetaType of QHostInfo, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHostInfo() {
  return new QMetaType(QMetaType::fromType<QHostInfo>());
}

//  the meta-object moc wrote for QHostInfo, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QHostInfo() {
  return &QHostInfo::staticMetaObject;
}

//  Qt's template 'int QHostInfo::lookupHost(const QString &name, const
//  QObject *context, Functor &&functor)' with a functor calling 'call' with
//  'key' and what was found; by hand on 2026-12-17 (the ledger's P162), for
//  'QHostInfo.lookupHost'. 'drop' is called with 'key' when the last copy of
//  the functor goes: the shared pointer counts the copies.
extern "C" Q_DECL_EXPORT
int ritual_cute_host_info_lookup(
    const QString *name,
    const QObject *context,
    void (*call)(void *, const QHostInfo *),
    void (*drop)(void *),
    void *key) {
  std::shared_ptr<void> held(key, drop);
  return QHostInfo::lookupHost(
      *name, context,
      [call, held](const QHostInfo &found) { call(held.get(), &found); });
}
