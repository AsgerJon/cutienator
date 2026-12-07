//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershadermetadata_p
//  .h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendershadermetadata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRenderShaderMetadata::ShaderMetaData::~ShaderMetaData()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QSSGRenderShaderMetadata14ShaderMetaDataD1Ev(
    QSSGRenderShaderMetadata::ShaderMetaData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QSSGRenderShaderMetadata::ShaderMetaData::ShaderMetaData()
extern "C" Q_DECL_EXPORT
QSSGRenderShaderMetadata::ShaderMetaData *ritual_ZN24QSSGRenderShaderMetadata14ShaderMetaDataC1Ev() {
  return new QSSGRenderShaderMetadata::ShaderMetaData();
}

//  QSSGRenderShaderMetadata::ShaderMetaData::ShaderMetaData(const
//      QSSGRenderShaderMetadata::ShaderMetaData &other)
extern "C" Q_DECL_EXPORT
QSSGRenderShaderMetadata::ShaderMetaData *ritual_ZN24QSSGRenderShaderMetadata14ShaderMetaDataC1ERKS0_(
    const QSSGRenderShaderMetadata::ShaderMetaData *other) {
  return new QSSGRenderShaderMetadata::ShaderMetaData(*other);
}

//  reads the data member QVector<Uniform>
//      QSSGRenderShaderMetadata::ShaderMetaData::uniforms
extern "C" Q_DECL_EXPORT
QList<QSSGRenderShaderMetadata::Uniform> *ritual_get_24QSSGRenderShaderMetadata14ShaderMetaData8uniforms(
    QSSGRenderShaderMetadata::ShaderMetaData *self) {
  return &self->uniforms;
}

//  writes the data member QVector<Uniform>
//      QSSGRenderShaderMetadata::ShaderMetaData::uniforms
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderShaderMetadata14ShaderMetaData8uniforms(
    QSSGRenderShaderMetadata::ShaderMetaData *self,
    const QList<QSSGRenderShaderMetadata::Uniform> *value) {
  self->uniforms = *value;
}

//  reads the data member QVector<Image>
//      QSSGRenderShaderMetadata::ShaderMetaData::images
extern "C" Q_DECL_EXPORT
QList<QSSGRenderShaderMetadata::Image> *ritual_get_24QSSGRenderShaderMetadata14ShaderMetaData6images(
    QSSGRenderShaderMetadata::ShaderMetaData *self) {
  return &self->images;
}

//  writes the data member QVector<Image>
//      QSSGRenderShaderMetadata::ShaderMetaData::images
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderShaderMetadata14ShaderMetaData6images(
    QSSGRenderShaderMetadata::ShaderMetaData *self,
    const QList<QSSGRenderShaderMetadata::Image> *value) {
  self->images = *value;
}

//  reads the data member QVector<InputOutput>
//      QSSGRenderShaderMetadata::ShaderMetaData::inputs
extern "C" Q_DECL_EXPORT
QList<QSSGRenderShaderMetadata::InputOutput> *ritual_get_24QSSGRenderShaderMetadata14ShaderMetaData6inputs(
    QSSGRenderShaderMetadata::ShaderMetaData *self) {
  return &self->inputs;
}

//  writes the data member QVector<InputOutput>
//      QSSGRenderShaderMetadata::ShaderMetaData::inputs
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderShaderMetadata14ShaderMetaData6inputs(
    QSSGRenderShaderMetadata::ShaderMetaData *self,
    const QList<QSSGRenderShaderMetadata::InputOutput> *value) {
  self->inputs = *value;
}

//  reads the data member QVector<InputOutput>
//      QSSGRenderShaderMetadata::ShaderMetaData::outputs
extern "C" Q_DECL_EXPORT
QList<QSSGRenderShaderMetadata::InputOutput> *ritual_get_24QSSGRenderShaderMetadata14ShaderMetaData7outputs(
    QSSGRenderShaderMetadata::ShaderMetaData *self) {
  return &self->outputs;
}

//  writes the data member QVector<InputOutput>
//      QSSGRenderShaderMetadata::ShaderMetaData::outputs
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderShaderMetadata14ShaderMetaData7outputs(
    QSSGRenderShaderMetadata::ShaderMetaData *self,
    const QList<QSSGRenderShaderMetadata::InputOutput> *value) {
  self->outputs = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderShaderMetadata::ShaderMetaData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderShaderMetadata_ShaderMetaData() {
  return new QMetaType(QMetaType::fromType<QSSGRenderShaderMetadata::ShaderMetaData>());
}
