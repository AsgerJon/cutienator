//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DAssetUtils/6.12.0/QtQuick3DAssetUtils/private/qssgscenedesc_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DAssetUtils/private/qtquick3dassetutilsglobal_p.h>
#include <QtQuick3DAssetUtils/QtQuick3DAssetUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DAssetUtils/private/qssgscenedesc_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGSceneDesc::Property::~Property()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSSGSceneDesc8PropertyD1Ev(QSSGSceneDesc::Property *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qvariant.h>
#include <QtCore/qbytearray.h>

//  QSSGSceneDesc::Property::Property()
extern "C" Q_DECL_EXPORT
QSSGSceneDesc::Property *ritual_ZN13QSSGSceneDesc8PropertyC1Ev() {
  return new QSSGSceneDesc::Property();
}

//  QSSGSceneDesc::Property::Property(const QSSGSceneDesc::Property &other)
extern "C" Q_DECL_EXPORT
QSSGSceneDesc::Property *ritual_ZN13QSSGSceneDesc8PropertyC1ERKS0_(
    const QSSGSceneDesc::Property *other) {
  return new QSSGSceneDesc::Property(*other);
}

//  reads the data member QVariant QSSGSceneDesc::Property::value
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_13QSSGSceneDesc8Property5value(
    QSSGSceneDesc::Property *self) {
  return &self->value;
}

//  writes the data member QVariant QSSGSceneDesc::Property::value
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGSceneDesc8Property5value(
    QSSGSceneDesc::Property *self,
    const QVariant *value) {
  self->value = *value;
}

//  reads the data member QByteArray QSSGSceneDesc::Property::name
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_13QSSGSceneDesc8Property4name(
    QSSGSceneDesc::Property *self) {
  return &self->name;
}

//  writes the data member QByteArray QSSGSceneDesc::Property::name
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGSceneDesc8Property4name(
    QSSGSceneDesc::Property *self,
    const QByteArray *value) {
  self->name = *value;
}

//  reads the data member QSSGSceneDesc::PropertyCall *
//      QSSGSceneDesc::Property::call
extern "C" Q_DECL_EXPORT
QSSGSceneDesc::PropertyCall *ritual_get_13QSSGSceneDesc8Property4call(
    QSSGSceneDesc::Property *self) {
  return self->call;
}

//  writes the data member QSSGSceneDesc::PropertyCall *
//      QSSGSceneDesc::Property::call
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGSceneDesc8Property4call(
    QSSGSceneDesc::Property *self,
    QSSGSceneDesc::PropertyCall *value) {
  self->call = value;
}

//  reads the data member Type QSSGSceneDesc::Property::type
extern "C" Q_DECL_EXPORT
QSSGSceneDesc::Property::Type ritual_get_13QSSGSceneDesc8Property4type(
    QSSGSceneDesc::Property *self) {
  return self->type;
}

//  writes the data member Type QSSGSceneDesc::Property::type
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGSceneDesc8Property4type(
    QSSGSceneDesc::Property *self,
    QSSGSceneDesc::Property::Type value) {
  self->type = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGSceneDesc::Property, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGSceneDesc_Property() {
  return new QMetaType(QMetaType::fromType<QSSGSceneDesc::Property>());
}
