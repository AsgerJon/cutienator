//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendercamera_p.h, Qt
//  6.12.0. Edited by hand on 2026-11-25: added by hand, instances of
//  templates of the class: 4. Kept as it is when the generator runs again.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendercamera_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRenderCameraFieldOfView::QSSGRenderCameraFieldOfView(Orientation
//      orientation)
extern "C" Q_DECL_EXPORT
QSSGRenderCameraFieldOfView *ritual_ZN27QSSGRenderCameraFieldOfViewC1ENS_11OrientationE(
    QSSGRenderCameraFieldOfView::Orientation orientation) {
  return new QSSGRenderCameraFieldOfView(orientation);
}

//  QSSGRenderCameraFieldOfView::QSSGRenderCameraFieldOfView(const
//      QSSGRenderCameraFieldOfView &a0)
extern "C" Q_DECL_EXPORT
QSSGRenderCameraFieldOfView *ritual_ZN27QSSGRenderCameraFieldOfViewC1ERKS_(
    const QSSGRenderCameraFieldOfView *a0) {
  return new QSSGRenderCameraFieldOfView(*a0);
}

//  QSSGRenderCameraFieldOfView::QSSGRenderCameraFieldOfView(QSSGRenderCamera
//      FieldOfView &&a0)
extern "C" Q_DECL_EXPORT
QSSGRenderCameraFieldOfView *ritual_ZN27QSSGRenderCameraFieldOfViewC1EOS_(
    QSSGRenderCameraFieldOfView *a0) {
  return new QSSGRenderCameraFieldOfView(std::move(*a0));
}

//  QSSGRenderCameraFieldOfView &QSSGRenderCameraFieldOfView::operator=(const
//      QSSGRenderCameraFieldOfView &other)
extern "C" Q_DECL_EXPORT
QSSGRenderCameraFieldOfView *ritual_ZN27QSSGRenderCameraFieldOfViewaSERKS_(
    QSSGRenderCameraFieldOfView *self,
    const QSSGRenderCameraFieldOfView *other) {
  return &(self->operator=(*other));
}

//  Orientation QSSGRenderCameraFieldOfView::orientation() const
extern "C" Q_DECL_EXPORT
QSSGRenderCameraFieldOfView::Orientation ritual_ZNK27QSSGRenderCameraFieldOfView11orientationEv(
    const QSSGRenderCameraFieldOfView *self) {
  return self->orientation();
}

//  float QSSGRenderCameraFieldOfView::degrees() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK27QSSGRenderCameraFieldOfView7degreesEv(
    const QSSGRenderCameraFieldOfView *self) {
  return self->degrees();
}

//  float QSSGRenderCameraFieldOfView::radians() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK27QSSGRenderCameraFieldOfView7radiansEv(
    const QSSGRenderCameraFieldOfView *self) {
  return self->radians();
}

//  void QSSGRenderCameraFieldOfView::setDegrees(float fov)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QSSGRenderCameraFieldOfView10setDegreesEf(
    QSSGRenderCameraFieldOfView *self,
    float fov) {
  self->setDegrees(fov);
}

//  QSSGRenderCameraFieldOfView
//      QSSGRenderCameraFieldOfView::asVerticalFov(float aspectRatio) const
extern "C" Q_DECL_EXPORT
QSSGRenderCameraFieldOfView *ritual_ZNK27QSSGRenderCameraFieldOfView13asVerticalFovEf(
    const QSSGRenderCameraFieldOfView *self,
    float aspectRatio) {
  return new QSSGRenderCameraFieldOfView(self->asVerticalFov(aspectRatio));
}

//  void QSSGRenderCameraFieldOfView::setRadians(float fov)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QSSGRenderCameraFieldOfView10setRadiansEf(
    QSSGRenderCameraFieldOfView *self,
    float fov) {
  self->setRadians(fov);
}

//  QSSGRenderCameraFieldOfView::QSSGRenderCameraFieldOfView(float fov,
//      FovValue value, Orientation angleOfView)
extern "C" Q_DECL_EXPORT
QSSGRenderCameraFieldOfView *ritual_ZN27QSSGRenderCameraFieldOfViewC1EfNS_8FovValueENS_11OrientationE(
    float fov,
    QSSGRenderCameraFieldOfView::FovValue value,
    QSSGRenderCameraFieldOfView::Orientation angleOfView) {
  return new QSSGRenderCameraFieldOfView(fov, value, angleOfView);
}

//  QSSGRenderCameraFieldOfView::~QSSGRenderCameraFieldOfView()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QSSGRenderCameraFieldOfViewD1Ev(
    QSSGRenderCameraFieldOfView *self) {
  delete self;
}

