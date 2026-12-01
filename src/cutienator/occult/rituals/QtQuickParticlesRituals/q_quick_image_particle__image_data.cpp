//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickParticles/6.12.0/QtQuickParticles/private/qquickimageparticle_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuickParticles/6.12.0/QtQuickParticles/private/qtquickparticlesglobal_p.h>
#include <QtQuickParticles/QtQuickParticles>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickParticles/6.12.0/QtQuickParticles/private/qquickimageparticle_p.h>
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
