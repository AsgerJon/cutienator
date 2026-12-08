//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmltype_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmltype_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Ptr QQmlType::SingletonInstanceInfo::create()
extern "C" Q_DECL_EXPORT
QQmlType::SingletonInstanceInfo::Ptr *ritual_ZN8QQmlType21SingletonInstanceInfo6createEv() {
  return new QQmlType::SingletonInstanceInfo::Ptr(
      QQmlType::SingletonInstanceInfo::create());
}

//  QQmlType::SingletonInstanceInfo::SingletonInstanceInfo()
extern "C" Q_DECL_EXPORT
QQmlType::SingletonInstanceInfo *ritual_ZN8QQmlType21SingletonInstanceInfoC1Ev() {
  return new QQmlType::SingletonInstanceInfo();
}

//  a QQmlType::SingletonInstanceInfo::Ptr a ritual of
//      QQmlType::SingletonInstanceInfo gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlType_SingletonInstanceInfo__QQmlType_SingletonInstanceInfo_Ptr(
    QQmlType::SingletonInstanceInfo::Ptr *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>
#include <QtCore/qurl.h>

//  reads the data member QByteArray
//      QQmlType::SingletonInstanceInfo::typeName
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_8QQmlType21SingletonInstanceInfo8typeName(
    QQmlType::SingletonInstanceInfo *self) {
  return &self->typeName;
}

//  writes the data member QByteArray
//      QQmlType::SingletonInstanceInfo::typeName
extern "C" Q_DECL_EXPORT
void ritual_set_8QQmlType21SingletonInstanceInfo8typeName(
    QQmlType::SingletonInstanceInfo *self,
    const QByteArray *value) {
  self->typeName = *value;
}

//  reads the data member QUrl QQmlType::SingletonInstanceInfo::url
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_8QQmlType21SingletonInstanceInfo3url(
    QQmlType::SingletonInstanceInfo *self) {
  return &self->url;
}

//  writes the data member QUrl QQmlType::SingletonInstanceInfo::url
extern "C" Q_DECL_EXPORT
void ritual_set_8QQmlType21SingletonInstanceInfo3url(
    QQmlType::SingletonInstanceInfo *self,
    const QUrl *value) {
  self->url = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlType::SingletonInstanceInfo, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlType_SingletonInstanceInfo() {
  return new QMetaType(QMetaType::fromType<QQmlType::SingletonInstanceInfo>());
}
