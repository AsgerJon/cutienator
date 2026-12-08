//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendereffect_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendereffect_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRenderEffect::TextureProperty::~TextureProperty()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSSGRenderEffect15TexturePropertyD1Ev(
    QSSGRenderEffect::TextureProperty *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>

//  QSSGRenderEffect::TextureProperty::TextureProperty()
extern "C" Q_DECL_EXPORT
QSSGRenderEffect::TextureProperty *ritual_ZN16QSSGRenderEffect15TexturePropertyC1Ev() {
  return new QSSGRenderEffect::TextureProperty();
}

//  QSSGRenderEffect::TextureProperty::TextureProperty(const
//      QSSGRenderEffect::TextureProperty &other)
extern "C" Q_DECL_EXPORT
QSSGRenderEffect::TextureProperty *ritual_ZN16QSSGRenderEffect15TexturePropertyC1ERKS0_(
    const QSSGRenderEffect::TextureProperty *other) {
  return new QSSGRenderEffect::TextureProperty(*other);
}

//  reads the data member QSSGRenderImage *
//      QSSGRenderEffect::TextureProperty::texImage
extern "C" Q_DECL_EXPORT
QSSGRenderImage *ritual_get_16QSSGRenderEffect15TextureProperty8texImage(
    QSSGRenderEffect::TextureProperty *self) {
  return self->texImage;
}

//  writes the data member QSSGRenderImage *
//      QSSGRenderEffect::TextureProperty::texImage
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGRenderEffect15TextureProperty8texImage(
    QSSGRenderEffect::TextureProperty *self,
    QSSGRenderImage *value) {
  self->texImage = value;
}

//  reads the data member QByteArray QSSGRenderEffect::TextureProperty::name
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_16QSSGRenderEffect15TextureProperty4name(
    QSSGRenderEffect::TextureProperty *self) {
  return &self->name;
}

//  writes the data member QByteArray QSSGRenderEffect::TextureProperty::name
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGRenderEffect15TextureProperty4name(
    QSSGRenderEffect::TextureProperty *self,
    const QByteArray *value) {
  self->name = *value;
}

//  reads the data member QSSGRenderShaderValue::Type
//      QSSGRenderEffect::TextureProperty::shaderDataType
extern "C" Q_DECL_EXPORT
QSSGRenderShaderValue::Type ritual_get_16QSSGRenderEffect15TextureProperty14shaderDataType(
    QSSGRenderEffect::TextureProperty *self) {
  return self->shaderDataType;
}

//  writes the data member QSSGRenderShaderValue::Type
//      QSSGRenderEffect::TextureProperty::shaderDataType
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGRenderEffect15TextureProperty14shaderDataType(
    QSSGRenderEffect::TextureProperty *self,
    QSSGRenderShaderValue::Type value) {
  self->shaderDataType = value;
}

//  reads the data member QSSGRenderTextureFilterOp
//      QSSGRenderEffect::TextureProperty::minFilterType
extern "C" Q_DECL_EXPORT
QSSGRenderTextureFilterOp ritual_get_16QSSGRenderEffect15TextureProperty13minFilterType(
    QSSGRenderEffect::TextureProperty *self) {
  return self->minFilterType;
}

//  writes the data member QSSGRenderTextureFilterOp
//      QSSGRenderEffect::TextureProperty::minFilterType
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGRenderEffect15TextureProperty13minFilterType(
    QSSGRenderEffect::TextureProperty *self,
    QSSGRenderTextureFilterOp value) {
  self->minFilterType = value;
}

//  reads the data member QSSGRenderTextureFilterOp
//      QSSGRenderEffect::TextureProperty::magFilterType
extern "C" Q_DECL_EXPORT
QSSGRenderTextureFilterOp ritual_get_16QSSGRenderEffect15TextureProperty13magFilterType(
    QSSGRenderEffect::TextureProperty *self) {
  return self->magFilterType;
}

//  writes the data member QSSGRenderTextureFilterOp
//      QSSGRenderEffect::TextureProperty::magFilterType
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGRenderEffect15TextureProperty13magFilterType(
    QSSGRenderEffect::TextureProperty *self,
    QSSGRenderTextureFilterOp value) {
  self->magFilterType = value;
}

//  reads the data member QSSGRenderTextureFilterOp
//      QSSGRenderEffect::TextureProperty::mipFilterType
extern "C" Q_DECL_EXPORT
QSSGRenderTextureFilterOp ritual_get_16QSSGRenderEffect15TextureProperty13mipFilterType(
    QSSGRenderEffect::TextureProperty *self) {
  return self->mipFilterType;
}

//  writes the data member QSSGRenderTextureFilterOp
//      QSSGRenderEffect::TextureProperty::mipFilterType
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGRenderEffect15TextureProperty13mipFilterType(
    QSSGRenderEffect::TextureProperty *self,
    QSSGRenderTextureFilterOp value) {
  self->mipFilterType = value;
}

