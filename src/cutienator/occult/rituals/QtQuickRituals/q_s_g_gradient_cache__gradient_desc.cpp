//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsggradientcache_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsggradientcache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  int QSGGradientCache::GradientDesc::compare(const GradientDesc &other)
//      const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QSGGradientCache12GradientDesc7compareERKS0_(
    const QSGGradientCache::GradientDesc *self,
    const QSGGradientCache::GradientDesc *other) {
  return self->compare(*other);
}

//  QSGGradientCache::GradientDesc::~GradientDesc()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGGradientCache12GradientDescD1Ev(
    QSGGradientCache::GradientDesc *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qpoint.h>

//  QSGGradientCache::GradientDesc::GradientDesc()
extern "C" Q_DECL_EXPORT
QSGGradientCache::GradientDesc *ritual_ZN16QSGGradientCache12GradientDescC1Ev() {
  return new QSGGradientCache::GradientDesc();
}

//  QSGGradientCache::GradientDesc::GradientDesc(const
//      QSGGradientCache::GradientDesc &other)
extern "C" Q_DECL_EXPORT
QSGGradientCache::GradientDesc *ritual_ZN16QSGGradientCache12GradientDescC1ERKS0_(
    const QSGGradientCache::GradientDesc *other) {
  return new QSGGradientCache::GradientDesc(*other);
}

//  reads the data member QGradient::Spread
//      QSGGradientCache::GradientDesc::spread
extern "C" Q_DECL_EXPORT
QGradient::Spread ritual_get_16QSGGradientCache12GradientDesc6spread(
    QSGGradientCache::GradientDesc *self) {
  return self->spread;
}

//  writes the data member QGradient::Spread
//      QSGGradientCache::GradientDesc::spread
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGGradientCache12GradientDesc6spread(
    QSGGradientCache::GradientDesc *self,
    QGradient::Spread value) {
  self->spread = value;
}

//  reads the data member QPointF QSGGradientCache::GradientDesc::a
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_16QSGGradientCache12GradientDesc1a(
    QSGGradientCache::GradientDesc *self) {
  return &self->a;
}

//  writes the data member QPointF QSGGradientCache::GradientDesc::a
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGGradientCache12GradientDesc1a(
    QSGGradientCache::GradientDesc *self,
    const QPointF *value) {
  self->a = *value;
}

//  reads the data member QPointF QSGGradientCache::GradientDesc::b
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_16QSGGradientCache12GradientDesc1b(
    QSGGradientCache::GradientDesc *self) {
  return &self->b;
}

//  writes the data member QPointF QSGGradientCache::GradientDesc::b
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGGradientCache12GradientDesc1b(
    QSGGradientCache::GradientDesc *self,
    const QPointF *value) {
  self->b = *value;
}

//  reads the data member qreal QSGGradientCache::GradientDesc::v0
extern "C" Q_DECL_EXPORT
qreal ritual_get_16QSGGradientCache12GradientDesc2v0(
    QSGGradientCache::GradientDesc *self) {
  return self->v0;
}

//  writes the data member qreal QSGGradientCache::GradientDesc::v0
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGGradientCache12GradientDesc2v0(
    QSGGradientCache::GradientDesc *self,
    qreal value) {
  self->v0 = value;
}

//  reads the data member qreal QSGGradientCache::GradientDesc::v1
extern "C" Q_DECL_EXPORT
qreal ritual_get_16QSGGradientCache12GradientDesc2v1(
    QSGGradientCache::GradientDesc *self) {
  return self->v1;
}

//  writes the data member qreal QSGGradientCache::GradientDesc::v1
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGGradientCache12GradientDesc2v1(
    QSGGradientCache::GradientDesc *self,
    qreal value) {
  self->v1 = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGGradientCache::GradientDesc, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGGradientCache_GradientDesc() {
  return new QMetaType(QMetaType::fromType<QSGGradientCache::GradientDesc>());
}
