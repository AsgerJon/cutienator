//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmltypeloaderdata_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/qtqmlglobal.h>
#include <QtQml/private/qtqmlglobal_p.h>
#if QT_CONFIG(qml_network)
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmltypeloaderdata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlNetworkAccessManagerFactoryPtr::QQmlNetworkAccessManagerFactoryPtr(QQ
//      mlTypeLoaderLockedData *lockedData)
extern "C" Q_DECL_EXPORT
QQmlNetworkAccessManagerFactoryPtr *ritual_ZN34QQmlNetworkAccessManagerFactoryPtrC1EP24QQmlTypeLoaderLockedData(
    QQmlTypeLoaderLockedData *lockedData) {
  return new QQmlNetworkAccessManagerFactoryPtr(lockedData);
}

//  void
//      QQmlNetworkAccessManagerFactoryPtr::reset(QQmlNetworkAccessManagerFac
//      tory *factory)
extern "C" Q_DECL_EXPORT
void ritual_ZN34QQmlNetworkAccessManagerFactoryPtr5resetEP31QQmlNetworkAccessManagerFactory(
    QQmlNetworkAccessManagerFactoryPtr *self,
    QQmlNetworkAccessManagerFactory *factory) {
  self->reset(factory);
}

#endif  // QT_CONFIG(qml_network)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_network)

//  the QMetaType of QQmlNetworkAccessManagerFactoryPtr, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlNetworkAccessManagerFactoryPtr() {
  return new QMetaType(QMetaType::fromType<QQmlNetworkAccessManagerFactoryPtr>());
}

#endif  // QT_CONFIG(qml_network)
