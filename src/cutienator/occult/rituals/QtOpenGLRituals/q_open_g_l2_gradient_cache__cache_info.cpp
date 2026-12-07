//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/6.12.0/QtOpenGL/private/qopenglgradientcache_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtOpenGL/QtOpenGL>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtOpenGL/private/qopenglgradientcache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/QGradientStops>

//  QOpenGL2GradientCache::CacheInfo::CacheInfo(QGradientStops s, qreal op,
//      QGradient::InterpolationMode mode)
extern "C" Q_DECL_EXPORT
QOpenGL2GradientCache::CacheInfo *ritual_ZN21QOpenGL2GradientCache9CacheInfoC1E5QListISt4pairId6QColorEEdN9QGradient17InterpolationModeE(
    const QGradientStops *s,
    qreal op,
    QGradient::InterpolationMode mode) {
  return new QOpenGL2GradientCache::CacheInfo(*s, op, mode);
}

//  reads the data member GLuint QOpenGL2GradientCache::CacheInfo::texId
extern "C" Q_DECL_EXPORT
GLuint ritual_get_21QOpenGL2GradientCache9CacheInfo5texId(
    QOpenGL2GradientCache::CacheInfo *self) {
  return self->texId;
}

//  writes the data member GLuint QOpenGL2GradientCache::CacheInfo::texId
extern "C" Q_DECL_EXPORT
void ritual_set_21QOpenGL2GradientCache9CacheInfo5texId(
    QOpenGL2GradientCache::CacheInfo *self,
    GLuint value) {
  self->texId = value;
}

//  reads the data member qreal QOpenGL2GradientCache::CacheInfo::opacity
extern "C" Q_DECL_EXPORT
qreal ritual_get_21QOpenGL2GradientCache9CacheInfo7opacity(
    QOpenGL2GradientCache::CacheInfo *self) {
  return self->opacity;
}

//  writes the data member qreal QOpenGL2GradientCache::CacheInfo::opacity
extern "C" Q_DECL_EXPORT
void ritual_set_21QOpenGL2GradientCache9CacheInfo7opacity(
    QOpenGL2GradientCache::CacheInfo *self,
    qreal value) {
  self->opacity = value;
}

//  reads the data member QGradient::InterpolationMode
//      QOpenGL2GradientCache::CacheInfo::interpolationMode
extern "C" Q_DECL_EXPORT
QGradient::InterpolationMode ritual_get_21QOpenGL2GradientCache9CacheInfo17interpolationMode(
    QOpenGL2GradientCache::CacheInfo *self) {
  return self->interpolationMode;
}

//  writes the data member QGradient::InterpolationMode
//      QOpenGL2GradientCache::CacheInfo::interpolationMode
extern "C" Q_DECL_EXPORT
void ritual_set_21QOpenGL2GradientCache9CacheInfo17interpolationMode(
    QOpenGL2GradientCache::CacheInfo *self,
    QGradient::InterpolationMode value) {
  self->interpolationMode = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QOpenGL2GradientCache::CacheInfo::~CacheInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QOpenGL2GradientCache9CacheInfoD1Ev(
    QOpenGL2GradientCache::CacheInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QOpenGL2GradientCache::CacheInfo, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGL2GradientCache_CacheInfo() {
  return new QMetaType(QMetaType::fromType<QOpenGL2GradientCache::CacheInfo>());
}
