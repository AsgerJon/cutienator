//  Written by dev_tooling.RitualGenerator from the records of
//  QtShaderTools/6.12.0/QtShaderTools/private/qspirvshader_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtShaderTools/QtShaderTools>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtShaderTools/private/qspirvshader_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSpirvShader::SeparateToCombinedImageSamplerMapping::~SeparateToCombinedI
//      mageSamplerMapping()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSpirvShader37SeparateToCombinedImageSamplerMappingD1Ev(
    QSpirvShader::SeparateToCombinedImageSamplerMapping *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>

//  QSpirvShader::SeparateToCombinedImageSamplerMapping::SeparateToCombinedIm
//      ageSamplerMapping()
extern "C" Q_DECL_EXPORT
QSpirvShader::SeparateToCombinedImageSamplerMapping *ritual_ZN12QSpirvShader37SeparateToCombinedImageSamplerMappingC1Ev() {
  return new QSpirvShader::SeparateToCombinedImageSamplerMapping();
}

//  QSpirvShader::SeparateToCombinedImageSamplerMapping::SeparateToCombinedIm
//      ageSamplerMapping(const
//      QSpirvShader::SeparateToCombinedImageSamplerMapping &other)
extern "C" Q_DECL_EXPORT
QSpirvShader::SeparateToCombinedImageSamplerMapping *ritual_ZN12QSpirvShader37SeparateToCombinedImageSamplerMappingC1ERKS0_(
    const QSpirvShader::SeparateToCombinedImageSamplerMapping *other) {
  return new QSpirvShader::SeparateToCombinedImageSamplerMapping(*other);
}

//  reads the data member QByteArray
//      QSpirvShader::SeparateToCombinedImageSamplerMapping::textureName
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_12QSpirvShader37SeparateToCombinedImageSamplerMapping11textureName(
    QSpirvShader::SeparateToCombinedImageSamplerMapping *self) {
  return &self->textureName;
}

//  writes the data member QByteArray
//      QSpirvShader::SeparateToCombinedImageSamplerMapping::textureName
extern "C" Q_DECL_EXPORT
void ritual_set_12QSpirvShader37SeparateToCombinedImageSamplerMapping11textureName(
    QSpirvShader::SeparateToCombinedImageSamplerMapping *self,
    const QByteArray *value) {
  self->textureName = *value;
}

//  reads the data member QByteArray
//      QSpirvShader::SeparateToCombinedImageSamplerMapping::samplerName
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_12QSpirvShader37SeparateToCombinedImageSamplerMapping11samplerName(
    QSpirvShader::SeparateToCombinedImageSamplerMapping *self) {
  return &self->samplerName;
}

//  writes the data member QByteArray
//      QSpirvShader::SeparateToCombinedImageSamplerMapping::samplerName
extern "C" Q_DECL_EXPORT
void ritual_set_12QSpirvShader37SeparateToCombinedImageSamplerMapping11samplerName(
    QSpirvShader::SeparateToCombinedImageSamplerMapping *self,
    const QByteArray *value) {
  self->samplerName = *value;
}

//  reads the data member QByteArray
//      QSpirvShader::SeparateToCombinedImageSamplerMapping::combinedSamplerN
//      ame
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_12QSpirvShader37SeparateToCombinedImageSamplerMapping19combinedSamplerName(
    QSpirvShader::SeparateToCombinedImageSamplerMapping *self) {
  return &self->combinedSamplerName;
}

//  writes the data member QByteArray
//      QSpirvShader::SeparateToCombinedImageSamplerMapping::combinedSamplerN
//      ame
extern "C" Q_DECL_EXPORT
void ritual_set_12QSpirvShader37SeparateToCombinedImageSamplerMapping19combinedSamplerName(
    QSpirvShader::SeparateToCombinedImageSamplerMapping *self,
    const QByteArray *value) {
  self->combinedSamplerName = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSpirvShader::SeparateToCombinedImageSamplerMapping, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSpirvShader_SeparateToCombinedImageSamplerMapping() {
  return new QMetaType(QMetaType::fromType<QSpirvShader::SeparateToCombinedImageSamplerMapping>());
}
