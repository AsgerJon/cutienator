//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderparticles_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderparticles_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRenderParticles::QSSGRenderParticles()
extern "C" Q_DECL_EXPORT
QSSGRenderParticles *ritual_ZN19QSSGRenderParticlesC1Ev() {
  return new QSSGRenderParticles();
}

//  QSSGRenderParticles::~QSSGRenderParticles()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRenderParticlesD1Ev(QSSGRenderParticles *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QSSGParticleBuffer
//      QSSGRenderParticles::m_particleBuffer
extern "C" Q_DECL_EXPORT
QSSGParticleBuffer *ritual_get_19QSSGRenderParticles16m_particleBuffer(
    QSSGRenderParticles *self) {
  return &self->m_particleBuffer;
}

//  writes the data member QSSGParticleBuffer
//      QSSGRenderParticles::m_particleBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRenderParticles16m_particleBuffer(
    QSSGRenderParticles *self,
    const QSSGParticleBuffer *value) {
  self->m_particleBuffer = *value;
}

//  reads the data member QSSGRenderParticles::BlendMode
//      QSSGRenderParticles::m_blendMode
extern "C" Q_DECL_EXPORT
QSSGRenderParticles::BlendMode ritual_get_19QSSGRenderParticles11m_blendMode(
    QSSGRenderParticles *self) {
  return self->m_blendMode;
}

//  writes the data member QSSGRenderParticles::BlendMode
//      QSSGRenderParticles::m_blendMode
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRenderParticles11m_blendMode(
    QSSGRenderParticles *self,
    QSSGRenderParticles::BlendMode value) {
  self->m_blendMode = value;
}

//  reads the data member QSSGRenderImage * QSSGRenderParticles::m_sprite
extern "C" Q_DECL_EXPORT
QSSGRenderImage *ritual_get_19QSSGRenderParticles8m_sprite(
    QSSGRenderParticles *self) {
  return self->m_sprite;
}

//  writes the data member QSSGRenderImage * QSSGRenderParticles::m_sprite
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRenderParticles8m_sprite(
    QSSGRenderParticles *self,
    QSSGRenderImage *value) {
  self->m_sprite = value;
}

//  reads the data member int QSSGRenderParticles::m_spriteImageCount
extern "C" Q_DECL_EXPORT
int ritual_get_19QSSGRenderParticles18m_spriteImageCount(
    QSSGRenderParticles *self) {
  return self->m_spriteImageCount;
}

//  writes the data member int QSSGRenderParticles::m_spriteImageCount
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRenderParticles18m_spriteImageCount(
    QSSGRenderParticles *self,
    int value) {
  self->m_spriteImageCount = value;
}

//  reads the data member float QSSGRenderParticles::m_depthBiasSq
extern "C" Q_DECL_EXPORT
float ritual_get_19QSSGRenderParticles13m_depthBiasSq(
    QSSGRenderParticles *self) {
  return self->m_depthBiasSq;
}

//  writes the data member float QSSGRenderParticles::m_depthBiasSq
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRenderParticles13m_depthBiasSq(
    QSSGRenderParticles *self,
    float value) {
  self->m_depthBiasSq = value;
}

//  reads the data member float QSSGRenderParticles::m_sizeModifier
extern "C" Q_DECL_EXPORT
float ritual_get_19QSSGRenderParticles14m_sizeModifier(
    QSSGRenderParticles *self) {
  return self->m_sizeModifier;
}

//  writes the data member float QSSGRenderParticles::m_sizeModifier
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRenderParticles14m_sizeModifier(
    QSSGRenderParticles *self,
    float value) {
  self->m_sizeModifier = value;
}

//  reads the data member float QSSGRenderParticles::m_alphaFade
extern "C" Q_DECL_EXPORT
float ritual_get_19QSSGRenderParticles11m_alphaFade(
    QSSGRenderParticles *self) {
  return self->m_alphaFade;
}

//  writes the data member float QSSGRenderParticles::m_alphaFade
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRenderParticles11m_alphaFade(
    QSSGRenderParticles *self,
    float value) {
  self->m_alphaFade = value;
}

