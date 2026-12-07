//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssglightmapuvgenerator_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DUtils/private/qtquick3dutilsglobal_p.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/private/qssglightmapuvgenerator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>

//  QSSGLightmapUVGeneratorResult QSSGLightmapUVGenerator::run(const
//      QByteArray &positions, const QByteArray &normals, const QByteArray
//      &uv0, const QByteArray &index, QSSGMesh::Mesh::ComponentType
//      indexComponentType, float texelsPerUnit)
extern "C" Q_DECL_EXPORT
QSSGLightmapUVGeneratorResult *ritual_ZN23QSSGLightmapUVGenerator3runERK10QByteArrayS2_S2_S2_23QSSGRenderComponentTypef(
    QSSGLightmapUVGenerator *self,
    const QByteArray *positions,
    const QByteArray *normals,
    const QByteArray *uv0,
    const QByteArray *index,
    QSSGMesh::Mesh::ComponentType indexComponentType,
    float texelsPerUnit) {
  return new QSSGLightmapUVGeneratorResult(
      self->run(
          *positions,
          *normals,
          *uv0,
          *index,
          indexComponentType,
          texelsPerUnit));
}

//  QSSGLightmapUVGenerator::~QSSGLightmapUVGenerator()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QSSGLightmapUVGeneratorD1Ev(QSSGLightmapUVGenerator *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGLightmapUVGenerator::QSSGLightmapUVGenerator()
extern "C" Q_DECL_EXPORT
QSSGLightmapUVGenerator *ritual_ZN23QSSGLightmapUVGeneratorC1Ev() {
  return new QSSGLightmapUVGenerator();
}

//  QSSGLightmapUVGenerator::QSSGLightmapUVGenerator(const
//      QSSGLightmapUVGenerator &other)
extern "C" Q_DECL_EXPORT
QSSGLightmapUVGenerator *ritual_ZN23QSSGLightmapUVGeneratorC1ERKS_(
    const QSSGLightmapUVGenerator *other) {
  return new QSSGLightmapUVGenerator(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGLightmapUVGenerator, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGLightmapUVGenerator() {
  return new QMetaType(QMetaType::fromType<QSSGLightmapUVGenerator>());
}
