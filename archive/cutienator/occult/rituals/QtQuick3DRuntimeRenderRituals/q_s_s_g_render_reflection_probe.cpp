//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderreflectionprobe_
//  p.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderreflectionprobe_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRenderReflectionProbe::QSSGRenderReflectionProbe()
extern "C" Q_DECL_EXPORT
QSSGRenderReflectionProbe *ritual_ZN25QSSGRenderReflectionProbeC1Ev() {
  return new QSSGRenderReflectionProbe();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qcolor.h>
#include <QtGui/qvectornd.h>

//  reads the data member quint32 QSSGRenderReflectionProbe::reflectionMapRes
extern "C" Q_DECL_EXPORT
quint32 ritual_get_25QSSGRenderReflectionProbe16reflectionMapRes(
    QSSGRenderReflectionProbe *self) {
  return self->reflectionMapRes;
}

//  writes the data member quint32
//      QSSGRenderReflectionProbe::reflectionMapRes
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderReflectionProbe16reflectionMapRes(
    QSSGRenderReflectionProbe *self,
    quint32 value) {
  self->reflectionMapRes = value;
}

//  reads the data member QColor QSSGRenderReflectionProbe::clearColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_25QSSGRenderReflectionProbe10clearColor(
    QSSGRenderReflectionProbe *self) {
  return &self->clearColor;
}

//  writes the data member QColor QSSGRenderReflectionProbe::clearColor
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderReflectionProbe10clearColor(
    QSSGRenderReflectionProbe *self,
    const QColor *value) {
  self->clearColor = *value;
}

//  reads the data member ReflectionRefreshMode
//      QSSGRenderReflectionProbe::refreshMode
extern "C" Q_DECL_EXPORT
QSSGRenderReflectionProbe::ReflectionRefreshMode ritual_get_25QSSGRenderReflectionProbe11refreshMode(
    QSSGRenderReflectionProbe *self) {
  return self->refreshMode;
}

//  writes the data member ReflectionRefreshMode
//      QSSGRenderReflectionProbe::refreshMode
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderReflectionProbe11refreshMode(
    QSSGRenderReflectionProbe *self,
    QSSGRenderReflectionProbe::ReflectionRefreshMode value) {
  self->refreshMode = value;
}

//  reads the data member ReflectionTimeSlicing
//      QSSGRenderReflectionProbe::timeSlicing
extern "C" Q_DECL_EXPORT
QSSGRenderReflectionProbe::ReflectionTimeSlicing ritual_get_25QSSGRenderReflectionProbe11timeSlicing(
    QSSGRenderReflectionProbe *self) {
  return self->timeSlicing;
}

//  writes the data member ReflectionTimeSlicing
//      QSSGRenderReflectionProbe::timeSlicing
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderReflectionProbe11timeSlicing(
    QSSGRenderReflectionProbe *self,
    QSSGRenderReflectionProbe::ReflectionTimeSlicing value) {
  self->timeSlicing = value;
}

//  reads the data member bool QSSGRenderReflectionProbe::parallaxCorrection
extern "C" Q_DECL_EXPORT
bool ritual_get_25QSSGRenderReflectionProbe18parallaxCorrection(
    QSSGRenderReflectionProbe *self) {
  return self->parallaxCorrection;
}

//  writes the data member bool QSSGRenderReflectionProbe::parallaxCorrection
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderReflectionProbe18parallaxCorrection(
    QSSGRenderReflectionProbe *self,
    bool value) {
  self->parallaxCorrection = value;
}

//  reads the data member QVector3D QSSGRenderReflectionProbe::boxSize
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_25QSSGRenderReflectionProbe7boxSize(
    QSSGRenderReflectionProbe *self) {
  return &self->boxSize;
}

//  writes the data member QVector3D QSSGRenderReflectionProbe::boxSize
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderReflectionProbe7boxSize(
    QSSGRenderReflectionProbe *self,
    const QVector3D *value) {
  self->boxSize = *value;
}

//  reads the data member QVector3D QSSGRenderReflectionProbe::boxOffset
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_25QSSGRenderReflectionProbe9boxOffset(
    QSSGRenderReflectionProbe *self) {
  return &self->boxOffset;
}

//  writes the data member QVector3D QSSGRenderReflectionProbe::boxOffset
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderReflectionProbe9boxOffset(
    QSSGRenderReflectionProbe *self,
    const QVector3D *value) {
  self->boxOffset = *value;
}

//  reads the data member bool QSSGRenderReflectionProbe::hasScheduledUpdate
extern "C" Q_DECL_EXPORT
bool ritual_get_25QSSGRenderReflectionProbe18hasScheduledUpdate(
    QSSGRenderReflectionProbe *self) {
  return self->hasScheduledUpdate;
}

//  writes the data member bool QSSGRenderReflectionProbe::hasScheduledUpdate
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderReflectionProbe18hasScheduledUpdate(
    QSSGRenderReflectionProbe *self,
    bool value) {
  self->hasScheduledUpdate = value;
}

//  reads the data member QSSGRenderImage *
//      QSSGRenderReflectionProbe::texture
extern "C" Q_DECL_EXPORT
QSSGRenderImage *ritual_get_25QSSGRenderReflectionProbe7texture(
    QSSGRenderReflectionProbe *self) {
  return self->texture;
}

//  writes the data member QSSGRenderImage *
//      QSSGRenderReflectionProbe::texture
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGRenderReflectionProbe7texture(
    QSSGRenderReflectionProbe *self,
    QSSGRenderImage *value) {
  self->texture = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderReflectionProbe, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderReflectionProbe() {
  return new QMetaType(QMetaType::fromType<QSSGRenderReflectionProbe>());
}
