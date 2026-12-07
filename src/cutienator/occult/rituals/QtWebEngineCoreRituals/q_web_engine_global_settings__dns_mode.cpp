//  Written by dev_tooling.RitualGenerator from the records of
//  QtWebEngineCore/qwebengineglobalsettings.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtWebEngineCore/qwebengineglobalsettings.h>

//  QWebEngineGlobalSettings::DnsMode::~DnsMode()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QWebEngineGlobalSettings7DnsModeD1Ev(
    QWebEngineGlobalSettings::DnsMode *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QWebEngineGlobalSettings::DnsMode::DnsMode()
extern "C" Q_DECL_EXPORT
QWebEngineGlobalSettings::DnsMode *ritual_ZN24QWebEngineGlobalSettings7DnsModeC1Ev() {
  return new QWebEngineGlobalSettings::DnsMode();
}

//  QWebEngineGlobalSettings::DnsMode::DnsMode(const
//      QWebEngineGlobalSettings::DnsMode &other)
extern "C" Q_DECL_EXPORT
QWebEngineGlobalSettings::DnsMode *ritual_ZN24QWebEngineGlobalSettings7DnsModeC1ERKS0_(
    const QWebEngineGlobalSettings::DnsMode *other) {
  return new QWebEngineGlobalSettings::DnsMode(*other);
}

//  reads the data member SecureDnsMode
//      QWebEngineGlobalSettings::DnsMode::secureMode
extern "C" Q_DECL_EXPORT
QWebEngineGlobalSettings::SecureDnsMode ritual_get_24QWebEngineGlobalSettings7DnsMode10secureMode(
    QWebEngineGlobalSettings::DnsMode *self) {
  return self->secureMode;
}

//  writes the data member SecureDnsMode
//      QWebEngineGlobalSettings::DnsMode::secureMode
extern "C" Q_DECL_EXPORT
void ritual_set_24QWebEngineGlobalSettings7DnsMode10secureMode(
    QWebEngineGlobalSettings::DnsMode *self,
    QWebEngineGlobalSettings::SecureDnsMode value) {
  self->secureMode = value;
}

//  reads the data member QStringList
//      QWebEngineGlobalSettings::DnsMode::serverTemplates
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_24QWebEngineGlobalSettings7DnsMode15serverTemplates(
    QWebEngineGlobalSettings::DnsMode *self) {
  return &self->serverTemplates;
}

//  writes the data member QStringList
//      QWebEngineGlobalSettings::DnsMode::serverTemplates
extern "C" Q_DECL_EXPORT
void ritual_set_24QWebEngineGlobalSettings7DnsMode15serverTemplates(
    QWebEngineGlobalSettings::DnsMode *self,
    const QList<QString> *value) {
  self->serverTemplates = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWebEngineGlobalSettings::DnsMode, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWebEngineGlobalSettings_DnsMode() {
  return new QMetaType(QMetaType::fromType<QWebEngineGlobalSettings::DnsMode>());
}
