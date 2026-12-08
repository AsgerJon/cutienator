//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderclippingfrustum_
//  p.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderclippingfrustum_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qvectornd.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/private/qssgbounds3_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  float QSSGClipPlane::distance(const QVector3D &pt) const
extern "C" Q_DECL_EXPORT
float ritual_ZNK13QSSGClipPlane8distanceERK9QVector3D(
    const QSSGClipPlane *self,
    const QVector3D *pt) {
  return self->distance(*pt);
}

//  QVector3D QSSGClipPlane::intersectWithLine(const QVector3D &p0, const
//      QVector3D &p1) const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK13QSSGClipPlane17intersectWithLineERK9QVector3DS2_(
    const QSSGClipPlane *self,
    const QVector3D *p0,
    const QVector3D *p1) {
  return new QVector3D(self->intersectWithLine(*p0, *p1));
}

//  QVector3D QSSGClipPlane::corner(const QSSGBounds3 &bounds, BoxEdgeFlag
//      edge)
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZN13QSSGClipPlane6cornerERK11QSSGBounds3h(
    const QSSGBounds3 *bounds,
    QSSGClipPlane::BoxEdgeFlag edge) {
  return new QVector3D(QSSGClipPlane::corner(*bounds, edge));
}

//  int QSSGClipPlane::intersect(const QSSGBounds3 &bounds) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QSSGClipPlane9intersectERK11QSSGBounds3(
    const QSSGClipPlane *self,
    const QSSGBounds3 *bounds) {
  return self->intersect(*bounds);
}

//  bool QSSGClipPlane::intersectSimple(const QSSGBounds3 &bounds) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QSSGClipPlane15intersectSimpleERK11QSSGBounds3(
    const QSSGClipPlane *self,
    const QSSGBounds3 *bounds) {
  return self->intersectSimple(*bounds);
}

//  void QSSGClipPlane::calculateBBoxEdges()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSSGClipPlane18calculateBBoxEdgesEv(QSSGClipPlane *self) {
  self->calculateBBoxEdges();
}

//  QSSGClipPlane::~QSSGClipPlane()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSSGClipPlaneD1Ev(QSSGClipPlane *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGClipPlane::QSSGClipPlane()
extern "C" Q_DECL_EXPORT
QSSGClipPlane *ritual_ZN13QSSGClipPlaneC1Ev() {
  return new QSSGClipPlane();
}

//  QSSGClipPlane::QSSGClipPlane(const QSSGClipPlane &other)
extern "C" Q_DECL_EXPORT
QSSGClipPlane *ritual_ZN13QSSGClipPlaneC1ERKS_(const QSSGClipPlane *other) {
  return new QSSGClipPlane(*other);
}

//  reads the data member QVector3D QSSGClipPlane::normal
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_13QSSGClipPlane6normal(QSSGClipPlane *self) {
  return &self->normal;
}

//  writes the data member QVector3D QSSGClipPlane::normal
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGClipPlane6normal(
    QSSGClipPlane *self,
    const QVector3D *value) {
  self->normal = *value;
}

//  reads the data member float QSSGClipPlane::d
extern "C" Q_DECL_EXPORT
float ritual_get_13QSSGClipPlane1d(QSSGClipPlane *self) {
  return self->d;
}

//  writes the data member float QSSGClipPlane::d
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGClipPlane1d(QSSGClipPlane *self, float value) {
  self->d = value;
}

//  reads the data member BoxEdge QSSGClipPlane::mEdges
extern "C" Q_DECL_EXPORT
QSSGClipPlane::BoxEdge *ritual_get_13QSSGClipPlane6mEdges(
    QSSGClipPlane *self) {
  return &self->mEdges;
}

//  writes the data member BoxEdge QSSGClipPlane::mEdges
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGClipPlane6mEdges(
    QSSGClipPlane *self,
    const QSSGClipPlane::BoxEdge *value) {
  self->mEdges = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGClipPlane, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGClipPlane() {
  return new QMetaType(QMetaType::fromType<QSSGClipPlane>());
}
