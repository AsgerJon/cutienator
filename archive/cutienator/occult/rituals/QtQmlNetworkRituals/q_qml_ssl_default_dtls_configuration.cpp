//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlNetwork/6.12.0/QtQmlNetwork/private/qqmlsslconfiguration_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQml/qtqmlglobal.h>
#include <QtQmlNetwork/qtqmlnetworkexports.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(qml_ssl)
#include <QtCore/private/qglobal_p.h>
#include <QtQmlNetwork/QtQmlNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlNetwork/private/qqmlsslconfiguration_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlSslDefaultDtlsConfiguration::QQmlSslDefaultDtlsConfiguration()
extern "C" Q_DECL_EXPORT
QQmlSslDefaultDtlsConfiguration *ritual_ZN31QQmlSslDefaultDtlsConfigurationC1Ev() {
  return new QQmlSslDefaultDtlsConfiguration();
}

//  QQmlSslDefaultDtlsConfiguration::~QQmlSslDefaultDtlsConfiguration()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QQmlSslDefaultDtlsConfigurationD1Ev(
    QQmlSslDefaultDtlsConfiguration *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_ssl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_ssl)

//  QQmlSslDefaultDtlsConfiguration::QQmlSslDefaultDtlsConfiguration(const
//      QQmlSslDefaultDtlsConfiguration &other)
extern "C" Q_DECL_EXPORT
QQmlSslDefaultDtlsConfiguration *ritual_ZN31QQmlSslDefaultDtlsConfigurationC1ERKS_(
    const QQmlSslDefaultDtlsConfiguration *other) {
  return new QQmlSslDefaultDtlsConfiguration(*other);
}

#endif  // QT_CONFIG(qml_ssl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_ssl)

//  the QMetaType of QQmlSslDefaultDtlsConfiguration, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlSslDefaultDtlsConfiguration() {
  return new QMetaType(QMetaType::fromType<QQmlSslDefaultDtlsConfiguration>());
}

//  the meta-object moc wrote for QQmlSslDefaultDtlsConfiguration, which Qt
//      marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQmlSslDefaultDtlsConfiguration() {
  return &QQmlSslDefaultDtlsConfiguration::staticMetaObject;
}

#endif  // QT_CONFIG(qml_ssl)
