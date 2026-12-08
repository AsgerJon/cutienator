//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershadercache_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendershadercache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QSSGUserShaderAugmentation::hasUserAugmentation() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK26QSSGUserShaderAugmentation19hasUserAugmentationEv(
    const QSSGUserShaderAugmentation *self) {
  return self->hasUserAugmentation();
}

//  bool QSSGUserShaderAugmentation::hasPropertyUniforms() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK26QSSGUserShaderAugmentation19hasPropertyUniformsEv(
    const QSSGUserShaderAugmentation *self) {
  return self->hasPropertyUniforms();
}

//  QSSGUserShaderAugmentation::~QSSGUserShaderAugmentation()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QSSGUserShaderAugmentationD1Ev(
    QSSGUserShaderAugmentation *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>
#include <QtCore/qbytearrayview.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#include <QtQuick3DUtils/private/qssgrenderbasetypes_p.h>
#include <QtCore/qlist.h>

//  QSSGUserShaderAugmentation::QSSGUserShaderAugmentation()
extern "C" Q_DECL_EXPORT
QSSGUserShaderAugmentation *ritual_ZN26QSSGUserShaderAugmentationC1Ev() {
  return new QSSGUserShaderAugmentation();
}

//  QSSGUserShaderAugmentation::QSSGUserShaderAugmentation(const
//      QSSGUserShaderAugmentation &other)
extern "C" Q_DECL_EXPORT
QSSGUserShaderAugmentation *ritual_ZN26QSSGUserShaderAugmentationC1ERKS_(
    const QSSGUserShaderAugmentation *other) {
  return new QSSGUserShaderAugmentation(*other);
}

//  reads the data member QByteArray QSSGUserShaderAugmentation::preamble
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_26QSSGUserShaderAugmentation8preamble(
    QSSGUserShaderAugmentation *self) {
  return &self->preamble;
}

//  writes the data member QByteArray QSSGUserShaderAugmentation::preamble
extern "C" Q_DECL_EXPORT
void ritual_set_26QSSGUserShaderAugmentation8preamble(
    QSSGUserShaderAugmentation *self,
    const QByteArray *value) {
  self->preamble = *value;
}

//  reads the data member QByteArray QSSGUserShaderAugmentation::body
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_26QSSGUserShaderAugmentation4body(
    QSSGUserShaderAugmentation *self) {
  return &self->body;
}

//  writes the data member QByteArray QSSGUserShaderAugmentation::body
extern "C" Q_DECL_EXPORT
void ritual_set_26QSSGUserShaderAugmentation4body(
    QSSGUserShaderAugmentation *self,
    const QByteArray *value) {
  self->body = *value;
}

//  reads the data member bool QSSGUserShaderAugmentation::needsBaseColor
extern "C" Q_DECL_EXPORT
bool ritual_get_26QSSGUserShaderAugmentation14needsBaseColor(
    QSSGUserShaderAugmentation *self) {
  return self->needsBaseColor;
}

//  writes the data member bool QSSGUserShaderAugmentation::needsBaseColor
extern "C" Q_DECL_EXPORT
void ritual_set_26QSSGUserShaderAugmentation14needsBaseColor(
    QSSGUserShaderAugmentation *self,
    bool value) {
  self->needsBaseColor = value;
}

//  reads the data member bool QSSGUserShaderAugmentation::needsRoughness
extern "C" Q_DECL_EXPORT
bool ritual_get_26QSSGUserShaderAugmentation14needsRoughness(
    QSSGUserShaderAugmentation *self) {
  return self->needsRoughness;
}

//  writes the data member bool QSSGUserShaderAugmentation::needsRoughness
extern "C" Q_DECL_EXPORT
void ritual_set_26QSSGUserShaderAugmentation14needsRoughness(
    QSSGUserShaderAugmentation *self,
    bool value) {
  self->needsRoughness = value;
}

