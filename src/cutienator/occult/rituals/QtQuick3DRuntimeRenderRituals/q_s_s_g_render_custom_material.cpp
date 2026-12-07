//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendercustommaterial_p
//  .h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendercustommaterial_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRenderCustomMaterial::QSSGRenderCustomMaterial()
extern "C" Q_DECL_EXPORT
QSSGRenderCustomMaterial *ritual_ZN24QSSGRenderCustomMaterialC1Ev() {
  return new QSSGRenderCustomMaterial();
}

//  QSSGRenderCustomMaterial::~QSSGRenderCustomMaterial()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QSSGRenderCustomMaterialD1Ev(
    QSSGRenderCustomMaterial *self) {
  delete self;
}

//  void QSSGRenderCustomMaterial::markDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QSSGRenderCustomMaterial9markDirtyEv(
    QSSGRenderCustomMaterial *self) {
  self->markDirty();
}

//  void QSSGRenderCustomMaterial::clearDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QSSGRenderCustomMaterial10clearDirtyEv(
    QSSGRenderCustomMaterial *self) {
  self->clearDirty();
}

//  void QSSGRenderCustomMaterial::setAlwaysDirty(bool v)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QSSGRenderCustomMaterial14setAlwaysDirtyEb(
    QSSGRenderCustomMaterial *self,
    bool v) {
  self->setAlwaysDirty(v);
}

