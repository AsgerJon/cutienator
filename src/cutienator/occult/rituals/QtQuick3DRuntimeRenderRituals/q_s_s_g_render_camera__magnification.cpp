//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendercamera_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendercamera_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRenderCamera::Magnification::Magnification()
extern "C" Q_DECL_EXPORT
QSSGRenderCamera::Magnification *ritual_ZN16QSSGRenderCamera13MagnificationC1Ev() {
  return new QSSGRenderCamera::Magnification();
}

//  QSSGRenderCamera::Magnification::Magnification(float h, float v)
extern "C" Q_DECL_EXPORT
QSSGRenderCamera::Magnification *ritual_ZN16QSSGRenderCamera13MagnificationC1Eff(
    float h,
    float v) {
  return new QSSGRenderCamera::Magnification(h, v);
}

//  float QSSGRenderCamera::Magnification::horizontal() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK16QSSGRenderCamera13Magnification10horizontalEv(
    const QSSGRenderCamera::Magnification *self) {
  return self->horizontal();
}

//  float QSSGRenderCamera::Magnification::vertical() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK16QSSGRenderCamera13Magnification8verticalEv(
    const QSSGRenderCamera::Magnification *self) {
  return self->vertical();
}

//  void QSSGRenderCamera::Magnification::setHorizontal(float h)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSSGRenderCamera13Magnification13setHorizontalEf(
    QSSGRenderCamera::Magnification *self,
    float h) {
  self->setHorizontal(h);
}

//  void QSSGRenderCamera::Magnification::setVertical(float v)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSSGRenderCamera13Magnification11setVerticalEf(
    QSSGRenderCamera::Magnification *self,
    float v) {
  self->setVertical(v);
}

//  QSSGRenderCamera::Magnification::~Magnification()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSSGRenderCamera13MagnificationD1Ev(
    QSSGRenderCamera::Magnification *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGRenderCamera::Magnification::Magnification(const
//      QSSGRenderCamera::Magnification &other)
extern "C" Q_DECL_EXPORT
QSSGRenderCamera::Magnification *ritual_ZN16QSSGRenderCamera13MagnificationC1ERKS0_(
    const QSSGRenderCamera::Magnification *other) {
  return new QSSGRenderCamera::Magnification(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderCamera::Magnification, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderCamera_Magnification() {
  return new QMetaType(QMetaType::fromType<QSSGRenderCamera::Magnification>());
}
