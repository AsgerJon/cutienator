//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DParti
//  cles/6.12.0/QtQuick3DParticles/private/qquick3dparticlevectordirection_p.
//  h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DParticles/6.12.0/QtQuick3DParticles/private/qtquick3dparticlesglobal_p.h>
#include <QtQuick3DParticles/QtQuick3DParticles>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DParticles/6.12.0/QtQuick3DParticles/private/qquick3dparticlevectordirection_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGui/qvectornd.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DParticles/6.12.0/QtQuick3DParticles/private/qquick3dparticledata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  const QMetaObject *QQuick3DParticleVectorDirection::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK31QQuick3DParticleVectorDirection10metaObjectEv(
    const QQuick3DParticleVectorDirection *self) {
  return self->metaObject();
}

//  void *QQuick3DParticleVectorDirection::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN31QQuick3DParticleVectorDirection11qt_metacastEPKc(
    QQuick3DParticleVectorDirection *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuick3DParticleVectorDirection::qt_metacall(QMetaObject::Call a0,
//      int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN31QQuick3DParticleVectorDirection11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuick3DParticleVectorDirection *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuick3DParticleVectorDirection::tr(const char *s, const char *c,
//      int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN31QQuick3DParticleVectorDirection2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuick3DParticleVectorDirection::tr(s, c, n));
}

//  QQuick3DParticleVectorDirection::QQuick3DParticleVectorDirection(QObject
//      *parent)
extern "C" Q_DECL_EXPORT
QQuick3DParticleVectorDirection *ritual_ZN31QQuick3DParticleVectorDirectionC1EP7QObject(
    QObject *parent) {
  return new QQuick3DParticleVectorDirection(parent);
}

//  QVector3D QQuick3DParticleVectorDirection::direction() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK31QQuick3DParticleVectorDirection9directionEv(
    const QQuick3DParticleVectorDirection *self) {
  return new QVector3D(self->direction());
}

//  QVector3D QQuick3DParticleVectorDirection::directionVariation() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK31QQuick3DParticleVectorDirection18directionVariationEv(
    const QQuick3DParticleVectorDirection *self) {
  return new QVector3D(self->directionVariation());
}

//  bool QQuick3DParticleVectorDirection::normalized() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK31QQuick3DParticleVectorDirection10normalizedEv(
    const QQuick3DParticleVectorDirection *self) {
  return self->normalized();
}

//  void QQuick3DParticleVectorDirection::setDirection(const QVector3D
//      &direction)
extern "C" Q_DECL_EXPORT
void ritual_ZN31QQuick3DParticleVectorDirection12setDirectionERK9QVector3D(
    QQuick3DParticleVectorDirection *self,
    const QVector3D *direction) {
  self->setDirection(*direction);
}

//  void QQuick3DParticleVectorDirection::setDirectionVariation(const
//      QVector3D &directionVariation)
extern "C" Q_DECL_EXPORT
void ritual_ZN31QQuick3DParticleVectorDirection21setDirectionVariationERK9QVector3D(
    QQuick3DParticleVectorDirection *self,
    const QVector3D *directionVariation) {
  self->setDirectionVariation(*directionVariation);
}

//  void QQuick3DParticleVectorDirection::setNormalized(bool normalized)
extern "C" Q_DECL_EXPORT
void ritual_ZN31QQuick3DParticleVectorDirection13setNormalizedEb(
    QQuick3DParticleVectorDirection *self,
    bool normalized) {
  self->setNormalized(normalized);
}

//  void QQuick3DParticleVectorDirection::directionChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QQuick3DParticleVectorDirection16directionChangedEv(
    QQuick3DParticleVectorDirection *self) {
  self->directionChanged();
}

//  void QQuick3DParticleVectorDirection::directionVariationChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QQuick3DParticleVectorDirection25directionVariationChangedEv(
    QQuick3DParticleVectorDirection *self) {
  self->directionVariationChanged();
}

//  void QQuick3DParticleVectorDirection::normalizedChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QQuick3DParticleVectorDirection17normalizedChangedEv(
    QQuick3DParticleVectorDirection *self) {
  self->normalizedChanged();
}

//  QVector3D QQuick3DParticleVectorDirection::sample(const
//      QQuick3DParticleData &d)
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZN31QQuick3DParticleVectorDirection6sampleERK20QQuick3DParticleData(
    QQuick3DParticleVectorDirection *self,
    const QQuick3DParticleData *d) {
  return new QVector3D(self->sample(*d));
}

//  QVector3D QQuick3DParticleVectorDirection::sample(const
//      QQuick3DParticleData &d)
extern "C" Q_DECL_EXPORT
QVector3D *ritual_own_ZN31QQuick3DParticleVectorDirection6sampleERK20QQuick3DParticleData(
    QQuick3DParticleVectorDirection *self,
    const QQuick3DParticleData *d) {
  return new QVector3D(self->QQuick3DParticleVectorDirection::sample(*d));
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QVector3D
//      QQuick3DParticleVectorDirection::m_direction
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_31QQuick3DParticleVectorDirection11m_direction(
    QQuick3DParticleVectorDirection *self) {
  return &self->m_direction;
}

//  writes the data member QVector3D
//      QQuick3DParticleVectorDirection::m_direction
extern "C" Q_DECL_EXPORT
void ritual_set_31QQuick3DParticleVectorDirection11m_direction(
    QQuick3DParticleVectorDirection *self,
    const QVector3D *value) {
  self->m_direction = *value;
}

//  reads the data member QVector3D
//      QQuick3DParticleVectorDirection::m_directionVariation
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_31QQuick3DParticleVectorDirection20m_directionVariation(
    QQuick3DParticleVectorDirection *self) {
  return &self->m_directionVariation;
}

//  writes the data member QVector3D
//      QQuick3DParticleVectorDirection::m_directionVariation
extern "C" Q_DECL_EXPORT
void ritual_set_31QQuick3DParticleVectorDirection20m_directionVariation(
    QQuick3DParticleVectorDirection *self,
    const QVector3D *value) {
  self->m_directionVariation = *value;
}

//  reads the data member bool QQuick3DParticleVectorDirection::m_normalized
extern "C" Q_DECL_EXPORT
bool ritual_get_31QQuick3DParticleVectorDirection12m_normalized(
    QQuick3DParticleVectorDirection *self) {
  return self->m_normalized;
}

//  writes the data member bool QQuick3DParticleVectorDirection::m_normalized
extern "C" Q_DECL_EXPORT
void ritual_set_31QQuick3DParticleVectorDirection12m_normalized(
    QQuick3DParticleVectorDirection *self,
    bool value) {
  self->m_normalized = value;
}
