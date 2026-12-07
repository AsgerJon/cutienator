//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetworkAuth/6.12.0/QtNetworkAuth/private/qabstractoauth2_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtNetworkAuth/QtNetworkAuth>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetworkAuth/private/qabstractoauth2_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QAbstractOAuth2Private::CallerInfo::CallerInfo()
extern "C" Q_DECL_EXPORT
QAbstractOAuth2Private::CallerInfo *ritual_ZN22QAbstractOAuth2Private10CallerInfoC1Ev() {
  return new QAbstractOAuth2Private::CallerInfo();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QAbstractOAuth2Private::CallerInfo, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAbstractOAuth2Private_CallerInfo() {
  return new QMetaType(QMetaType::fromType<QAbstractOAuth2Private::CallerInfo>());
}
