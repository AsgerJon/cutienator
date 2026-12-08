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

//  QQmlTypeLoaderNetworkAccessManagerData::QQmlTypeLoaderNetworkAccessManage
//      rData()
extern "C" Q_DECL_EXPORT
QQmlTypeLoaderNetworkAccessManagerData *ritual_ZN38QQmlTypeLoaderNetworkAccessManagerDataC1Ev() {
  return new QQmlTypeLoaderNetworkAccessManagerData();
}

#endif  // QT_CONFIG(qml_network)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_network)

//  reads the data member QQmlNetworkAccessManagerFactory *
//      QQmlTypeLoaderNetworkAccessManagerData::networkAccessManagerFactory
extern "C" Q_DECL_EXPORT
QQmlNetworkAccessManagerFactory *ritual_get_38QQmlTypeLoaderNetworkAccessManagerData27networkAccessManagerFactory(
    QQmlTypeLoaderNetworkAccessManagerData *self) {
  return self->networkAccessManagerFactory;
}

//  writes the data member QQmlNetworkAccessManagerFactory *
//      QQmlTypeLoaderNetworkAccessManagerData::networkAccessManagerFactory
extern "C" Q_DECL_EXPORT
void ritual_set_38QQmlTypeLoaderNetworkAccessManagerData27networkAccessManagerFactory(
    QQmlTypeLoaderNetworkAccessManagerData *self,
    QQmlNetworkAccessManagerFactory *value) {
  self->networkAccessManagerFactory = value;
}

#endif  // QT_CONFIG(qml_network)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_network)

//  the QMetaType of QQmlTypeLoaderNetworkAccessManagerData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlTypeLoaderNetworkAccessManagerData() {
  return new QMetaType(QMetaType::fromType<QQmlTypeLoaderNetworkAccessManagerData>());
}

#endif  // QT_CONFIG(qml_network)
