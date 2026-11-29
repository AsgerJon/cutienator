//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRhiShaderPipeline::CommonUniformIndices::ImageIndices::~ImageIndices(
//      )
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSSGRhiShaderPipeline20CommonUniformIndices12ImageIndicesD1Ev(
    QSSGRhiShaderPipeline::CommonUniformIndices::ImageIndices *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGRhiShaderPipeline::CommonUniformIndices::ImageIndices::ImageIndices()
extern "C" Q_DECL_EXPORT
QSSGRhiShaderPipeline::CommonUniformIndices::ImageIndices *ritual_ZN21QSSGRhiShaderPipeline20CommonUniformIndices12ImageIndicesC1Ev() {
  return new QSSGRhiShaderPipeline::CommonUniformIndices::ImageIndices();
}

//  QSSGRhiShaderPipeline::CommonUniformIndices::ImageIndices::ImageIndices(c
//      onst QSSGRhiShaderPipeline::CommonUniformIndices::ImageIndices
//      &other)
extern "C" Q_DECL_EXPORT
QSSGRhiShaderPipeline::CommonUniformIndices::ImageIndices *ritual_ZN21QSSGRhiShaderPipeline20CommonUniformIndices12ImageIndicesC1ERKS1_(
    const QSSGRhiShaderPipeline::CommonUniformIndices::ImageIndices *other) {
  return new QSSGRhiShaderPipeline::CommonUniformIndices::ImageIndices(
      *other);
}

//  reads the data member int QSSGRhiShaderPipeline::CommonUniformIndices::Im
//      ageIndices::imageRotationsUniformIndex
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices12ImageIndices26imageRotationsUniformIndex(
    QSSGRhiShaderPipeline::CommonUniformIndices::ImageIndices *self) {
  return self->imageRotationsUniformIndex;
}

//  writes the data member int QSSGRhiShaderPipeline::CommonUniformIndices::I
//      mageIndices::imageRotationsUniformIndex
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices12ImageIndices26imageRotationsUniformIndex(
    QSSGRhiShaderPipeline::CommonUniformIndices::ImageIndices *self,
    int value) {
  self->imageRotationsUniformIndex = value;
}

//  reads the data member int QSSGRhiShaderPipeline::CommonUniformIndices::Im
//      ageIndices::imageOffsetsUniformIndex
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRhiShaderPipeline20CommonUniformIndices12ImageIndices24imageOffsetsUniformIndex(
    QSSGRhiShaderPipeline::CommonUniformIndices::ImageIndices *self) {
  return self->imageOffsetsUniformIndex;
}

//  writes the data member int QSSGRhiShaderPipeline::CommonUniformIndices::I
//      mageIndices::imageOffsetsUniformIndex
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRhiShaderPipeline20CommonUniformIndices12ImageIndices24imageOffsetsUniformIndex(
    QSSGRhiShaderPipeline::CommonUniformIndices::ImageIndices *self,
    int value) {
  self->imageOffsetsUniformIndex = value;
}
