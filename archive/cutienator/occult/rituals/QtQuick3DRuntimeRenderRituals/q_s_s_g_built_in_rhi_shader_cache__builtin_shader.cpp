//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendererimplshaders_p.
//  h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendererimplshaders_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGBuiltInRhiShaderCache::BuiltinShader::BuiltinShader()
extern "C" Q_DECL_EXPORT
QSSGBuiltInRhiShaderCache::BuiltinShader *ritual_ZN25QSSGBuiltInRhiShaderCache13BuiltinShaderC1Ev() {
  return new QSSGBuiltInRhiShaderCache::BuiltinShader();
}

//  reads the data member int
//      QSSGBuiltInRhiShaderCache::BuiltinShader::viewCount
extern "C" Q_DECL_EXPORT
int ritual_get_25QSSGBuiltInRhiShaderCache13BuiltinShader9viewCount(
    QSSGBuiltInRhiShaderCache::BuiltinShader *self) {
  return self->viewCount;
}

//  writes the data member int
//      QSSGBuiltInRhiShaderCache::BuiltinShader::viewCount
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGBuiltInRhiShaderCache13BuiltinShader9viewCount(
    QSSGBuiltInRhiShaderCache::BuiltinShader *self,
    int value) {
  self->viewCount = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSSGBuiltInRhiShaderCache::BuiltinShader::~BuiltinShader()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QSSGBuiltInRhiShaderCache13BuiltinShaderD1Ev(
    QSSGBuiltInRhiShaderCache::BuiltinShader *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQuick3DRuntimeRender/private/qssgrhicontext_p.h>

//  reads the data member QSSGRhiShaderPipelinePtr
//      QSSGBuiltInRhiShaderCache::BuiltinShader::shaderPipeline
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGRhiShaderPipeline> *ritual_get_25QSSGBuiltInRhiShaderCache13BuiltinShader14shaderPipeline(
    QSSGBuiltInRhiShaderCache::BuiltinShader *self) {
  return new std::shared_ptr<QSSGRhiShaderPipeline>(self->shaderPipeline);
}

//  writes the data member QSSGRhiShaderPipelinePtr
//      QSSGBuiltInRhiShaderCache::BuiltinShader::shaderPipeline
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGBuiltInRhiShaderCache13BuiltinShader14shaderPipeline(
    QSSGBuiltInRhiShaderCache::BuiltinShader *self,
    const std::shared_ptr<QSSGRhiShaderPipeline> *value) {
  self->shaderPipeline = value ? *value : std::shared_ptr<QSSGRhiShaderPipeline>();
}

//  a std::shared_ptr<QSSGRhiShaderPipeline> Python holds (get)
extern "C" Q_DECL_EXPORT
QSSGRhiShaderPipeline *ritual_get_QSSGBuiltInRhiShaderCache_BuiltinShader__ssp_QSSGRhiShaderPipeline(
    std::shared_ptr<QSSGRhiShaderPipeline> *self) {
  return self->get();
}

//  a std::shared_ptr<QSSGRhiShaderPipeline> Python holds (share)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGRhiShaderPipeline> *ritual_share_QSSGBuiltInRhiShaderCache_BuiltinShader__ssp_QSSGRhiShaderPipeline(
    QSSGRhiShaderPipeline *self) {
  return new std::shared_ptr<QSSGRhiShaderPipeline>(self);
}

//  a std::shared_ptr<QSSGRhiShaderPipeline> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QSSGBuiltInRhiShaderCache_BuiltinShader__ssp_QSSGRhiShaderPipeline(
    std::shared_ptr<QSSGRhiShaderPipeline> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGBuiltInRhiShaderCache::BuiltinShader, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGBuiltInRhiShaderCache_BuiltinShader() {
  return new QMetaType(QMetaType::fromType<QSSGBuiltInRhiShaderCache::BuiltinShader>());
}
