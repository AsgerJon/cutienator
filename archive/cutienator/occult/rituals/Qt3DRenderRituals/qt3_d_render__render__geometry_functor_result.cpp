//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/geometryrenderer_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/geometryrenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::Render::GeometryFunctorResult::~GeometryFunctorResult()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render21GeometryFunctorResultD1Ev(
    Qt3DRender::Render::GeometryFunctorResult *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DRender::Render::GeometryFunctorResult::GeometryFunctorResult()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::GeometryFunctorResult *ritual_ZN10Qt3DRender6Render21GeometryFunctorResultC1Ev() {
  return new Qt3DRender::Render::GeometryFunctorResult();
}

//  Qt3DRender::Render::GeometryFunctorResult::GeometryFunctorResult(const
//      Qt3DRender::Render::GeometryFunctorResult &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::GeometryFunctorResult *ritual_ZN10Qt3DRender6Render21GeometryFunctorResultC1ERKS1_(
    const Qt3DRender::Render::GeometryFunctorResult *other) {
  return new Qt3DRender::Render::GeometryFunctorResult(*other);
}

//  reads the data member Qt3DCore::QGeometry *
//      Qt3DRender::Render::GeometryFunctorResult::geometry
extern "C" Q_DECL_EXPORT
Qt3DCore::QGeometry *ritual_get_10Qt3DRender6Render21GeometryFunctorResult8geometry(
    Qt3DRender::Render::GeometryFunctorResult *self) {
  return self->geometry;
}

//  writes the data member Qt3DCore::QGeometry *
//      Qt3DRender::Render::GeometryFunctorResult::geometry
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render21GeometryFunctorResult8geometry(
    Qt3DRender::Render::GeometryFunctorResult *self,
    Qt3DCore::QGeometry *value) {
  self->geometry = value;
}

//  reads the data member QMesh::Status
//      Qt3DRender::Render::GeometryFunctorResult::status
extern "C" Q_DECL_EXPORT
Qt3DRender::QMesh::Status ritual_get_10Qt3DRender6Render21GeometryFunctorResult6status(
    Qt3DRender::Render::GeometryFunctorResult *self) {
  return self->status;
}

//  writes the data member QMesh::Status
//      Qt3DRender::Render::GeometryFunctorResult::status
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render21GeometryFunctorResult6status(
    Qt3DRender::Render::GeometryFunctorResult *self,
    Qt3DRender::QMesh::Status value) {
  self->status = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::GeometryFunctorResult, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_GeometryFunctorResult() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::GeometryFunctorResult>());
}
