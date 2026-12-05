//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendererimplshaders_p.
//  h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendererimplshaders_p.h>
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
