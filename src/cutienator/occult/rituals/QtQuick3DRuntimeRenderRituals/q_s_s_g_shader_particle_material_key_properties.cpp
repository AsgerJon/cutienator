//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderparticleshaderke
//  ys_p.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderparticleshaderkeys_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGShaderParticleMaterialKeyProperties::QSSGShaderParticleMaterialKeyPro
//      perties()
extern "C" Q_DECL_EXPORT
QSSGShaderParticleMaterialKeyProperties *ritual_ZN39QSSGShaderParticleMaterialKeyPropertiesC1Ev() {
  return new QSSGShaderParticleMaterialKeyProperties();
}

//  void QSSGShaderParticleMaterialKeyProperties::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN39QSSGShaderParticleMaterialKeyProperties4initEv(
    QSSGShaderParticleMaterialKeyProperties *self) {
  self->init();
}

//  QSSGShaderParticleMaterialKeyProperties::~QSSGShaderParticleMaterialKeyPr
//      operties()
extern "C" Q_DECL_EXPORT
void ritual_ZN39QSSGShaderParticleMaterialKeyPropertiesD1Ev(
    QSSGShaderParticleMaterialKeyProperties *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick3DRuntimeRender/private/qssgrendershaderkeys_p.h>

//  QSSGShaderParticleMaterialKeyProperties::QSSGShaderParticleMaterialKeyPro
//      perties(const QSSGShaderParticleMaterialKeyProperties &other)
extern "C" Q_DECL_EXPORT
QSSGShaderParticleMaterialKeyProperties *ritual_ZN39QSSGShaderParticleMaterialKeyPropertiesC1ERKS_(
    const QSSGShaderParticleMaterialKeyProperties *other) {
  return new QSSGShaderParticleMaterialKeyProperties(*other);
}

//  reads the data member qsizetype
//      QSSGShaderParticleMaterialKeyProperties::m_stringBufferSizeHint
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_39QSSGShaderParticleMaterialKeyProperties22m_stringBufferSizeHint(
    QSSGShaderParticleMaterialKeyProperties *self) {
  return self->m_stringBufferSizeHint;
}

//  writes the data member qsizetype
//      QSSGShaderParticleMaterialKeyProperties::m_stringBufferSizeHint
extern "C" Q_DECL_EXPORT
void ritual_set_39QSSGShaderParticleMaterialKeyProperties22m_stringBufferSizeHint(
    QSSGShaderParticleMaterialKeyProperties *self,
    qsizetype value) {
  self->m_stringBufferSizeHint = value;
}

//  reads the data member QSSGShaderKeyBoolean
//      QSSGShaderParticleMaterialKeyProperties::m_isSpriteLinear
extern "C" Q_DECL_EXPORT
QSSGShaderKeyBoolean *ritual_get_39QSSGShaderParticleMaterialKeyProperties16m_isSpriteLinear(
    QSSGShaderParticleMaterialKeyProperties *self) {
  return &self->m_isSpriteLinear;
}

//  writes the data member QSSGShaderKeyBoolean
//      QSSGShaderParticleMaterialKeyProperties::m_isSpriteLinear
extern "C" Q_DECL_EXPORT
void ritual_set_39QSSGShaderParticleMaterialKeyProperties16m_isSpriteLinear(
    QSSGShaderParticleMaterialKeyProperties *self,
    const QSSGShaderKeyBoolean *value) {
  self->m_isSpriteLinear = *value;
}

//  reads the data member QSSGShaderKeyBoolean
//      QSSGShaderParticleMaterialKeyProperties::m_isColorTableLinear
extern "C" Q_DECL_EXPORT
QSSGShaderKeyBoolean *ritual_get_39QSSGShaderParticleMaterialKeyProperties20m_isColorTableLinear(
    QSSGShaderParticleMaterialKeyProperties *self) {
  return &self->m_isColorTableLinear;
}

//  writes the data member QSSGShaderKeyBoolean
//      QSSGShaderParticleMaterialKeyProperties::m_isColorTableLinear
extern "C" Q_DECL_EXPORT
void ritual_set_39QSSGShaderParticleMaterialKeyProperties20m_isColorTableLinear(
    QSSGShaderParticleMaterialKeyProperties *self,
    const QSSGShaderKeyBoolean *value) {
  self->m_isColorTableLinear = *value;
}

//  reads the data member QSSGShaderKeyBoolean
//      QSSGShaderParticleMaterialKeyProperties::m_hasLighting
extern "C" Q_DECL_EXPORT
QSSGShaderKeyBoolean *ritual_get_39QSSGShaderParticleMaterialKeyProperties13m_hasLighting(
    QSSGShaderParticleMaterialKeyProperties *self) {
  return &self->m_hasLighting;
}

//  writes the data member QSSGShaderKeyBoolean
//      QSSGShaderParticleMaterialKeyProperties::m_hasLighting
extern "C" Q_DECL_EXPORT
void ritual_set_39QSSGShaderParticleMaterialKeyProperties13m_hasLighting(
    QSSGShaderParticleMaterialKeyProperties *self,
    const QSSGShaderKeyBoolean *value) {
  self->m_hasLighting = *value;
}

//  reads the data member QSSGShaderKeyBoolean
//      QSSGShaderParticleMaterialKeyProperties::m_isLineParticle
extern "C" Q_DECL_EXPORT
QSSGShaderKeyBoolean *ritual_get_39QSSGShaderParticleMaterialKeyProperties16m_isLineParticle(
    QSSGShaderParticleMaterialKeyProperties *self) {
  return &self->m_isLineParticle;
}

//  writes the data member QSSGShaderKeyBoolean
//      QSSGShaderParticleMaterialKeyProperties::m_isLineParticle
extern "C" Q_DECL_EXPORT
void ritual_set_39QSSGShaderParticleMaterialKeyProperties16m_isLineParticle(
    QSSGShaderParticleMaterialKeyProperties *self,
    const QSSGShaderKeyBoolean *value) {
  self->m_isLineParticle = *value;
}

//  reads the data member QSSGShaderKeyBoolean
//      QSSGShaderParticleMaterialKeyProperties::m_isMapped
extern "C" Q_DECL_EXPORT
QSSGShaderKeyBoolean *ritual_get_39QSSGShaderParticleMaterialKeyProperties10m_isMapped(
    QSSGShaderParticleMaterialKeyProperties *self) {
  return &self->m_isMapped;
}

//  writes the data member QSSGShaderKeyBoolean
//      QSSGShaderParticleMaterialKeyProperties::m_isMapped
extern "C" Q_DECL_EXPORT
void ritual_set_39QSSGShaderParticleMaterialKeyProperties10m_isMapped(
    QSSGShaderParticleMaterialKeyProperties *self,
    const QSSGShaderKeyBoolean *value) {
  self->m_isMapped = *value;
}

//  reads the data member QSSGShaderKeyBoolean
//      QSSGShaderParticleMaterialKeyProperties::m_isAnimated
extern "C" Q_DECL_EXPORT
QSSGShaderKeyBoolean *ritual_get_39QSSGShaderParticleMaterialKeyProperties12m_isAnimated(
    QSSGShaderParticleMaterialKeyProperties *self) {
  return &self->m_isAnimated;
}

//  writes the data member QSSGShaderKeyBoolean
//      QSSGShaderParticleMaterialKeyProperties::m_isAnimated
extern "C" Q_DECL_EXPORT
void ritual_set_39QSSGShaderParticleMaterialKeyProperties12m_isAnimated(
    QSSGShaderParticleMaterialKeyProperties *self,
    const QSSGShaderKeyBoolean *value) {
  self->m_isAnimated = *value;
}

//  reads the data member QSSGShaderKeyBoolean
//      QSSGShaderParticleMaterialKeyProperties::m_oitMSAA
extern "C" Q_DECL_EXPORT
QSSGShaderKeyBoolean *ritual_get_39QSSGShaderParticleMaterialKeyProperties9m_oitMSAA(
    QSSGShaderParticleMaterialKeyProperties *self) {
  return &self->m_oitMSAA;
}

//  writes the data member QSSGShaderKeyBoolean
//      QSSGShaderParticleMaterialKeyProperties::m_oitMSAA
extern "C" Q_DECL_EXPORT
void ritual_set_39QSSGShaderParticleMaterialKeyProperties9m_oitMSAA(
    QSSGShaderParticleMaterialKeyProperties *self,
    const QSSGShaderKeyBoolean *value) {
  self->m_oitMSAA = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGShaderParticleMaterialKeyProperties, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGShaderParticleMaterialKeyProperties() {
  return new QMetaType(QMetaType::fromType<QSSGShaderParticleMaterialKeyProperties>());
}
