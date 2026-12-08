//  Written by dev_tooling.RitualGenerator from the records of QtWebEngineCor
//  e/6.12.0/QtWebEngineCore/private/qwebengineglobalsettings_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtWebEngineCore/private/qtwebenginecoreglobal_p.h>
#include <QtWebEngineCore/QtWebEngineCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebEngineCore/private/qwebengineglobalsettings_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QWebEngineGlobalSettingsPrivate::QWebEngineGlobalSettingsPrivate()
extern "C" Q_DECL_EXPORT
QWebEngineGlobalSettingsPrivate *ritual_ZN31QWebEngineGlobalSettingsPrivateC1Ev() {
  return new QWebEngineGlobalSettingsPrivate();
}

//  QWebEngineGlobalSettingsPrivate
//      *QWebEngineGlobalSettingsPrivate::instance()
extern "C" Q_DECL_EXPORT
QWebEngineGlobalSettingsPrivate *ritual_ZN31QWebEngineGlobalSettingsPrivate8instanceEv() {
  return QWebEngineGlobalSettingsPrivate::instance();
}

//  void QWebEngineGlobalSettingsPrivate::configureStubHostResolver()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QWebEngineGlobalSettingsPrivate25configureStubHostResolverEv(
    QWebEngineGlobalSettingsPrivate *self) {
  self->configureStubHostResolver();
}

//  QWebEngineGlobalSettingsPrivate::~QWebEngineGlobalSettingsPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QWebEngineGlobalSettingsPrivateD1Ev(
    QWebEngineGlobalSettingsPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QWebEngineGlobalSettingsPrivate::QWebEngineGlobalSettingsPrivate(const
//      QWebEngineGlobalSettingsPrivate &other)
extern "C" Q_DECL_EXPORT
QWebEngineGlobalSettingsPrivate *ritual_ZN31QWebEngineGlobalSettingsPrivateC1ERKS_(
    const QWebEngineGlobalSettingsPrivate *other) {
  return new QWebEngineGlobalSettingsPrivate(*other);
}

//  reads the data member QWebEngineGlobalSettings::SecureDnsMode
//      QWebEngineGlobalSettingsPrivate::dnsMode
extern "C" Q_DECL_EXPORT
QWebEngineGlobalSettings::SecureDnsMode ritual_get_31QWebEngineGlobalSettingsPrivate7dnsMode(
    QWebEngineGlobalSettingsPrivate *self) {
  return self->dnsMode;
}

//  writes the data member QWebEngineGlobalSettings::SecureDnsMode
//      QWebEngineGlobalSettingsPrivate::dnsMode
extern "C" Q_DECL_EXPORT
void ritual_set_31QWebEngineGlobalSettingsPrivate7dnsMode(
    QWebEngineGlobalSettingsPrivate *self,
    QWebEngineGlobalSettings::SecureDnsMode value) {
  self->dnsMode = value;
}

//  reads the data member const bool
//      QWebEngineGlobalSettingsPrivate::insecureDnsClientEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_31QWebEngineGlobalSettingsPrivate24insecureDnsClientEnabled(
    QWebEngineGlobalSettingsPrivate *self) {
  return self->insecureDnsClientEnabled;
}

//  reads the data member const bool
//      QWebEngineGlobalSettingsPrivate::additionalInsecureDnsTypesEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_31QWebEngineGlobalSettingsPrivate33additionalInsecureDnsTypesEnabled(
    QWebEngineGlobalSettingsPrivate *self) {
  return self->additionalInsecureDnsTypesEnabled;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWebEngineGlobalSettingsPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWebEngineGlobalSettingsPrivate() {
  return new QMetaType(QMetaType::fromType<QWebEngineGlobalSettingsPrivate>());
}
