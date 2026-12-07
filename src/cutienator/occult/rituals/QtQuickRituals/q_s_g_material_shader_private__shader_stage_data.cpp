//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgmaterialshader_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgmaterialshader_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qshader.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSGMaterialShaderPrivate::ShaderStageData::ShaderStageData()
extern "C" Q_DECL_EXPORT
QSGMaterialShaderPrivate::ShaderStageData *ritual_ZN24QSGMaterialShaderPrivate15ShaderStageDataC1Ev() {
  return new QSGMaterialShaderPrivate::ShaderStageData();
}

//  QSGMaterialShaderPrivate::ShaderStageData::ShaderStageData(const QShader
//      &shader)
extern "C" Q_DECL_EXPORT
QSGMaterialShaderPrivate::ShaderStageData *ritual_ZN24QSGMaterialShaderPrivate15ShaderStageDataC1ERK7QShader(
    const QShader *shader) {
  return new QSGMaterialShaderPrivate::ShaderStageData(*shader);
}

//  QSGMaterialShaderPrivate::ShaderStageData::~ShaderStageData()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QSGMaterialShaderPrivate15ShaderStageDataD1Ev(
    QSGMaterialShaderPrivate::ShaderStageData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QSGMaterialShaderPrivate::ShaderStageData::ShaderStageData(const
//      QSGMaterialShaderPrivate::ShaderStageData &other)
extern "C" Q_DECL_EXPORT
QSGMaterialShaderPrivate::ShaderStageData *ritual_ZN24QSGMaterialShaderPrivate15ShaderStageDataC1ERKS0_(
    const QSGMaterialShaderPrivate::ShaderStageData *other) {
  return new QSGMaterialShaderPrivate::ShaderStageData(*other);
}

//  reads the data member QShader
//      QSGMaterialShaderPrivate::ShaderStageData::shader
extern "C" Q_DECL_EXPORT
QShader *ritual_get_24QSGMaterialShaderPrivate15ShaderStageData6shader(
    QSGMaterialShaderPrivate::ShaderStageData *self) {
  return &self->shader;
}

//  writes the data member QShader
//      QSGMaterialShaderPrivate::ShaderStageData::shader
extern "C" Q_DECL_EXPORT
void ritual_set_24QSGMaterialShaderPrivate15ShaderStageData6shader(
    QSGMaterialShaderPrivate::ShaderStageData *self,
    const QShader *value) {
  self->shader = *value;
}

//  reads the data member QShader::Variant
//      QSGMaterialShaderPrivate::ShaderStageData::shaderVariant
extern "C" Q_DECL_EXPORT
QShader::Variant ritual_get_24QSGMaterialShaderPrivate15ShaderStageData13shaderVariant(
    QSGMaterialShaderPrivate::ShaderStageData *self) {
  return self->shaderVariant;
}

//  writes the data member QShader::Variant
//      QSGMaterialShaderPrivate::ShaderStageData::shaderVariant
extern "C" Q_DECL_EXPORT
void ritual_set_24QSGMaterialShaderPrivate15ShaderStageData13shaderVariant(
    QSGMaterialShaderPrivate::ShaderStageData *self,
    QShader::Variant value) {
  self->shaderVariant = value;
}

//  reads the data member QList<int>
//      QSGMaterialShaderPrivate::ShaderStageData::vertexInputLocations
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_24QSGMaterialShaderPrivate15ShaderStageData20vertexInputLocations(
    QSGMaterialShaderPrivate::ShaderStageData *self) {
  return &self->vertexInputLocations;
}

//  writes the data member QList<int>
//      QSGMaterialShaderPrivate::ShaderStageData::vertexInputLocations
extern "C" Q_DECL_EXPORT
void ritual_set_24QSGMaterialShaderPrivate15ShaderStageData20vertexInputLocations(
    QSGMaterialShaderPrivate::ShaderStageData *self,
    const QList<int> *value) {
  self->vertexInputLocations = *value;
}

//  reads the data member int
//      QSGMaterialShaderPrivate::ShaderStageData::qt_order_attrib_location
extern "C" Q_DECL_EXPORT
int ritual_get_24QSGMaterialShaderPrivate15ShaderStageData24qt_order_attrib_location(
    QSGMaterialShaderPrivate::ShaderStageData *self) {
  return self->qt_order_attrib_location;
}

//  writes the data member int
//      QSGMaterialShaderPrivate::ShaderStageData::qt_order_attrib_location
extern "C" Q_DECL_EXPORT
void ritual_set_24QSGMaterialShaderPrivate15ShaderStageData24qt_order_attrib_location(
    QSGMaterialShaderPrivate::ShaderStageData *self,
    int value) {
  self->qt_order_attrib_location = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGMaterialShaderPrivate::ShaderStageData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGMaterialShaderPrivate_ShaderStageData() {
  return new QMetaType(QMetaType::fromType<QSGMaterialShaderPrivate::ShaderStageData>());
}