//  reads the data member bool QSSGUserShaderAugmentation::needsMetalness
extern "C" Q_DECL_EXPORT
bool ritual_get_26QSSGUserShaderAugmentation14needsMetalness(
    QSSGUserShaderAugmentation *self) {
  return self->needsMetalness;
}

//  writes the data member bool QSSGUserShaderAugmentation::needsMetalness
extern "C" Q_DECL_EXPORT
void ritual_set_26QSSGUserShaderAugmentation14needsMetalness(
    QSSGUserShaderAugmentation *self,
    bool value) {
  self->needsMetalness = value;
}

//  reads the data member bool QSSGUserShaderAugmentation::needsDiffuseLight
extern "C" Q_DECL_EXPORT
bool ritual_get_26QSSGUserShaderAugmentation17needsDiffuseLight(
    QSSGUserShaderAugmentation *self) {
  return self->needsDiffuseLight;
}

//  writes the data member bool QSSGUserShaderAugmentation::needsDiffuseLight
extern "C" Q_DECL_EXPORT
void ritual_set_26QSSGUserShaderAugmentation17needsDiffuseLight(
    QSSGUserShaderAugmentation *self,
    bool value) {
  self->needsDiffuseLight = value;
}

//  reads the data member bool QSSGUserShaderAugmentation::needsSpecularLight
extern "C" Q_DECL_EXPORT
bool ritual_get_26QSSGUserShaderAugmentation18needsSpecularLight(
    QSSGUserShaderAugmentation *self) {
  return self->needsSpecularLight;
}

//  writes the data member bool
//      QSSGUserShaderAugmentation::needsSpecularLight
extern "C" Q_DECL_EXPORT
void ritual_set_26QSSGUserShaderAugmentation18needsSpecularLight(
    QSSGUserShaderAugmentation *self,
    bool value) {
  self->needsSpecularLight = value;
}

//  reads the data member bool QSSGUserShaderAugmentation::needsEmissiveLight
extern "C" Q_DECL_EXPORT
bool ritual_get_26QSSGUserShaderAugmentation18needsEmissiveLight(
    QSSGUserShaderAugmentation *self) {
  return self->needsEmissiveLight;
}

//  writes the data member bool
//      QSSGUserShaderAugmentation::needsEmissiveLight
extern "C" Q_DECL_EXPORT
void ritual_set_26QSSGUserShaderAugmentation18needsEmissiveLight(
    QSSGUserShaderAugmentation *self,
    bool value) {
  self->needsEmissiveLight = value;
}

//  reads the data member bool QSSGUserShaderAugmentation::needsWorldNormal
extern "C" Q_DECL_EXPORT
bool ritual_get_26QSSGUserShaderAugmentation16needsWorldNormal(
    QSSGUserShaderAugmentation *self) {
  return self->needsWorldNormal;
}

//  writes the data member bool QSSGUserShaderAugmentation::needsWorldNormal
extern "C" Q_DECL_EXPORT
void ritual_set_26QSSGUserShaderAugmentation16needsWorldNormal(
    QSSGUserShaderAugmentation *self,
    bool value) {
  self->needsWorldNormal = value;
}

//  reads the data member bool QSSGUserShaderAugmentation::needsWorldTangent
extern "C" Q_DECL_EXPORT
bool ritual_get_26QSSGUserShaderAugmentation17needsWorldTangent(
    QSSGUserShaderAugmentation *self) {
  return self->needsWorldTangent;
}

//  writes the data member bool QSSGUserShaderAugmentation::needsWorldTangent
extern "C" Q_DECL_EXPORT
void ritual_set_26QSSGUserShaderAugmentation17needsWorldTangent(
    QSSGUserShaderAugmentation *self,
    bool value) {
  self->needsWorldTangent = value;
}

