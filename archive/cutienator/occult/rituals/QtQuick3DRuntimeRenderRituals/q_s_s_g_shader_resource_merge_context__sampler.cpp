//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgshaderresourcemergecon
//  text_p.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgshaderresourcemergecontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGShaderResourceMergeContext::Sampler::~Sampler()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QSSGShaderResourceMergeContext7SamplerD1Ev(
    QSSGShaderResourceMergeContext::Sampler *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>

//  QSSGShaderResourceMergeContext::Sampler::Sampler()
extern "C" Q_DECL_EXPORT
QSSGShaderResourceMergeContext::Sampler *ritual_ZN30QSSGShaderResourceMergeContext7SamplerC1Ev() {
  return new QSSGShaderResourceMergeContext::Sampler();
}

//  QSSGShaderResourceMergeContext::Sampler::Sampler(const
//      QSSGShaderResourceMergeContext::Sampler &other)
extern "C" Q_DECL_EXPORT
QSSGShaderResourceMergeContext::Sampler *ritual_ZN30QSSGShaderResourceMergeContext7SamplerC1ERKS0_(
    const QSSGShaderResourceMergeContext::Sampler *other) {
  return new QSSGShaderResourceMergeContext::Sampler(*other);
}

//  reads the data member QByteArray
//      QSSGShaderResourceMergeContext::Sampler::type
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_30QSSGShaderResourceMergeContext7Sampler4type(
    QSSGShaderResourceMergeContext::Sampler *self) {
  return &self->type;
}

//  writes the data member QByteArray
//      QSSGShaderResourceMergeContext::Sampler::type
extern "C" Q_DECL_EXPORT
void ritual_set_30QSSGShaderResourceMergeContext7Sampler4type(
    QSSGShaderResourceMergeContext::Sampler *self,
    const QByteArray *value) {
  self->type = *value;
}

//  reads the data member QByteArray
//      QSSGShaderResourceMergeContext::Sampler::name
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_30QSSGShaderResourceMergeContext7Sampler4name(
    QSSGShaderResourceMergeContext::Sampler *self) {
  return &self->name;
}

//  writes the data member QByteArray
//      QSSGShaderResourceMergeContext::Sampler::name
extern "C" Q_DECL_EXPORT
void ritual_set_30QSSGShaderResourceMergeContext7Sampler4name(
    QSSGShaderResourceMergeContext::Sampler *self,
    const QByteArray *value) {
  self->name = *value;
}

//  reads the data member QSSGRenderShaderMetadata::Uniform::Condition
//      QSSGShaderResourceMergeContext::Sampler::conditionType
extern "C" Q_DECL_EXPORT
QSSGRenderShaderMetadata::Uniform::Condition ritual_get_30QSSGShaderResourceMergeContext7Sampler13conditionType(
    QSSGShaderResourceMergeContext::Sampler *self) {
  return self->conditionType;
}

//  writes the data member QSSGRenderShaderMetadata::Uniform::Condition
//      QSSGShaderResourceMergeContext::Sampler::conditionType
extern "C" Q_DECL_EXPORT
void ritual_set_30QSSGShaderResourceMergeContext7Sampler13conditionType(
    QSSGShaderResourceMergeContext::Sampler *self,
    QSSGRenderShaderMetadata::Uniform::Condition value) {
  self->conditionType = value;
}

//  reads the data member QByteArray
//      QSSGShaderResourceMergeContext::Sampler::conditionName
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_30QSSGShaderResourceMergeContext7Sampler13conditionName(
    QSSGShaderResourceMergeContext::Sampler *self) {
  return &self->conditionName;
}

//  writes the data member QByteArray
//      QSSGShaderResourceMergeContext::Sampler::conditionName
extern "C" Q_DECL_EXPORT
void ritual_set_30QSSGShaderResourceMergeContext7Sampler13conditionName(
    QSSGShaderResourceMergeContext::Sampler *self,
    const QByteArray *value) {
  self->conditionName = *value;
}

//  reads the data member int
//      QSSGShaderResourceMergeContext::Sampler::binding
extern "C" Q_DECL_EXPORT
int ritual_get_30QSSGShaderResourceMergeContext7Sampler7binding(
    QSSGShaderResourceMergeContext::Sampler *self) {
  return self->binding;
}

//  writes the data member int
//      QSSGShaderResourceMergeContext::Sampler::binding
extern "C" Q_DECL_EXPORT
void ritual_set_30QSSGShaderResourceMergeContext7Sampler7binding(
    QSSGShaderResourceMergeContext::Sampler *self,
    int value) {
  self->binding = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGShaderResourceMergeContext::Sampler, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGShaderResourceMergeContext_Sampler() {
  return new QMetaType(QMetaType::fromType<QSSGShaderResourceMergeContext::Sampler>());
}
