//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QSSGRhiDrawCallData::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRhiDrawCallData5resetEv(QSSGRhiDrawCallData *self) {
  self->reset();
}

//  QSSGRhiDrawCallData::~QSSGRhiDrawCallData()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRhiDrawCallDataD1Ev(QSSGRhiDrawCallData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/ssg/qssgrhicontext.h>
#include <QtCore/qlist.h>

//  QSSGRhiDrawCallData::QSSGRhiDrawCallData()
extern "C" Q_DECL_EXPORT
QSSGRhiDrawCallData *ritual_ZN19QSSGRhiDrawCallDataC1Ev() {
  return new QSSGRhiDrawCallData();
}

//  QSSGRhiDrawCallData::QSSGRhiDrawCallData(const QSSGRhiDrawCallData
//      &other)
extern "C" Q_DECL_EXPORT
QSSGRhiDrawCallData *ritual_ZN19QSSGRhiDrawCallDataC1ERKS_(
    const QSSGRhiDrawCallData *other) {
  return new QSSGRhiDrawCallData(*other);
}

//  reads the data member QRhiBuffer * QSSGRhiDrawCallData::ubuf
extern "C" Q_DECL_EXPORT
QRhiBuffer *ritual_get_19QSSGRhiDrawCallData4ubuf(
    QSSGRhiDrawCallData *self) {
  return self->ubuf;
}

//  writes the data member QRhiBuffer * QSSGRhiDrawCallData::ubuf
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiDrawCallData4ubuf(
    QSSGRhiDrawCallData *self,
    QRhiBuffer *value) {
  self->ubuf = value;
}

//  reads the data member QRhiShaderResourceBindings *
//      QSSGRhiDrawCallData::srb
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBindings *ritual_get_19QSSGRhiDrawCallData3srb(
    QSSGRhiDrawCallData *self) {
  return self->srb;
}

//  writes the data member QRhiShaderResourceBindings *
//      QSSGRhiDrawCallData::srb
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiDrawCallData3srb(
    QSSGRhiDrawCallData *self,
    QRhiShaderResourceBindings *value) {
  self->srb = value;
}

//  reads the data member QSSGRhiShaderResourceBindingList
//      QSSGRhiDrawCallData::bindings
extern "C" Q_DECL_EXPORT
QSSGRhiShaderResourceBindingList *ritual_get_19QSSGRhiDrawCallData8bindings(
    QSSGRhiDrawCallData *self) {
  return &self->bindings;
}

//  writes the data member QSSGRhiShaderResourceBindingList
//      QSSGRhiDrawCallData::bindings
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiDrawCallData8bindings(
    QSSGRhiDrawCallData *self,
    const QSSGRhiShaderResourceBindingList *value) {
  self->bindings = *value;
}

//  reads the data member QRhiGraphicsPipeline *
//      QSSGRhiDrawCallData::pipeline
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline *ritual_get_19QSSGRhiDrawCallData8pipeline(
    QSSGRhiDrawCallData *self) {
  return self->pipeline;
}

//  writes the data member QRhiGraphicsPipeline *
//      QSSGRhiDrawCallData::pipeline
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiDrawCallData8pipeline(
    QSSGRhiDrawCallData *self,
    QRhiGraphicsPipeline *value) {
  self->pipeline = value;
}

//  reads the data member size_t
//      QSSGRhiDrawCallData::renderTargetDescriptionHash
extern "C" Q_DECL_EXPORT
size_t ritual_get_19QSSGRhiDrawCallData27renderTargetDescriptionHash(
    QSSGRhiDrawCallData *self) {
  return self->renderTargetDescriptionHash;
}

//  writes the data member size_t
//      QSSGRhiDrawCallData::renderTargetDescriptionHash
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiDrawCallData27renderTargetDescriptionHash(
    QSSGRhiDrawCallData *self,
    size_t value) {
  self->renderTargetDescriptionHash = value;
}

//  reads the data member QVector<quint32>
//      QSSGRhiDrawCallData::renderTargetDescription
extern "C" Q_DECL_EXPORT
QList<unsigned int> *ritual_get_19QSSGRhiDrawCallData23renderTargetDescription(
    QSSGRhiDrawCallData *self) {
  return &self->renderTargetDescription;
}

//  writes the data member QVector<quint32>
//      QSSGRhiDrawCallData::renderTargetDescription
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiDrawCallData23renderTargetDescription(
    QSSGRhiDrawCallData *self,
    const QList<unsigned int> *value) {
  self->renderTargetDescription = *value;
}

//  reads the data member QSSGRhiGraphicsPipelineState
//      QSSGRhiDrawCallData::ps
extern "C" Q_DECL_EXPORT
QSSGRhiGraphicsPipelineState *ritual_get_19QSSGRhiDrawCallData2ps(
    QSSGRhiDrawCallData *self) {
  return &self->ps;
}

//  writes the data member QSSGRhiGraphicsPipelineState
//      QSSGRhiDrawCallData::ps
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiDrawCallData2ps(
    QSSGRhiDrawCallData *self,
    const QSSGRhiGraphicsPipelineState *value) {
  self->ps = *value;
}
