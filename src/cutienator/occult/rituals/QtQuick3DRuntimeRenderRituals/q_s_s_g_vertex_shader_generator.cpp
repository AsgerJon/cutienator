//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershadercodegenera
//  tor_p.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershadercodegenerator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGVertexShaderGenerator::QSSGVertexShaderGenerator()
extern "C" Q_DECL_EXPORT
QSSGVertexShaderGenerator *ritual_ZN25QSSGVertexShaderGeneratorC1Ev() {
  return new QSSGVertexShaderGenerator();
}

//  QSSGVertexShaderGenerator::~QSSGVertexShaderGenerator()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QSSGVertexShaderGeneratorD1Ev(
    QSSGVertexShaderGenerator *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGVertexShaderGenerator::QSSGVertexShaderGenerator(const
//      QSSGVertexShaderGenerator &other)
extern "C" Q_DECL_EXPORT
QSSGVertexShaderGenerator *ritual_ZN25QSSGVertexShaderGeneratorC1ERKS_(
    const QSSGVertexShaderGenerator *other) {
  return new QSSGVertexShaderGenerator(*other);
}
