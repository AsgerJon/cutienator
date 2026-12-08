//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssglayerrenderdata_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssglayerrenderdata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssglayerrenderdata_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrenderer_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrenderlight_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrhicustommaterialsystem_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrhiquadrenderer_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrhiparticles_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrenderlayer_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrendereffect_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrendercamera_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrenderskeleton_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrenderjoint_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrendermorphtarget_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrenderparticles_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrenderbuffermanager_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrendershadercache_p.h>
#include <QtQuick3DRuntimeRender/private/qssgperframeallocator_p.h>
#include <QtQuick3DRuntimeRender/private/qssgruntimerenderlogging_p.h>
#include <QtQuick3DRuntimeRender/private/qssglightmapper_p.h>
#include <QtQuick3DRuntimeRender/private/qssgdebugdrawsystem_p.h>
#include <QtQuick3DRuntimeRender/private/qssgshadermaterialadapter_p.h>
#include <QtQuick3DUtils/private/qssgutils_p.h>
#include <QtQuick3DUtils/private/qssgassert_p.h>
#include <QtQuick/private/qsgtexture_p.h>
#include <QtQuick/private/qsgrenderer_p.h>
#include <QtCore/qspan.h>
#include <array>
#include <QtQuick3DRuntimeRender/private/qssgrenderpass_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtquick3d/src/runtimerender/rendererimpl/qssglayerrenderdata.cpp, line 256, as _ZN36QSSGDefaultMaterialPreparationResultC1E25QSSGShaderBaseMaterialKeyI38QSSGShaderDefaultMaterialKeyPropertiesLm25EE
inline QSSGDefaultMaterialPreparationResult::QSSGDefaultMaterialPreparationResult(QSSGShaderDefaultMaterialKey inKey)
    : firstImage(nullptr), opacity(1.0f), materialKey(inKey), dirty(false)
{
}
//  -----------------------------------------------------------------------

//  QSSGDefaultMaterialPreparationResult::QSSGDefaultMaterialPreparationResul
//      t(QSSGShaderDefaultMaterialKey inMaterialKey)
extern "C" Q_DECL_EXPORT
QSSGDefaultMaterialPreparationResult *ritual_ZN36QSSGDefaultMaterialPreparationResultC1E25QSSGShaderBaseMaterialKeyI38QSSGShaderDefaultMaterialKeyPropertiesLm25EE(
    const QSSGShaderDefaultMaterialKey *inMaterialKey) {
  return new QSSGDefaultMaterialPreparationResult(*inMaterialKey);
}

//  QSSGDefaultMaterialPreparationResult::~QSSGDefaultMaterialPreparationResu
//      lt()
extern "C" Q_DECL_EXPORT
void ritual_ZN36QSSGDefaultMaterialPreparationResultD1Ev(
    QSSGDefaultMaterialPreparationResult *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick3DRuntimeRender/private/qssgrenderableobjects_p.h>

//  QSSGDefaultMaterialPreparationResult::QSSGDefaultMaterialPreparationResul
//      t(const QSSGDefaultMaterialPreparationResult &other)
extern "C" Q_DECL_EXPORT
QSSGDefaultMaterialPreparationResult *ritual_ZN36QSSGDefaultMaterialPreparationResultC1ERKS_(
    const QSSGDefaultMaterialPreparationResult *other) {
  return new QSSGDefaultMaterialPreparationResult(*other);
}

//  reads the data member QSSGRenderableImage *
//      QSSGDefaultMaterialPreparationResult::firstImage
extern "C" Q_DECL_EXPORT
QSSGRenderableImage *ritual_get_36QSSGDefaultMaterialPreparationResult10firstImage(
    QSSGDefaultMaterialPreparationResult *self) {
  return self->firstImage;
}

//  writes the data member QSSGRenderableImage *
//      QSSGDefaultMaterialPreparationResult::firstImage
extern "C" Q_DECL_EXPORT
void ritual_set_36QSSGDefaultMaterialPreparationResult10firstImage(
    QSSGDefaultMaterialPreparationResult *self,
    QSSGRenderableImage *value) {
  self->firstImage = value;
}

//  reads the data member float QSSGDefaultMaterialPreparationResult::opacity
extern "C" Q_DECL_EXPORT
float ritual_get_36QSSGDefaultMaterialPreparationResult7opacity(
    QSSGDefaultMaterialPreparationResult *self) {
  return self->opacity;
}

//  writes the data member float
//      QSSGDefaultMaterialPreparationResult::opacity
extern "C" Q_DECL_EXPORT
void ritual_set_36QSSGDefaultMaterialPreparationResult7opacity(
    QSSGDefaultMaterialPreparationResult *self,
    float value) {
  self->opacity = value;
}

//  reads the data member QSSGRenderableObjectFlags
//      QSSGDefaultMaterialPreparationResult::renderableFlags
extern "C" Q_DECL_EXPORT
QSSGRenderableObjectFlags *ritual_get_36QSSGDefaultMaterialPreparationResult15renderableFlags(
    QSSGDefaultMaterialPreparationResult *self) {
  return &self->renderableFlags;
}

//  writes the data member QSSGRenderableObjectFlags
//      QSSGDefaultMaterialPreparationResult::renderableFlags
extern "C" Q_DECL_EXPORT
void ritual_set_36QSSGDefaultMaterialPreparationResult15renderableFlags(
    QSSGDefaultMaterialPreparationResult *self,
    const QSSGRenderableObjectFlags *value) {
  self->renderableFlags = *value;
}

//  reads the data member bool QSSGDefaultMaterialPreparationResult::dirty
extern "C" Q_DECL_EXPORT
bool ritual_get_36QSSGDefaultMaterialPreparationResult5dirty(
    QSSGDefaultMaterialPreparationResult *self) {
  return self->dirty;
}

//  writes the data member bool QSSGDefaultMaterialPreparationResult::dirty
extern "C" Q_DECL_EXPORT
void ritual_set_36QSSGDefaultMaterialPreparationResult5dirty(
    QSSGDefaultMaterialPreparationResult *self,
    bool value) {
  self->dirty = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGDefaultMaterialPreparationResult, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGDefaultMaterialPreparationResult() {
  return new QMetaType(QMetaType::fromType<QSSGDefaultMaterialPreparationResult>());
}