//  reads the data member QSSGRenderTextureCoordOp
//      QSSGRenderEffect::TextureProperty::horizontalClampType
extern "C" Q_DECL_EXPORT
QSSGRenderTextureCoordOp ritual_get_16QSSGRenderEffect15TextureProperty19horizontalClampType(
    QSSGRenderEffect::TextureProperty *self) {
  return self->horizontalClampType;
}

//  writes the data member QSSGRenderTextureCoordOp
//      QSSGRenderEffect::TextureProperty::horizontalClampType
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGRenderEffect15TextureProperty19horizontalClampType(
    QSSGRenderEffect::TextureProperty *self,
    QSSGRenderTextureCoordOp value) {
  self->horizontalClampType = value;
}

//  reads the data member QSSGRenderTextureCoordOp
//      QSSGRenderEffect::TextureProperty::verticalClampType
extern "C" Q_DECL_EXPORT
QSSGRenderTextureCoordOp ritual_get_16QSSGRenderEffect15TextureProperty17verticalClampType(
    QSSGRenderEffect::TextureProperty *self) {
  return self->verticalClampType;
}

//  writes the data member QSSGRenderTextureCoordOp
//      QSSGRenderEffect::TextureProperty::verticalClampType
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGRenderEffect15TextureProperty17verticalClampType(
    QSSGRenderEffect::TextureProperty *self,
    QSSGRenderTextureCoordOp value) {
  self->verticalClampType = value;
}

//  reads the data member QSSGRenderTextureCoordOp
//      QSSGRenderEffect::TextureProperty::zClampType
extern "C" Q_DECL_EXPORT
QSSGRenderTextureCoordOp ritual_get_16QSSGRenderEffect15TextureProperty10zClampType(
    QSSGRenderEffect::TextureProperty *self) {
  return self->zClampType;
}

//  writes the data member QSSGRenderTextureCoordOp
//      QSSGRenderEffect::TextureProperty::zClampType
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGRenderEffect15TextureProperty10zClampType(
    QSSGRenderEffect::TextureProperty *self,
    QSSGRenderTextureCoordOp value) {
  self->zClampType = value;
}

//  reads the data member QSSGRenderTextureTypeValue
//      QSSGRenderEffect::TextureProperty::usageType
extern "C" Q_DECL_EXPORT
QSSGRenderTextureTypeValue ritual_get_16QSSGRenderEffect15TextureProperty9usageType(
    QSSGRenderEffect::TextureProperty *self) {
  return self->usageType;
}

//  writes the data member QSSGRenderTextureTypeValue
//      QSSGRenderEffect::TextureProperty::usageType
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGRenderEffect15TextureProperty9usageType(
    QSSGRenderEffect::TextureProperty *self,
    QSSGRenderTextureTypeValue value) {
  self->usageType = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

//  QList<QSSGRenderEffect::TextureProperty>::QList()
extern "C" Q_DECL_EXPORT
QList<QSSGRenderEffect::TextureProperty> *ritual_list_make_QSSGRenderEffect__TextureProperty() {
  return new QList<QSSGRenderEffect::TextureProperty>();
}

//  void QList<QSSGRenderEffect::TextureProperty>::append(const
//      QSSGRenderEffect::TextureProperty &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSSGRenderEffect__TextureProperty(
    QList<QSSGRenderEffect::TextureProperty> *self,
    const QSSGRenderEffect::TextureProperty *element) {
  self->append(*element);
}

//  qsizetype QList<QSSGRenderEffect::TextureProperty>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSSGRenderEffect__TextureProperty(
    const QList<QSSGRenderEffect::TextureProperty> *self) {
  return self->size();
}

//  const QSSGRenderEffect::TextureProperty
//      &QList<QSSGRenderEffect::TextureProperty>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QSSGRenderEffect::TextureProperty *ritual_list_at_QSSGRenderEffect__TextureProperty(
    const QList<QSSGRenderEffect::TextureProperty> *self,
    long long index) {
  return new QSSGRenderEffect::TextureProperty(self->at(index));
}

//  QList<QSSGRenderEffect::TextureProperty>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSSGRenderEffect__TextureProperty(
    QList<QSSGRenderEffect::TextureProperty> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderEffect::TextureProperty, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderEffect_TextureProperty() {
  return new QMetaType(QMetaType::fromType<QSSGRenderEffect::TextureProperty>());
}

//  the QMetaType of QList<QSSGRenderEffect::TextureProperty>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSSGRenderEffect__TextureProperty() {
  return new QMetaType(QMetaType::fromType<QList<QSSGRenderEffect::TextureProperty>>());
}

//  the QMetaSequence of QList<QSSGRenderEffect::TextureProperty>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSSGRenderEffect__TextureProperty() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSSGRenderEffect::TextureProperty>>());
}
