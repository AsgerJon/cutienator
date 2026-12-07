//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qabstractnetworkcache_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qabstractnetworkcache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QAbstractNetworkCachePrivate::QAbstractNetworkCachePrivate()
extern "C" Q_DECL_EXPORT
QAbstractNetworkCachePrivate *ritual_ZN28QAbstractNetworkCachePrivateC1Ev() {
  return new QAbstractNetworkCachePrivate();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QAbstractNetworkCachePrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAbstractNetworkCachePrivate() {
  return new QMetaType(QMetaType::fromType<QAbstractNetworkCachePrivate>());
}
