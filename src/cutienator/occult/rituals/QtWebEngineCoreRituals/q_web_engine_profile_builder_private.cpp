//  Written by dev_tooling.RitualGenerator from the records of QtWebEngineCor
//  e/6.12.0/QtWebEngineCore/private/qwebengineprofilebuilder_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtWebEngineCore/private/qtwebenginecoreglobal_p.h>
#include <QtWebEngineCore/QtWebEngineCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebEngineCore/private/qwebengineprofilebuilder_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QWebEngineProfileBuilderPrivate::~QWebEngineProfileBuilderPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QWebEngineProfileBuilderPrivateD1Ev(
    QWebEngineProfileBuilderPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtNetwork/qsslcertificate.h>
#include <QtCore/qlist.h>

//  QWebEngineProfileBuilderPrivate::QWebEngineProfileBuilderPrivate()
extern "C" Q_DECL_EXPORT
QWebEngineProfileBuilderPrivate *ritual_ZN31QWebEngineProfileBuilderPrivateC1Ev() {
  return new QWebEngineProfileBuilderPrivate();
}

//  QWebEngineProfileBuilderPrivate::QWebEngineProfileBuilderPrivate(const
//      QWebEngineProfileBuilderPrivate &other)
extern "C" Q_DECL_EXPORT
QWebEngineProfileBuilderPrivate *ritual_ZN31QWebEngineProfileBuilderPrivateC1ERKS_(
    const QWebEngineProfileBuilderPrivate *other) {
  return new QWebEngineProfileBuilderPrivate(*other);
}

//  reads the data member QString QWebEngineProfileBuilderPrivate::m_dataPath
extern "C" Q_DECL_EXPORT
QString *ritual_get_31QWebEngineProfileBuilderPrivate10m_dataPath(
    QWebEngineProfileBuilderPrivate *self) {
  return new QString(self->m_dataPath);
}

//  writes the data member QString
//      QWebEngineProfileBuilderPrivate::m_dataPath
extern "C" Q_DECL_EXPORT
void ritual_set_31QWebEngineProfileBuilderPrivate10m_dataPath(
    QWebEngineProfileBuilderPrivate *self,
    const QString *value) {
  self->m_dataPath = *value;
}

//  reads the data member QString
//      QWebEngineProfileBuilderPrivate::m_cachePath
extern "C" Q_DECL_EXPORT
QString *ritual_get_31QWebEngineProfileBuilderPrivate11m_cachePath(
    QWebEngineProfileBuilderPrivate *self) {
  return new QString(self->m_cachePath);
}

//  writes the data member QString
//      QWebEngineProfileBuilderPrivate::m_cachePath
extern "C" Q_DECL_EXPORT
void ritual_set_31QWebEngineProfileBuilderPrivate11m_cachePath(
    QWebEngineProfileBuilderPrivate *self,
    const QString *value) {
  self->m_cachePath = *value;
}

//  reads the data member QWebEngineProfile::HttpCacheType
//      QWebEngineProfileBuilderPrivate::m_httpCacheType
extern "C" Q_DECL_EXPORT
QWebEngineProfile::HttpCacheType ritual_get_31QWebEngineProfileBuilderPrivate15m_httpCacheType(
    QWebEngineProfileBuilderPrivate *self) {
  return self->m_httpCacheType;
}

//  writes the data member QWebEngineProfile::HttpCacheType
//      QWebEngineProfileBuilderPrivate::m_httpCacheType
extern "C" Q_DECL_EXPORT
void ritual_set_31QWebEngineProfileBuilderPrivate15m_httpCacheType(
    QWebEngineProfileBuilderPrivate *self,
    QWebEngineProfile::HttpCacheType value) {
  self->m_httpCacheType = value;
}

//  reads the data member QWebEngineProfile::PersistentCookiesPolicy
//      QWebEngineProfileBuilderPrivate::m_persistentCookiesPolicy
extern "C" Q_DECL_EXPORT
QWebEngineProfile::PersistentCookiesPolicy ritual_get_31QWebEngineProfileBuilderPrivate25m_persistentCookiesPolicy(
    QWebEngineProfileBuilderPrivate *self) {
  return self->m_persistentCookiesPolicy;
}

//  writes the data member QWebEngineProfile::PersistentCookiesPolicy
//      QWebEngineProfileBuilderPrivate::m_persistentCookiesPolicy
extern "C" Q_DECL_EXPORT
void ritual_set_31QWebEngineProfileBuilderPrivate25m_persistentCookiesPolicy(
    QWebEngineProfileBuilderPrivate *self,
    QWebEngineProfile::PersistentCookiesPolicy value) {
  self->m_persistentCookiesPolicy = value;
}

//  reads the data member int
//      QWebEngineProfileBuilderPrivate::m_httpCacheMaxSize
extern "C" Q_DECL_EXPORT
int ritual_get_31QWebEngineProfileBuilderPrivate18m_httpCacheMaxSize(
    QWebEngineProfileBuilderPrivate *self) {
  return self->m_httpCacheMaxSize;
}

//  writes the data member int
//      QWebEngineProfileBuilderPrivate::m_httpCacheMaxSize
extern "C" Q_DECL_EXPORT
void ritual_set_31QWebEngineProfileBuilderPrivate18m_httpCacheMaxSize(
    QWebEngineProfileBuilderPrivate *self,
    int value) {
  self->m_httpCacheMaxSize = value;
}

//  reads the data member QWebEngineProfile::PersistentPermissionsPolicy
//      QWebEngineProfileBuilderPrivate::m_persistentPermissionPolicy
extern "C" Q_DECL_EXPORT
QWebEngineProfile::PersistentPermissionsPolicy ritual_get_31QWebEngineProfileBuilderPrivate28m_persistentPermissionPolicy(
    QWebEngineProfileBuilderPrivate *self) {
  return self->m_persistentPermissionPolicy;
}

//  writes the data member QWebEngineProfile::PersistentPermissionsPolicy
//      QWebEngineProfileBuilderPrivate::m_persistentPermissionPolicy
extern "C" Q_DECL_EXPORT
void ritual_set_31QWebEngineProfileBuilderPrivate28m_persistentPermissionPolicy(
    QWebEngineProfileBuilderPrivate *self,
    QWebEngineProfile::PersistentPermissionsPolicy value) {
  self->m_persistentPermissionPolicy = value;
}

//  reads the data member QList<QSslCertificate>
//      QWebEngineProfileBuilderPrivate::m_additionalTrustedCertificates
extern "C" Q_DECL_EXPORT
QList<QSslCertificate> *ritual_get_31QWebEngineProfileBuilderPrivate31m_additionalTrustedCertificates(
    QWebEngineProfileBuilderPrivate *self) {
  return &self->m_additionalTrustedCertificates;
}

//  writes the data member QList<QSslCertificate>
//      QWebEngineProfileBuilderPrivate::m_additionalTrustedCertificates
extern "C" Q_DECL_EXPORT
void ritual_set_31QWebEngineProfileBuilderPrivate31m_additionalTrustedCertificates(
    QWebEngineProfileBuilderPrivate *self,
    const QList<QSslCertificate> *value) {
  self->m_additionalTrustedCertificates = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWebEngineProfileBuilderPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWebEngineProfileBuilderPrivate() {
  return new QMetaType(QMetaType::fromType<QWebEngineProfileBuilderPrivate>());
}
