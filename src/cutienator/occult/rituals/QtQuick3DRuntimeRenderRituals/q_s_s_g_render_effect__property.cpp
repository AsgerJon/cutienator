//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendereffect_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendereffect_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtCore/qvariant.h>

//  QSSGRenderEffect::Property::Property()
extern "C" Q_DECL_EXPORT
QSSGRenderEffect::Property *ritual_ZN16QSSGRenderEffect8PropertyC1Ev() {
  return new QSSGRenderEffect::Property();
}

//  QSSGRenderEffect::Property::Property(const QByteArray &name, const
//      QByteArray &typeName, const QVariant &value,
//      QSSGRenderShaderValue::Type shaderDataType, int pid)
extern "C" Q_DECL_EXPORT
QSSGRenderEffect::Property *ritual_ZN16QSSGRenderEffect8PropertyC1ERK10QByteArrayS3_RK8QVariantN21QSSGRenderShaderValue4TypeEi(
    const QByteArray *name,
    const QByteArray *typeName,
    const QVariant *value,
    QSSGRenderShaderValue::Type shaderDataType,
    int pid) {
  return new QSSGRenderEffect::Property(
      *name,
      *typeName,
      *value,
      shaderDataType,
      pid);
}

//  QSSGRenderEffect::Property::~Property()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSSGRenderEffect8PropertyD1Ev(
    QSSGRenderEffect::Property *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGRenderEffect::Property::Property(const QSSGRenderEffect::Property
//      &other)
extern "C" Q_DECL_EXPORT
QSSGRenderEffect::Property *ritual_ZN16QSSGRenderEffect8PropertyC1ERKS0_(
    const QSSGRenderEffect::Property *other) {
  return new QSSGRenderEffect::Property(*other);
}

//  reads the data member QByteArray QSSGRenderEffect::Property::name
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_16QSSGRenderEffect8Property4name(
    QSSGRenderEffect::Property *self) {
  return &self->name;
}

//  writes the data member QByteArray QSSGRenderEffect::Property::name
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGRenderEffect8Property4name(
    QSSGRenderEffect::Property *self,
    const QByteArray *value) {
  self->name = *value;
}

//  reads the data member QByteArray QSSGRenderEffect::Property::typeName
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_16QSSGRenderEffect8Property8typeName(
    QSSGRenderEffect::Property *self) {
  return &self->typeName;
}

//  writes the data member QByteArray QSSGRenderEffect::Property::typeName
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGRenderEffect8Property8typeName(
    QSSGRenderEffect::Property *self,
    const QByteArray *value) {
  self->typeName = *value;
}

//  reads the data member QVariant QSSGRenderEffect::Property::value
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_16QSSGRenderEffect8Property5value(
    QSSGRenderEffect::Property *self) {
  return &self->value;
}

//  writes the data member QVariant QSSGRenderEffect::Property::value
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGRenderEffect8Property5value(
    QSSGRenderEffect::Property *self,
    const QVariant *value) {
  self->value = *value;
}

//  reads the data member QSSGRenderShaderValue::Type
//      QSSGRenderEffect::Property::shaderDataType
extern "C" Q_DECL_EXPORT
QSSGRenderShaderValue::Type ritual_get_16QSSGRenderEffect8Property14shaderDataType(
    QSSGRenderEffect::Property *self) {
  return self->shaderDataType;
}

//  writes the data member QSSGRenderShaderValue::Type
//      QSSGRenderEffect::Property::shaderDataType
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGRenderEffect8Property14shaderDataType(
    QSSGRenderEffect::Property *self,
    QSSGRenderShaderValue::Type value) {
  self->shaderDataType = value;
}

//  reads the data member int QSSGRenderEffect::Property::pid
extern "C" Q_DECL_EXPORT
int ritual_get_16QSSGRenderEffect8Property3pid(
    QSSGRenderEffect::Property *self) {
  return self->pid;
}

//  writes the data member int QSSGRenderEffect::Property::pid
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGRenderEffect8Property3pid(
    QSSGRenderEffect::Property *self,
    int value) {
  self->pid = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

//  QList<QSSGRenderEffect::Property>::QList()
extern "C" Q_DECL_EXPORT
QList<QSSGRenderEffect::Property> *ritual_list_make_QSSGRenderEffect__Property() {
  return new QList<QSSGRenderEffect::Property>();
}

//  void QList<QSSGRenderEffect::Property>::append(const
//      QSSGRenderEffect::Property &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSSGRenderEffect__Property(
    QList<QSSGRenderEffect::Property> *self,
    const QSSGRenderEffect::Property *element) {
  self->append(*element);
}

//  qsizetype QList<QSSGRenderEffect::Property>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSSGRenderEffect__Property(
    const QList<QSSGRenderEffect::Property> *self) {
  return self->size();
}

//  const QSSGRenderEffect::Property
//      &QList<QSSGRenderEffect::Property>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QSSGRenderEffect::Property *ritual_list_at_QSSGRenderEffect__Property(
    const QList<QSSGRenderEffect::Property> *self,
    long long index) {
  return new QSSGRenderEffect::Property(self->at(index));
}

//  QList<QSSGRenderEffect::Property>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSSGRenderEffect__Property(
    QList<QSSGRenderEffect::Property> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderEffect::Property, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderEffect_Property() {
  return new QMetaType(QMetaType::fromType<QSSGRenderEffect::Property>());
}

//  the QMetaType of QList<QSSGRenderEffect::Property>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSSGRenderEffect__Property() {
  return new QMetaType(QMetaType::fromType<QList<QSSGRenderEffect::Property>>());
}

//  the QMetaSequence of QList<QSSGRenderEffect::Property>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSSGRenderEffect__Property() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSSGRenderEffect::Property>>());
}
