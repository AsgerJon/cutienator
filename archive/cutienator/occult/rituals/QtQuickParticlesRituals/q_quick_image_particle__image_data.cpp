//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickParticles/6.12.0/QtQuickParticles/private/qquickimageparticle_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuickParticles/private/qtquickparticlesglobal_p.h>
#include <QtQuickParticles/QtQuickParticles>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickParticles/private/qquickimageparticle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qurl.h>

//  QQuickImageParticle::ImageData::ImageData()
extern "C" Q_DECL_EXPORT
QQuickImageParticle::ImageData *ritual_ZN19QQuickImageParticle9ImageDataC1Ev() {
  return new QQuickImageParticle::ImageData();
}

//  reads the data member QUrl QQuickImageParticle::ImageData::source
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_19QQuickImageParticle9ImageData6source(
    QQuickImageParticle::ImageData *self) {
  return &self->source;
}

//  writes the data member QUrl QQuickImageParticle::ImageData::source
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickImageParticle9ImageData6source(
    QQuickImageParticle::ImageData *self,
    const QUrl *value) {
  self->source = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickImageParticle::ImageData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickImageParticle_ImageData() {
  return new QMetaType(QMetaType::fromType<QQuickImageParticle::ImageData>());
}
