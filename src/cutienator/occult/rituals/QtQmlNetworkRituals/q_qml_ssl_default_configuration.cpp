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

//  QQmlSslDefaultConfiguration::QQmlSslDefaultConfiguration()
extern "C" Q_DECL_EXPORT
QQmlSslDefaultConfiguration *ritual_ZN27QQmlSslDefaultConfigurationC1Ev() {
  return new QQmlSslDefaultConfiguration();
}

//  QQmlSslDefaultConfiguration::~QQmlSslDefaultConfiguration()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQmlSslDefaultConfigurationD1Ev(
    QQmlSslDefaultConfiguration *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_ssl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_ssl)

//  QQmlSslDefaultConfiguration::QQmlSslDefaultConfiguration(const
//      QQmlSslDefaultConfiguration &other)
extern "C" Q_DECL_EXPORT
QQmlSslDefaultConfiguration *ritual_ZN27QQmlSslDefaultConfigurationC1ERKS_(
    const QQmlSslDefaultConfiguration *other) {
  return new QQmlSslDefaultConfiguration(*other);
}

#endif  // QT_CONFIG(qml_ssl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_ssl)

//  the QMetaType of QQmlSslDefaultConfiguration, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlSslDefaultConfiguration() {
  return new QMetaType(QMetaType::fromType<QQmlSslDefaultConfiguration>());
}

//  the meta-object moc wrote for QQmlSslDefaultConfiguration, which Qt marks
//      Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQmlSslDefaultConfiguration() {
  return &QQmlSslDefaultConfiguration::staticMetaObject;
}

#endif  // QT_CONFIG(qml_ssl)
