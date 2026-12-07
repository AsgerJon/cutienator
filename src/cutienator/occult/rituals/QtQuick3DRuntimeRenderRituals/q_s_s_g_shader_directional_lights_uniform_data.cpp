//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrhicontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGShaderDirectionalLightsUniformData::~QSSGShaderDirectionalLightsUnifo
//      rmData()
extern "C" Q_DECL_EXPORT
void ritual_ZN38QSSGShaderDirectionalLightsUniformDataD1Ev(
    QSSGShaderDirectionalLightsUniformData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGShaderDirectionalLightsUniformData::QSSGShaderDirectionalLightsUnifor
//      mData()
extern "C" Q_DECL_EXPORT
QSSGShaderDirectionalLightsUniformData *ritual_ZN38QSSGShaderDirectionalLightsUniformDataC1Ev() {
  return new QSSGShaderDirectionalLightsUniformData();
}

//  QSSGShaderDirectionalLightsUniformData::QSSGShaderDirectionalLightsUnifor
//      mData(const QSSGShaderDirectionalLightsUniformData &other)
extern "C" Q_DECL_EXPORT
QSSGShaderDirectionalLightsUniformData *ritual_ZN38QSSGShaderDirectionalLightsUniformDataC1ERKS_(
    const QSSGShaderDirectionalLightsUniformData *other) {
  return new QSSGShaderDirectionalLightsUniformData(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGShaderDirectionalLightsUniformData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGShaderDirectionalLightsUniformData() {
  return new QMetaType(QMetaType::fromType<QSSGShaderDirectionalLightsUniformData>());
}