//  bool QSSGRenderCustomMaterial::isDirty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK24QSSGRenderCustomMaterial7isDirtyEv(
    const QSSGRenderCustomMaterial *self) {
  return self->isDirty();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  reads the data member CustomShaderPresence
//      QSSGRenderCustomMaterial::m_customShaderPresence
extern "C" Q_DECL_EXPORT
int ritual_get_24QSSGRenderCustomMaterial22m_customShaderPresence(
    QSSGRenderCustomMaterial *self) {
  return static_cast<int>(self->m_customShaderPresence.toInt());
}

//  writes the data member CustomShaderPresence
//      QSSGRenderCustomMaterial::m_customShaderPresence
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderCustomMaterial22m_customShaderPresence(
    QSSGRenderCustomMaterial *self,
    int value) {
  self->m_customShaderPresence = QFlags<QSSGRenderCustomMaterial::CustomShaderPresenceFlag>::fromInt(value);
}

//  reads the data member TexturePropertyList
//      QSSGRenderCustomMaterial::m_textureProperties
extern "C" Q_DECL_EXPORT
QList<QSSGRenderCustomMaterial::TextureProperty> *ritual_get_24QSSGRenderCustomMaterial19m_textureProperties(
    QSSGRenderCustomMaterial *self) {
  return &self->m_textureProperties;
}

//  writes the data member TexturePropertyList
//      QSSGRenderCustomMaterial::m_textureProperties
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderCustomMaterial19m_textureProperties(
    QSSGRenderCustomMaterial *self,
    const QList<QSSGRenderCustomMaterial::TextureProperty> *value) {
  self->m_textureProperties = *value;
}

//  reads the data member PropertyList QSSGRenderCustomMaterial::m_properties
extern "C" Q_DECL_EXPORT
QList<QSSGRenderCustomMaterial::Property> *ritual_get_24QSSGRenderCustomMaterial12m_properties(
    QSSGRenderCustomMaterial *self) {
  return &self->m_properties;
}

//  writes the data member PropertyList
//      QSSGRenderCustomMaterial::m_properties
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderCustomMaterial12m_properties(
    QSSGRenderCustomMaterial *self,
    const QList<QSSGRenderCustomMaterial::Property> *value) {
  self->m_properties = *value;
}

//  reads the data member QSSGRenderImage *
//      QSSGRenderCustomMaterial::m_iblProbe
extern "C" Q_DECL_EXPORT
QSSGRenderImage *ritual_get_24QSSGRenderCustomMaterial10m_iblProbe(
    QSSGRenderCustomMaterial *self) {
  return self->m_iblProbe;
}

//  writes the data member QSSGRenderImage *
//      QSSGRenderCustomMaterial::m_iblProbe
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderCustomMaterial10m_iblProbe(
    QSSGRenderCustomMaterial *self,
    QSSGRenderImage *value) {
  self->m_iblProbe = value;
}

//  reads the data member QSSGRenderImage *
//      QSSGRenderCustomMaterial::m_emissiveMap
extern "C" Q_DECL_EXPORT
QSSGRenderImage *ritual_get_24QSSGRenderCustomMaterial13m_emissiveMap(
    QSSGRenderCustomMaterial *self) {
  return self->m_emissiveMap;
}

//  writes the data member QSSGRenderImage *
//      QSSGRenderCustomMaterial::m_emissiveMap
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderCustomMaterial13m_emissiveMap(
    QSSGRenderCustomMaterial *self,
    QSSGRenderImage *value) {
  self->m_emissiveMap = value;
}

//  reads the data member QSSGCullFaceMode
//      QSSGRenderCustomMaterial::m_cullMode
extern "C" Q_DECL_EXPORT
QSSGCullFaceMode ritual_get_24QSSGRenderCustomMaterial10m_cullMode(
    QSSGRenderCustomMaterial *self) {
  return self->m_cullMode;
}

//  writes the data member QSSGCullFaceMode
//      QSSGRenderCustomMaterial::m_cullMode
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderCustomMaterial10m_cullMode(
    QSSGRenderCustomMaterial *self,
    QSSGCullFaceMode value) {
  self->m_cullMode = value;
}

//  reads the data member QSSGDepthDrawMode
//      QSSGRenderCustomMaterial::m_depthDrawMode
extern "C" Q_DECL_EXPORT
QSSGDepthDrawMode ritual_get_24QSSGRenderCustomMaterial15m_depthDrawMode(
    QSSGRenderCustomMaterial *self) {
  return self->m_depthDrawMode;
}

//  writes the data member QSSGDepthDrawMode
//      QSSGRenderCustomMaterial::m_depthDrawMode
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderCustomMaterial15m_depthDrawMode(
    QSSGRenderCustomMaterial *self,
    QSSGDepthDrawMode value) {
  self->m_depthDrawMode = value;
}

//  reads the data member RenderFlags QSSGRenderCustomMaterial::m_renderFlags
extern "C" Q_DECL_EXPORT
int ritual_get_24QSSGRenderCustomMaterial13m_renderFlags(
    QSSGRenderCustomMaterial *self) {
  return static_cast<int>(self->m_renderFlags.toInt());
}

//  writes the data member RenderFlags
//      QSSGRenderCustomMaterial::m_renderFlags
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderCustomMaterial13m_renderFlags(
    QSSGRenderCustomMaterial *self,
    int value) {
  self->m_renderFlags = QFlags<QSSGRenderCustomMaterial::RenderFlag>::fromInt(value);
}

//  reads the data member QRhiGraphicsPipeline::BlendFactor
//      QSSGRenderCustomMaterial::m_srcBlend
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::BlendFactor ritual_get_24QSSGRenderCustomMaterial10m_srcBlend(
    QSSGRenderCustomMaterial *self) {
  return self->m_srcBlend;
}

//  writes the data member QRhiGraphicsPipeline::BlendFactor
//      QSSGRenderCustomMaterial::m_srcBlend
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderCustomMaterial10m_srcBlend(
    QSSGRenderCustomMaterial *self,
    QRhiGraphicsPipeline::BlendFactor value) {
  self->m_srcBlend = value;
}

//  reads the data member QRhiGraphicsPipeline::BlendFactor
//      QSSGRenderCustomMaterial::m_dstBlend
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::BlendFactor ritual_get_24QSSGRenderCustomMaterial10m_dstBlend(
    QSSGRenderCustomMaterial *self) {
  return self->m_dstBlend;
}

//  writes the data member QRhiGraphicsPipeline::BlendFactor
//      QSSGRenderCustomMaterial::m_dstBlend
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderCustomMaterial10m_dstBlend(
    QSSGRenderCustomMaterial *self,
    QRhiGraphicsPipeline::BlendFactor value) {
  self->m_dstBlend = value;
}

//  reads the data member QRhiGraphicsPipeline::BlendFactor
//      QSSGRenderCustomMaterial::m_srcAlphaBlend
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::BlendFactor ritual_get_24QSSGRenderCustomMaterial15m_srcAlphaBlend(
    QSSGRenderCustomMaterial *self) {
  return self->m_srcAlphaBlend;
}

//  writes the data member QRhiGraphicsPipeline::BlendFactor
//      QSSGRenderCustomMaterial::m_srcAlphaBlend
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderCustomMaterial15m_srcAlphaBlend(
    QSSGRenderCustomMaterial *self,
    QRhiGraphicsPipeline::BlendFactor value) {
  self->m_srcAlphaBlend = value;
}

//  reads the data member QRhiGraphicsPipeline::BlendFactor
//      QSSGRenderCustomMaterial::m_dstAlphaBlend
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline::BlendFactor ritual_get_24QSSGRenderCustomMaterial15m_dstAlphaBlend(
    QSSGRenderCustomMaterial *self) {
  return self->m_dstAlphaBlend;
}

//  writes the data member QRhiGraphicsPipeline::BlendFactor
//      QSSGRenderCustomMaterial::m_dstAlphaBlend
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderCustomMaterial15m_dstAlphaBlend(
    QSSGRenderCustomMaterial *self,
    QRhiGraphicsPipeline::BlendFactor value) {
  self->m_dstAlphaBlend = value;
}

//  reads the data member float QSSGRenderCustomMaterial::m_lineWidth
extern "C" Q_DECL_EXPORT
float ritual_get_24QSSGRenderCustomMaterial11m_lineWidth(
    QSSGRenderCustomMaterial *self) {
  return self->m_lineWidth;
}

//  writes the data member float QSSGRenderCustomMaterial::m_lineWidth
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderCustomMaterial11m_lineWidth(
    QSSGRenderCustomMaterial *self,
    float value) {
  self->m_lineWidth = value;
}

//  reads the data member QSSGRenderGraphObject *
//      QSSGRenderCustomMaterial::m_nextSibling
extern "C" Q_DECL_EXPORT
QSSGRenderGraphObject *ritual_get_24QSSGRenderCustomMaterial13m_nextSibling(
    QSSGRenderCustomMaterial *self) {
  return self->m_nextSibling;
}

//  writes the data member QSSGRenderGraphObject *
//      QSSGRenderCustomMaterial::m_nextSibling
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderCustomMaterial13m_nextSibling(
    QSSGRenderCustomMaterial *self,
    QSSGRenderGraphObject *value) {
  self->m_nextSibling = value;
}

//  reads the data member ShadingMode QSSGRenderCustomMaterial::m_shadingMode
extern "C" Q_DECL_EXPORT
QSSGRenderCustomMaterial::ShadingMode ritual_get_24QSSGRenderCustomMaterial13m_shadingMode(
    QSSGRenderCustomMaterial *self) {
  return self->m_shadingMode;
}

//  writes the data member ShadingMode
//      QSSGRenderCustomMaterial::m_shadingMode
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderCustomMaterial13m_shadingMode(
    QSSGRenderCustomMaterial *self,
    QSSGRenderCustomMaterial::ShadingMode value) {
  self->m_shadingMode = value;
}

//  reads the data member FlagT QSSGRenderCustomMaterial::m_flags
extern "C" Q_DECL_EXPORT
QSSGRenderCustomMaterial::FlagT ritual_get_24QSSGRenderCustomMaterial7m_flags(
    QSSGRenderCustomMaterial *self) {
  return self->m_flags;
}

//  writes the data member FlagT QSSGRenderCustomMaterial::m_flags
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderCustomMaterial7m_flags(
    QSSGRenderCustomMaterial *self,
    QSSGRenderCustomMaterial::FlagT value) {
  self->m_flags = value;
}

//  reads the data member bool
//      QSSGRenderCustomMaterial::incompleteBuildTimeObject
extern "C" Q_DECL_EXPORT
bool ritual_get_24QSSGRenderCustomMaterial25incompleteBuildTimeObject(
    QSSGRenderCustomMaterial *self) {
  return self->incompleteBuildTimeObject;
}

//  writes the data member bool
//      QSSGRenderCustomMaterial::incompleteBuildTimeObject
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderCustomMaterial25incompleteBuildTimeObject(
    QSSGRenderCustomMaterial *self,
    bool value) {
  self->incompleteBuildTimeObject = value;
}

//  reads the data member bool
//      QSSGRenderCustomMaterial::m_usesSharedVariables
extern "C" Q_DECL_EXPORT
bool ritual_get_24QSSGRenderCustomMaterial21m_usesSharedVariables(
    QSSGRenderCustomMaterial *self) {
  return self->m_usesSharedVariables;
}

//  writes the data member bool
//      QSSGRenderCustomMaterial::m_usesSharedVariables
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderCustomMaterial21m_usesSharedVariables(
    QSSGRenderCustomMaterial *self,
    bool value) {
  self->m_usesSharedVariables = value;
}

//  reads the data member QSSGShaderMaterialAdapter *
//      QSSGRenderCustomMaterial::adapter
extern "C" Q_DECL_EXPORT
QSSGShaderMaterialAdapter *ritual_get_24QSSGRenderCustomMaterial7adapter(
    QSSGRenderCustomMaterial *self) {
  return self->adapter;
}

//  writes the data member QSSGShaderMaterialAdapter *
//      QSSGRenderCustomMaterial::adapter
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderCustomMaterial7adapter(
    QSSGRenderCustomMaterial *self,
    QSSGShaderMaterialAdapter *value) {
  self->adapter = value;
}

//  reads the data member QString QSSGRenderCustomMaterial::debugObjectName
extern "C" Q_DECL_EXPORT
QString *ritual_get_24QSSGRenderCustomMaterial15debugObjectName(
    QSSGRenderCustomMaterial *self) {
  return new QString(self->debugObjectName);
}

//  writes the data member QString QSSGRenderCustomMaterial::debugObjectName
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderCustomMaterial15debugObjectName(
    QSSGRenderCustomMaterial *self,
    const QString *value) {
  self->debugObjectName = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderCustomMaterial, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderCustomMaterial() {
  return new QMetaType(QMetaType::fromType<QSSGRenderCustomMaterial>());
}
