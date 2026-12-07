//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendercustommaterial_p
//  .h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendercustommaterial_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtCore/qvariant.h>

//  QSSGRenderCustomMaterial::Property::Property()
extern "C" Q_DECL_EXPORT
QSSGRenderCustomMaterial::Property *ritual_ZN24QSSGRenderCustomMaterial8PropertyC1Ev() {
  return new QSSGRenderCustomMaterial::Property();
}

//  QSSGRenderCustomMaterial::Property::Property(const QByteArray &name,
//      const QVariant &value, QSSGRenderShaderValue::Type shaderDataType,
//      int pid)
extern "C" Q_DECL_EXPORT
QSSGRenderCustomMaterial::Property *ritual_ZN24QSSGRenderCustomMaterial8PropertyC1ERK10QByteArrayRK8QVariantN21QSSGRenderShaderValue4TypeEi(
    const QByteArray *name,
    const QVariant *value,
    QSSGRenderShaderValue::Type shaderDataType,
    int pid) {
  return new QSSGRenderCustomMaterial::Property(
      *name,
      *value,
      shaderDataType,
      pid);
}

//  QSSGRenderCustomMaterial::Property::~Property()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QSSGRenderCustomMaterial8PropertyD1Ev(
    QSSGRenderCustomMaterial::Property *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGRenderCustomMaterial::Property::Property(const
//      QSSGRenderCustomMaterial::Property &other)
extern "C" Q_DECL_EXPORT
QSSGRenderCustomMaterial::Property *ritual_ZN24QSSGRenderCustomMaterial8PropertyC1ERKS0_(
    const QSSGRenderCustomMaterial::Property *other) {
  return new QSSGRenderCustomMaterial::Property(*other);
}

//  reads the data member QByteArray QSSGRenderCustomMaterial::Property::name
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_24QSSGRenderCustomMaterial8Property4name(
    QSSGRenderCustomMaterial::Property *self) {
  return &self->name;
}

//  writes the data member QByteArray
//      QSSGRenderCustomMaterial::Property::name
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderCustomMaterial8Property4name(
    QSSGRenderCustomMaterial::Property *self,
    const QByteArray *value) {
  self->name = *value;
}

//  reads the data member QVariant QSSGRenderCustomMaterial::Property::value
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_24QSSGRenderCustomMaterial8Property5value(
    QSSGRenderCustomMaterial::Property *self) {
  return &self->value;
}

//  writes the data member QVariant QSSGRenderCustomMaterial::Property::value
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderCustomMaterial8Property5value(
    QSSGRenderCustomMaterial::Property *self,
    const QVariant *value) {
  self->value = *value;
}

//  reads the data member QSSGRenderShaderValue::Type
//      QSSGRenderCustomMaterial::Property::shaderDataType
extern "C" Q_DECL_EXPORT
QSSGRenderShaderValue::Type ritual_get_24QSSGRenderCustomMaterial8Property14shaderDataType(
    QSSGRenderCustomMaterial::Property *self) {
  return self->shaderDataType;
}

//  writes the data member QSSGRenderShaderValue::Type
//      QSSGRenderCustomMaterial::Property::shaderDataType
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderCustomMaterial8Property14shaderDataType(
    QSSGRenderCustomMaterial::Property *self,
    QSSGRenderShaderValue::Type value) {
  self->shaderDataType = value;
}

//  reads the data member int QSSGRenderCustomMaterial::Property::pid
extern "C" Q_DECL_EXPORT
int ritual_get_24QSSGRenderCustomMaterial8Property3pid(
    QSSGRenderCustomMaterial::Property *self) {
  return self->pid;
}

//  writes the data member int QSSGRenderCustomMaterial::Property::pid
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderCustomMaterial8Property3pid(
    QSSGRenderCustomMaterial::Property *self,
    int value) {
  self->pid = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderCustomMaterial::Property, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderCustomMaterial_Property() {
  return new QMetaType(QMetaType::fromType<QSSGRenderCustomMaterial::Property>());
}
