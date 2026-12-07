//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssgrenderbasetypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DUtils/private/qtquick3dutilsglobal_p.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/private/qssgrenderbasetypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtCore/qvariant.h>

//  QSSGBaseTypeProperty::QSSGBaseTypeProperty()
extern "C" Q_DECL_EXPORT
QSSGBaseTypeProperty *ritual_ZN20QSSGBaseTypePropertyC1Ev() {
  return new QSSGBaseTypeProperty();
}

//  QSSGBaseTypeProperty::QSSGBaseTypeProperty(const QByteArray &name, const
//      QByteArray &typeName, const QVariant &value,
//      QSSGRenderShaderValue::Type shaderDataType, int pid)
extern "C" Q_DECL_EXPORT
QSSGBaseTypeProperty *ritual_ZN20QSSGBaseTypePropertyC1ERK10QByteArrayS2_RK8QVariantN21QSSGRenderShaderValue4TypeEi(
    const QByteArray *name,
    const QByteArray *typeName,
    const QVariant *value,
    QSSGRenderShaderValue::Type shaderDataType,
    int pid) {
  return new QSSGBaseTypeProperty(
      *name,
      *typeName,
      *value,
      shaderDataType,
      pid);
}

//  QSSGBaseTypeProperty::~QSSGBaseTypeProperty()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QSSGBaseTypePropertyD1Ev(QSSGBaseTypeProperty *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QSSGBaseTypeProperty::QSSGBaseTypeProperty(const QSSGBaseTypeProperty
//      &other)
extern "C" Q_DECL_EXPORT
QSSGBaseTypeProperty *ritual_ZN20QSSGBaseTypePropertyC1ERKS_(
    const QSSGBaseTypeProperty *other) {
  return new QSSGBaseTypeProperty(*other);
}

//  reads the data member QByteArray QSSGBaseTypeProperty::name
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_20QSSGBaseTypeProperty4name(
    QSSGBaseTypeProperty *self) {
  return &self->name;
}

//  writes the data member QByteArray QSSGBaseTypeProperty::name
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGBaseTypeProperty4name(
    QSSGBaseTypeProperty *self,
    const QByteArray *value) {
  self->name = *value;
}

//  reads the data member QByteArray QSSGBaseTypeProperty::typeName
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_20QSSGBaseTypeProperty8typeName(
    QSSGBaseTypeProperty *self) {
  return &self->typeName;
}

//  writes the data member QByteArray QSSGBaseTypeProperty::typeName
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGBaseTypeProperty8typeName(
    QSSGBaseTypeProperty *self,
    const QByteArray *value) {
  self->typeName = *value;
}

//  reads the data member QVariant QSSGBaseTypeProperty::value
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_20QSSGBaseTypeProperty5value(
    QSSGBaseTypeProperty *self) {
  return &self->value;
}

//  writes the data member QVariant QSSGBaseTypeProperty::value
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGBaseTypeProperty5value(
    QSSGBaseTypeProperty *self,
    const QVariant *value) {
  self->value = *value;
}

//  reads the data member QSSGRenderShaderValue::Type
//      QSSGBaseTypeProperty::shaderDataType
extern "C" Q_DECL_EXPORT
QSSGRenderShaderValue::Type ritual_get_20QSSGBaseTypeProperty14shaderDataType(
    QSSGBaseTypeProperty *self) {
  return self->shaderDataType;
}

//  writes the data member QSSGRenderShaderValue::Type
//      QSSGBaseTypeProperty::shaderDataType
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGBaseTypeProperty14shaderDataType(
    QSSGBaseTypeProperty *self,
    QSSGRenderShaderValue::Type value) {
  self->shaderDataType = value;
}

//  reads the data member int QSSGBaseTypeProperty::pid
extern "C" Q_DECL_EXPORT
int ritual_get_20QSSGBaseTypeProperty3pid(QSSGBaseTypeProperty *self) {
  return self->pid;
}

//  writes the data member int QSSGBaseTypeProperty::pid
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGBaseTypeProperty3pid(
    QSSGBaseTypeProperty *self,
    int value) {
  self->pid = value;
}

//  QList<QSSGBaseTypeProperty>::QList()
extern "C" Q_DECL_EXPORT
QList<QSSGBaseTypeProperty> *ritual_list_make_QSSGBaseTypeProperty() {
  return new QList<QSSGBaseTypeProperty>();
}

//  void QList<QSSGBaseTypeProperty>::append(const QSSGBaseTypeProperty
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSSGBaseTypeProperty(
    QList<QSSGBaseTypeProperty> *self,
    const QSSGBaseTypeProperty *element) {
  self->append(*element);
}

//  qsizetype QList<QSSGBaseTypeProperty>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSSGBaseTypeProperty(
    const QList<QSSGBaseTypeProperty> *self) {
  return self->size();
}

//  const QSSGBaseTypeProperty &QList<QSSGBaseTypeProperty>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QSSGBaseTypeProperty *ritual_list_at_QSSGBaseTypeProperty(
    const QList<QSSGBaseTypeProperty> *self,
    long long index) {
  return new QSSGBaseTypeProperty(self->at(index));
}

//  QList<QSSGBaseTypeProperty>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSSGBaseTypeProperty(
    QList<QSSGBaseTypeProperty> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGBaseTypeProperty, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGBaseTypeProperty() {
  return new QMetaType(QMetaType::fromType<QSSGBaseTypeProperty>());
}

//  the QMetaType of QList<QSSGBaseTypeProperty>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSSGBaseTypeProperty() {
  return new QMetaType(QMetaType::fromType<QList<QSSGBaseTypeProperty>>());
}

//  the QMetaSequence of QList<QSSGBaseTypeProperty>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSSGBaseTypeProperty() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSSGBaseTypeProperty>>());
}
