//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qhostinfo_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtNetwork/qtnetworkglobal.h>
#include <QtNetwork/private/qtnetworkglobal_p.h>
#if defined(QT_BUILD_INTERNAL) || QT_CONFIG(hostinfocache)
#include <QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qhostinfo_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/qhostinfo.h>
#include <QtCore/qelapsedtimer.h>

//  QHostInfoCache::QHostInfoCacheElement::QHostInfoCacheElement()
extern "C" Q_DECL_EXPORT
QHostInfoCache::QHostInfoCacheElement *ritual_ZN14QHostInfoCache21QHostInfoCacheElementC1Ev() {
  return new QHostInfoCache::QHostInfoCacheElement();
}

//  reads the data member QHostInfo
//      QHostInfoCache::QHostInfoCacheElement::info
extern "C" Q_DECL_EXPORT
QHostInfo *ritual_get_14QHostInfoCache21QHostInfoCacheElement4info(
    QHostInfoCache::QHostInfoCacheElement *self) {
  return &self->info;
}

//  writes the data member QHostInfo
//      QHostInfoCache::QHostInfoCacheElement::info
extern "C" Q_DECL_EXPORT
void ritual_set_14QHostInfoCache21QHostInfoCacheElement4info(
    QHostInfoCache::QHostInfoCacheElement *self,
    const QHostInfo *value) {
  self->info = *value;
}

//  reads the data member QElapsedTimer
//      QHostInfoCache::QHostInfoCacheElement::age
extern "C" Q_DECL_EXPORT
QElapsedTimer *ritual_get_14QHostInfoCache21QHostInfoCacheElement3age(
    QHostInfoCache::QHostInfoCacheElement *self) {
  return &self->age;
}

//  writes the data member QElapsedTimer
//      QHostInfoCache::QHostInfoCacheElement::age
extern "C" Q_DECL_EXPORT
void ritual_set_14QHostInfoCache21QHostInfoCacheElement3age(
    QHostInfoCache::QHostInfoCacheElement *self,
    const QElapsedTimer *value) {
  self->age = *value;
}

#endif  // defined(QT_BUILD_INTERNAL) || QT_CONFIG(hostinfocache)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if defined(QT_BUILD_INTERNAL) || QT_CONFIG(hostinfocache)

//  QHostInfoCache::QHostInfoCacheElement::~QHostInfoCacheElement()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QHostInfoCache21QHostInfoCacheElementD1Ev(
    QHostInfoCache::QHostInfoCacheElement *self) {
  delete self;
}

#endif  // defined(QT_BUILD_INTERNAL) || QT_CONFIG(hostinfocache)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if defined(QT_BUILD_INTERNAL) || QT_CONFIG(hostinfocache)

//  the QMetaType of QHostInfoCache::QHostInfoCacheElement, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHostInfoCache_QHostInfoCacheElement() {
  return new QMetaType(QMetaType::fromType<QHostInfoCache::QHostInfoCacheElement>());
}

#endif  // defined(QT_BUILD_INTERNAL) || QT_CONFIG(hostinfocache)
