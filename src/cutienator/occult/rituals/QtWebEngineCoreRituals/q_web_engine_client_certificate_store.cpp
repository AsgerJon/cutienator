//  Written by dev_tooling.RitualGenerator from the records of
//  QtWebEngineCore/qwebengineclientcertificatestore.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtNetwork/qtnetworkglobal.h>
#include <QtWebEngineCore/qtwebenginecoreglobal.h>
#if QT_CONFIG(ssl)
#include <QtWebEngineCore/qwebengineclientcertificatestore.h>
#include <QtNetwork/qsslcertificate.h>
#include <QtNetwork/qsslkey.h>
#include <QtCore/qlist.h>

//  void QWebEngineClientCertificateStore::add(const QSslCertificate
//      &certificate, const QSslKey &privateKey)
extern "C" Q_DECL_EXPORT
void ritual_ZN32QWebEngineClientCertificateStore3addERK15QSslCertificateRK7QSslKey(
    QWebEngineClientCertificateStore *self,
    const QSslCertificate *certificate,
    const QSslKey *privateKey) {
  self->add(*certificate, *privateKey);
}

//  QList<QSslCertificate> QWebEngineClientCertificateStore::certificates()
//      const
extern "C" Q_DECL_EXPORT
QList<QSslCertificate> *ritual_ZNK32QWebEngineClientCertificateStore12certificatesEv(
    const QWebEngineClientCertificateStore *self) {
  return new QList<QSslCertificate>(self->certificates());
}

//  void QWebEngineClientCertificateStore::remove(const QSslCertificate
//      &certificate)
extern "C" Q_DECL_EXPORT
void ritual_ZN32QWebEngineClientCertificateStore6removeERK15QSslCertificate(
    QWebEngineClientCertificateStore *self,
    const QSslCertificate *certificate) {
  self->remove(*certificate);
}

//  void QWebEngineClientCertificateStore::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QWebEngineClientCertificateStore5clearEv(
    QWebEngineClientCertificateStore *self) {
  self->clear();
}

//  QWebEngineClientCertificateStore::QWebEngineClientCertificateStore(QtWebE
//      ngineCore::ClientCertificateStoreData *storeData)
extern "C" Q_DECL_EXPORT
QWebEngineClientCertificateStore *ritual_ZN32QWebEngineClientCertificateStoreC1EPN15QtWebEngineCore26ClientCertificateStoreDataE(
    QtWebEngineCore::ClientCertificateStoreData *storeData) {
  return new QWebEngineClientCertificateStore(storeData);
}

//  QWebEngineClientCertificateStore::~QWebEngineClientCertificateStore()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QWebEngineClientCertificateStoreD1Ev(
    QWebEngineClientCertificateStore *self) {
  delete self;
}

#endif  // QT_CONFIG(ssl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(ssl)

//  reads the data member QtWebEngineCore::ClientCertificateStoreData *
//      QWebEngineClientCertificateStore::m_storeData
extern "C" Q_DECL_EXPORT
QtWebEngineCore::ClientCertificateStoreData *ritual_get_32QWebEngineClientCertificateStore11m_storeData(
    QWebEngineClientCertificateStore *self) {
  return self->m_storeData;
}

//  writes the data member QtWebEngineCore::ClientCertificateStoreData *
//      QWebEngineClientCertificateStore::m_storeData
extern "C" Q_DECL_EXPORT
void ritual_set_32QWebEngineClientCertificateStore11m_storeData(
    QWebEngineClientCertificateStore *self,
    QtWebEngineCore::ClientCertificateStoreData *value) {
  self->m_storeData = value;
}

#endif  // QT_CONFIG(ssl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(ssl)

//  the QMetaType of QWebEngineClientCertificateStore, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWebEngineClientCertificateStore() {
  return new QMetaType(QMetaType::fromType<QWebEngineClientCertificateStore>());
}

#endif  // QT_CONFIG(ssl)
