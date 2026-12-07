//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qrestaccessmanager_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtNetwork/qtnetworkglobal.h>
#include <QtNetwork/private/qtnetworkglobal_p.h>
#if QT_CONFIG(http)
#include <QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qrestaccessmanager_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

#endif  // QT_CONFIG(http)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(http)

//  QRestAccessManagerPrivate::CallerInfo::CallerInfo()
extern "C" Q_DECL_EXPORT
QRestAccessManagerPrivate::CallerInfo *ritual_ZN25QRestAccessManagerPrivate10CallerInfoC1Ev() {
  return new QRestAccessManagerPrivate::CallerInfo();
}

#endif  // QT_CONFIG(http)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(http)

//  the QMetaType of QRestAccessManagerPrivate::CallerInfo, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRestAccessManagerPrivate_CallerInfo() {
  return new QMetaType(QMetaType::fromType<QRestAccessManagerPrivate::CallerInfo>());
}

#endif  // QT_CONFIG(http)