//  static QSSGRenderCameraFieldOfView
//      QSSGRenderCameraFieldOfView::fromDegrees<
//      QSSGRenderCameraFieldOfView::Orientation::Vertical>(float fov)
extern "C" Q_DECL_EXPORT
QSSGRenderCameraFieldOfView * ritual_ZN27QSSGRenderCameraFieldOfView11fromDegreesILNS_11OrientationE0EEES_f(float fov) {
  return new QSSGRenderCameraFieldOfView(
      QSSGRenderCameraFieldOfView::fromDegrees<QSSGRenderCameraFieldOfView::Orientation::Vertical>(fov));
}

//  static QSSGRenderCameraFieldOfView
//      QSSGRenderCameraFieldOfView::fromDegrees<
//      QSSGRenderCameraFieldOfView::Orientation::Horizontal>(float fov)
extern "C" Q_DECL_EXPORT
QSSGRenderCameraFieldOfView * ritual_ZN27QSSGRenderCameraFieldOfView11fromDegreesILNS_11OrientationE1EEES_f(float fov) {
  return new QSSGRenderCameraFieldOfView(
      QSSGRenderCameraFieldOfView::fromDegrees<QSSGRenderCameraFieldOfView::Orientation::Horizontal>(fov));
}

//  static QSSGRenderCameraFieldOfView
//      QSSGRenderCameraFieldOfView::fromRadians<
//      QSSGRenderCameraFieldOfView::Orientation::Vertical>(float fov)
extern "C" Q_DECL_EXPORT
QSSGRenderCameraFieldOfView * ritual_ZN27QSSGRenderCameraFieldOfView11fromRadiansILNS_11OrientationE0EEES_f(float fov) {
  return new QSSGRenderCameraFieldOfView(
      QSSGRenderCameraFieldOfView::fromRadians<QSSGRenderCameraFieldOfView::Orientation::Vertical>(fov));
}

//  static QSSGRenderCameraFieldOfView
//      QSSGRenderCameraFieldOfView::fromRadians<
//      QSSGRenderCameraFieldOfView::Orientation::Horizontal>(float fov)
extern "C" Q_DECL_EXPORT
QSSGRenderCameraFieldOfView * ritual_ZN27QSSGRenderCameraFieldOfView11fromRadiansILNS_11OrientationE1EEES_f(float fov) {
  return new QSSGRenderCameraFieldOfView(
      QSSGRenderCameraFieldOfView::fromRadians<QSSGRenderCameraFieldOfView::Orientation::Horizontal>(fov));
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member float QSSGRenderCameraFieldOfView::fovDegrees
extern "C" Q_DECL_EXPORT
float ritual_get_27QSSGRenderCameraFieldOfView10fovDegrees(
    QSSGRenderCameraFieldOfView *self) {
  return self->fovDegrees;
}

//  writes the data member float QSSGRenderCameraFieldOfView::fovDegrees
extern "C" Q_DECL_EXPORT
void ritual_set_27QSSGRenderCameraFieldOfView10fovDegrees(
    QSSGRenderCameraFieldOfView *self,
    float value) {
  self->fovDegrees = value;
}

//  reads the data member float QSSGRenderCameraFieldOfView::fovRadians
extern "C" Q_DECL_EXPORT
float ritual_get_27QSSGRenderCameraFieldOfView10fovRadians(
    QSSGRenderCameraFieldOfView *self) {
  return self->fovRadians;
}

//  writes the data member float QSSGRenderCameraFieldOfView::fovRadians
extern "C" Q_DECL_EXPORT
void ritual_set_27QSSGRenderCameraFieldOfView10fovRadians(
    QSSGRenderCameraFieldOfView *self,
    float value) {
  self->fovRadians = value;
}

//  reads the data member Orientation
//      QSSGRenderCameraFieldOfView::fovOrientation
extern "C" Q_DECL_EXPORT
QSSGRenderCameraFieldOfView::Orientation ritual_get_27QSSGRenderCameraFieldOfView14fovOrientation(
    QSSGRenderCameraFieldOfView *self) {
  return self->fovOrientation;
}

//  writes the data member Orientation
//      QSSGRenderCameraFieldOfView::fovOrientation
extern "C" Q_DECL_EXPORT
void ritual_set_27QSSGRenderCameraFieldOfView14fovOrientation(
    QSSGRenderCameraFieldOfView *self,
    QSSGRenderCameraFieldOfView::Orientation value) {
  self->fovOrientation = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderCameraFieldOfView, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderCameraFieldOfView() {
  return new QMetaType(QMetaType::fromType<QSSGRenderCameraFieldOfView>());
}
