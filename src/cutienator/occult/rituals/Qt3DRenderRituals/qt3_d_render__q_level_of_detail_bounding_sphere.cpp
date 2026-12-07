//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/qlevelofdetailboundingsphere.h, Qt 6.12.0. Changes made here
//  are lost.
#include <Qt3DRender/qlevelofdetailboundingsphere.h>
#include <QtGui/qvectornd.h>

//  Qt3DRender::QLevelOfDetailBoundingSphere::QLevelOfDetailBoundingSphere(QV
//      ector3D center, float radius)
extern "C" Q_DECL_EXPORT
Qt3DRender::QLevelOfDetailBoundingSphere *ritual_ZN10Qt3DRender28QLevelOfDetailBoundingSphereC1E9QVector3Df(
    const QVector3D *center,
    float radius) {
  return new Qt3DRender::QLevelOfDetailBoundingSphere(*center, radius);
}

//  Qt3DRender::QLevelOfDetailBoundingSphere::QLevelOfDetailBoundingSphere(co
//      nst QLevelOfDetailBoundingSphere &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::QLevelOfDetailBoundingSphere *ritual_ZN10Qt3DRender28QLevelOfDetailBoundingSphereC1ERKS0_(
    const Qt3DRender::QLevelOfDetailBoundingSphere *other) {
  return new Qt3DRender::QLevelOfDetailBoundingSphere(*other);
}

//  Qt3DRender::QLevelOfDetailBoundingSphere::~QLevelOfDetailBoundingSphere()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender28QLevelOfDetailBoundingSphereD1Ev(
    Qt3DRender::QLevelOfDetailBoundingSphere *self) {
  delete self;
}

//  QLevelOfDetailBoundingSphere
//      &Qt3DRender::QLevelOfDetailBoundingSphere::operator=(const
//      QLevelOfDetailBoundingSphere &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::QLevelOfDetailBoundingSphere *ritual_ZN10Qt3DRender28QLevelOfDetailBoundingSphereaSERKS0_(
    Qt3DRender::QLevelOfDetailBoundingSphere *self,
    const Qt3DRender::QLevelOfDetailBoundingSphere *other) {
  return &(self->operator=(*other));
}

//  QVector3D Qt3DRender::QLevelOfDetailBoundingSphere::center() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK10Qt3DRender28QLevelOfDetailBoundingSphere6centerEv(
    const Qt3DRender::QLevelOfDetailBoundingSphere *self) {
  return new QVector3D(self->center());
}

//  float Qt3DRender::QLevelOfDetailBoundingSphere::radius() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK10Qt3DRender28QLevelOfDetailBoundingSphere6radiusEv(
    const Qt3DRender::QLevelOfDetailBoundingSphere *self) {
  return self->radius();
}

//  bool Qt3DRender::QLevelOfDetailBoundingSphere::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender28QLevelOfDetailBoundingSphere7isEmptyEv(
    const Qt3DRender::QLevelOfDetailBoundingSphere *self) {
  return self->isEmpty();
}

//  bool Qt3DRender::QLevelOfDetailBoundingSphere::operator==(const
//      QLevelOfDetailBoundingSphere &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender28QLevelOfDetailBoundingSphereeqERKS0_(
    const Qt3DRender::QLevelOfDetailBoundingSphere *self,
    const Qt3DRender::QLevelOfDetailBoundingSphere *other) {
  return self->operator==(*other);
}

//  bool Qt3DRender::QLevelOfDetailBoundingSphere::operator!=(const
//      QLevelOfDetailBoundingSphere &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender28QLevelOfDetailBoundingSphereneERKS0_(
    const Qt3DRender::QLevelOfDetailBoundingSphere *self,
    const Qt3DRender::QLevelOfDetailBoundingSphere *other) {
  return self->operator!=(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QLevelOfDetailBoundingSphere, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QLevelOfDetailBoundingSphere() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QLevelOfDetailBoundingSphere>());
}

//  the meta-object moc wrote for Qt3DRender::QLevelOfDetailBoundingSphere,
//      which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DRender_QLevelOfDetailBoundingSphere() {
  return &Qt3DRender::QLevelOfDetailBoundingSphere::staticMetaObject;
}