//  reads the data member bool QSSGUserShaderAugmentation::needsWorldBinormal
extern "C" Q_DECL_EXPORT
bool ritual_get_26QSSGUserShaderAugmentation18needsWorldBinormal(
    QSSGUserShaderAugmentation *self) {
  return self->needsWorldBinormal;
}

//  writes the data member bool
//      QSSGUserShaderAugmentation::needsWorldBinormal
extern "C" Q_DECL_EXPORT
void ritual_set_26QSSGUserShaderAugmentation18needsWorldBinormal(
    QSSGUserShaderAugmentation *self,
    bool value) {
  self->needsWorldBinormal = value;
}

//  reads the data member bool QSSGUserShaderAugmentation::needsF0
extern "C" Q_DECL_EXPORT
bool ritual_get_26QSSGUserShaderAugmentation7needsF0(
    QSSGUserShaderAugmentation *self) {
  return self->needsF0;
}

//  writes the data member bool QSSGUserShaderAugmentation::needsF0
extern "C" Q_DECL_EXPORT
void ritual_set_26QSSGUserShaderAugmentation7needsF0(
    QSSGUserShaderAugmentation *self,
    bool value) {
  self->needsF0 = value;
}

//  reads the data member bool QSSGUserShaderAugmentation::needsF90
extern "C" Q_DECL_EXPORT
bool ritual_get_26QSSGUserShaderAugmentation8needsF90(
    QSSGUserShaderAugmentation *self) {
  return self->needsF90;
}

//  writes the data member bool QSSGUserShaderAugmentation::needsF90
extern "C" Q_DECL_EXPORT
void ritual_set_26QSSGUserShaderAugmentation8needsF90(
    QSSGUserShaderAugmentation *self,
    bool value) {
  self->needsF90 = value;
}

//  reads the data member QSSGUserShaderFragmentOutputs
//      QSSGUserShaderAugmentation::outputs
extern "C" Q_DECL_EXPORT
QList<QByteArrayView> *ritual_get_26QSSGUserShaderAugmentation7outputs(
    QSSGUserShaderAugmentation *self) {
  return &self->outputs;
}

//  writes the data member QSSGUserShaderFragmentOutputs
//      QSSGUserShaderAugmentation::outputs
extern "C" Q_DECL_EXPORT
void ritual_set_26QSSGUserShaderAugmentation7outputs(
    QSSGUserShaderAugmentation *self,
    const QList<QByteArrayView> *value) {
  self->outputs = *value;
}

//  reads the data member PropertyUniformsList
//      QSSGUserShaderAugmentation::propertyUniforms
extern "C" Q_DECL_EXPORT
QList<QSSGBaseTypeProperty> *ritual_get_26QSSGUserShaderAugmentation16propertyUniforms(
    QSSGUserShaderAugmentation *self) {
  return &self->propertyUniforms;
}

//  writes the data member PropertyUniformsList
//      QSSGUserShaderAugmentation::propertyUniforms
extern "C" Q_DECL_EXPORT
void ritual_set_26QSSGUserShaderAugmentation16propertyUniforms(
    QSSGUserShaderAugmentation *self,
    const QList<QSSGBaseTypeProperty> *value) {
  self->propertyUniforms = *value;
}

//  reads the data member QSSGShaderDefineList
//      QSSGUserShaderAugmentation::defines
extern "C" Q_DECL_EXPORT
QList<QSSGShaderDefine> *ritual_get_26QSSGUserShaderAugmentation7defines(
    QSSGUserShaderAugmentation *self) {
  return &self->defines;
}

//  writes the data member QSSGShaderDefineList
//      QSSGUserShaderAugmentation::defines
extern "C" Q_DECL_EXPORT
void ritual_set_26QSSGUserShaderAugmentation7defines(
    QSSGUserShaderAugmentation *self,
    const QList<QSSGShaderDefine> *value) {
  self->defines = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGUserShaderAugmentation, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGUserShaderAugmentation() {
  return new QMetaType(QMetaType::fromType<QSSGUserShaderAugmentation>());
}
