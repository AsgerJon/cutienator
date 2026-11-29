//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qshader.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/rhi/qshader.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QShader::SeparateToCombinedImageSamplerMapping::~SeparateToCombinedImageS
//      amplerMapping()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QShader37SeparateToCombinedImageSamplerMappingD1Ev(
    QShader::SeparateToCombinedImageSamplerMapping *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>

//  QShader::SeparateToCombinedImageSamplerMapping::SeparateToCombinedImageSa
//      mplerMapping()
extern "C" Q_DECL_EXPORT
QShader::SeparateToCombinedImageSamplerMapping *ritual_ZN7QShader37SeparateToCombinedImageSamplerMappingC1Ev() {
  return new QShader::SeparateToCombinedImageSamplerMapping();
}

//  QShader::SeparateToCombinedImageSamplerMapping::SeparateToCombinedImageSa
//      mplerMapping(const QShader::SeparateToCombinedImageSamplerMapping
//      &other)
extern "C" Q_DECL_EXPORT
QShader::SeparateToCombinedImageSamplerMapping *ritual_ZN7QShader37SeparateToCombinedImageSamplerMappingC1ERKS0_(
    const QShader::SeparateToCombinedImageSamplerMapping *other) {
  return new QShader::SeparateToCombinedImageSamplerMapping(*other);
}

//  reads the data member QByteArray
//      QShader::SeparateToCombinedImageSamplerMapping::combinedSamplerName
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_7QShader37SeparateToCombinedImageSamplerMapping19combinedSamplerName(
    QShader::SeparateToCombinedImageSamplerMapping *self) {
  return &self->combinedSamplerName;
}

//  writes the data member QByteArray
//      QShader::SeparateToCombinedImageSamplerMapping::combinedSamplerName
extern "C" Q_DECL_EXPORT
void ritual_set_7QShader37SeparateToCombinedImageSamplerMapping19combinedSamplerName(
    QShader::SeparateToCombinedImageSamplerMapping *self,
    const QByteArray *value) {
  self->combinedSamplerName = *value;
}

//  reads the data member int
//      QShader::SeparateToCombinedImageSamplerMapping::textureBinding
extern "C" Q_DECL_EXPORT
int ritual_get_7QShader37SeparateToCombinedImageSamplerMapping14textureBinding(
    QShader::SeparateToCombinedImageSamplerMapping *self) {
  return self->textureBinding;
}

//  writes the data member int
//      QShader::SeparateToCombinedImageSamplerMapping::textureBinding
extern "C" Q_DECL_EXPORT
void ritual_set_7QShader37SeparateToCombinedImageSamplerMapping14textureBinding(
    QShader::SeparateToCombinedImageSamplerMapping *self,
    int value) {
  self->textureBinding = value;
}

//  reads the data member int
//      QShader::SeparateToCombinedImageSamplerMapping::samplerBinding
extern "C" Q_DECL_EXPORT
int ritual_get_7QShader37SeparateToCombinedImageSamplerMapping14samplerBinding(
    QShader::SeparateToCombinedImageSamplerMapping *self) {
  return self->samplerBinding;
}

//  writes the data member int
//      QShader::SeparateToCombinedImageSamplerMapping::samplerBinding
extern "C" Q_DECL_EXPORT
void ritual_set_7QShader37SeparateToCombinedImageSamplerMapping14samplerBinding(
    QShader::SeparateToCombinedImageSamplerMapping *self,
    int value) {
  self->samplerBinding = value;
}