//  reads the data member float QSSGRenderParticles::m_texcoordScale
extern "C" Q_DECL_EXPORT
float ritual_get_19QSSGRenderParticles15m_texcoordScale(
    QSSGRenderParticles *self) {
  return self->m_texcoordScale;
}

//  writes the data member float QSSGRenderParticles::m_texcoordScale
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRenderParticles15m_texcoordScale(
    QSSGRenderParticles *self,
    float value) {
  self->m_texcoordScale = value;
}

//  reads the data member bool QSSGRenderParticles::m_blendImages
extern "C" Q_DECL_EXPORT
bool ritual_get_19QSSGRenderParticles13m_blendImages(
    QSSGRenderParticles *self) {
  return self->m_blendImages;
}

//  writes the data member bool QSSGRenderParticles::m_blendImages
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRenderParticles13m_blendImages(
    QSSGRenderParticles *self,
    bool value) {
  self->m_blendImages = value;
}

//  reads the data member bool QSSGRenderParticles::m_billboard
extern "C" Q_DECL_EXPORT
bool ritual_get_19QSSGRenderParticles11m_billboard(
    QSSGRenderParticles *self) {
  return self->m_billboard;
}

//  writes the data member bool QSSGRenderParticles::m_billboard
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRenderParticles11m_billboard(
    QSSGRenderParticles *self,
    bool value) {
  self->m_billboard = value;
}

//  reads the data member bool QSSGRenderParticles::m_hasTransparency
extern "C" Q_DECL_EXPORT
bool ritual_get_19QSSGRenderParticles17m_hasTransparency(
    QSSGRenderParticles *self) {
  return self->m_hasTransparency;
}

//  writes the data member bool QSSGRenderParticles::m_hasTransparency
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRenderParticles17m_hasTransparency(
    QSSGRenderParticles *self,
    bool value) {
  self->m_hasTransparency = value;
}

//  reads the data member bool QSSGRenderParticles::m_depthSorting
extern "C" Q_DECL_EXPORT
bool ritual_get_19QSSGRenderParticles14m_depthSorting(
    QSSGRenderParticles *self) {
  return self->m_depthSorting;
}

//  writes the data member bool QSSGRenderParticles::m_depthSorting
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRenderParticles14m_depthSorting(
    QSSGRenderParticles *self,
    bool value) {
  self->m_depthSorting = value;
}

//  reads the data member QSSGRenderImage * QSSGRenderParticles::m_colorTable
extern "C" Q_DECL_EXPORT
QSSGRenderImage *ritual_get_19QSSGRenderParticles12m_colorTable(
    QSSGRenderParticles *self) {
  return self->m_colorTable;
}

//  writes the data member QSSGRenderImage *
//      QSSGRenderParticles::m_colorTable
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRenderParticles12m_colorTable(
    QSSGRenderParticles *self,
    QSSGRenderImage *value) {
  self->m_colorTable = value;
}

//  reads the data member QSSGRenderParticles::FeatureLevel
//      QSSGRenderParticles::m_featureLevel
extern "C" Q_DECL_EXPORT
QSSGRenderParticles::FeatureLevel ritual_get_19QSSGRenderParticles14m_featureLevel(
    QSSGRenderParticles *self) {
  return self->m_featureLevel;
}

//  writes the data member QSSGRenderParticles::FeatureLevel
//      QSSGRenderParticles::m_featureLevel
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRenderParticles14m_featureLevel(
    QSSGRenderParticles *self,
    QSSGRenderParticles::FeatureLevel value) {
  self->m_featureLevel = value;
}

//  reads the data member bool QSSGRenderParticles::m_castsReflections
extern "C" Q_DECL_EXPORT
bool ritual_get_19QSSGRenderParticles18m_castsReflections(
    QSSGRenderParticles *self) {
  return self->m_castsReflections;
}

//  writes the data member bool QSSGRenderParticles::m_castsReflections
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRenderParticles18m_castsReflections(
    QSSGRenderParticles *self,
    bool value) {
  self->m_castsReflections = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderParticles, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderParticles() {
  return new QMetaType(QMetaType::fromType<QSSGRenderParticles>());
}
