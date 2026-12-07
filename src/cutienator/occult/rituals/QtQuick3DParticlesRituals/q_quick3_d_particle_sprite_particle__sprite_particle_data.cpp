//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DParti
//  cles/6.12.0/QtQuick3DParticles/private/qquick3dparticlespriteparticle_p.h
//  , Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DParticles/private/qtquick3dparticlesglobal_p.h>
#include <QtQuick3DParticles/QtQuick3DParticles>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DParticles/private/qquick3dparticlespriteparticle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuick3DParticleSpriteParticle::SpriteParticleData::~SpriteParticleData()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QQuick3DParticleSpriteParticle18SpriteParticleDataD1Ev(
    QQuick3DParticleSpriteParticle::SpriteParticleData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qvectornd.h>

//  QQuick3DParticleSpriteParticle::SpriteParticleData::SpriteParticleData()
extern "C" Q_DECL_EXPORT
QQuick3DParticleSpriteParticle::SpriteParticleData *ritual_ZN30QQuick3DParticleSpriteParticle18SpriteParticleDataC1Ev() {
  return new QQuick3DParticleSpriteParticle::SpriteParticleData();
}

//  QQuick3DParticleSpriteParticle::SpriteParticleData::SpriteParticleData(co
//      nst QQuick3DParticleSpriteParticle::SpriteParticleData &other)
extern "C" Q_DECL_EXPORT
QQuick3DParticleSpriteParticle::SpriteParticleData *ritual_ZN30QQuick3DParticleSpriteParticle18SpriteParticleDataC1ERKS0_(
    const QQuick3DParticleSpriteParticle::SpriteParticleData *other) {
  return new QQuick3DParticleSpriteParticle::SpriteParticleData(*other);
}

//  reads the data member QVector3D
//      QQuick3DParticleSpriteParticle::SpriteParticleData::position
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_30QQuick3DParticleSpriteParticle18SpriteParticleData8position(
    QQuick3DParticleSpriteParticle::SpriteParticleData *self) {
  return &self->position;
}

//  writes the data member QVector3D
//      QQuick3DParticleSpriteParticle::SpriteParticleData::position
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuick3DParticleSpriteParticle18SpriteParticleData8position(
    QQuick3DParticleSpriteParticle::SpriteParticleData *self,
    const QVector3D *value) {
  self->position = *value;
}

//  reads the data member QVector3D
//      QQuick3DParticleSpriteParticle::SpriteParticleData::rotation
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_30QQuick3DParticleSpriteParticle18SpriteParticleData8rotation(
    QQuick3DParticleSpriteParticle::SpriteParticleData *self) {
  return &self->rotation;
}

//  writes the data member QVector3D
//      QQuick3DParticleSpriteParticle::SpriteParticleData::rotation
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuick3DParticleSpriteParticle18SpriteParticleData8rotation(
    QQuick3DParticleSpriteParticle::SpriteParticleData *self,
    const QVector3D *value) {
  self->rotation = *value;
}

//  reads the data member QVector4D
//      QQuick3DParticleSpriteParticle::SpriteParticleData::color
extern "C" Q_DECL_EXPORT
QVector4D *ritual_get_30QQuick3DParticleSpriteParticle18SpriteParticleData5color(
    QQuick3DParticleSpriteParticle::SpriteParticleData *self) {
  return &self->color;
}

//  writes the data member QVector4D
//      QQuick3DParticleSpriteParticle::SpriteParticleData::color
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuick3DParticleSpriteParticle18SpriteParticleData5color(
    QQuick3DParticleSpriteParticle::SpriteParticleData *self,
    const QVector4D *value) {
  self->color = *value;
}

//  reads the data member float
//      QQuick3DParticleSpriteParticle::SpriteParticleData::size
extern "C" Q_DECL_EXPORT
float ritual_get_30QQuick3DParticleSpriteParticle18SpriteParticleData4size(
    QQuick3DParticleSpriteParticle::SpriteParticleData *self) {
  return self->size;
}

//  writes the data member float
//      QQuick3DParticleSpriteParticle::SpriteParticleData::size
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuick3DParticleSpriteParticle18SpriteParticleData4size(
    QQuick3DParticleSpriteParticle::SpriteParticleData *self,
    float value) {
  self->size = value;
}

//  reads the data member float
//      QQuick3DParticleSpriteParticle::SpriteParticleData::age
extern "C" Q_DECL_EXPORT
float ritual_get_30QQuick3DParticleSpriteParticle18SpriteParticleData3age(
    QQuick3DParticleSpriteParticle::SpriteParticleData *self) {
  return self->age;
}

//  writes the data member float
//      QQuick3DParticleSpriteParticle::SpriteParticleData::age
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuick3DParticleSpriteParticle18SpriteParticleData3age(
    QQuick3DParticleSpriteParticle::SpriteParticleData *self,
    float value) {
  self->age = value;
}

//  reads the data member float
//      QQuick3DParticleSpriteParticle::SpriteParticleData::animationFrame
extern "C" Q_DECL_EXPORT
float ritual_get_30QQuick3DParticleSpriteParticle18SpriteParticleData14animationFrame(
    QQuick3DParticleSpriteParticle::SpriteParticleData *self) {
  return self->animationFrame;
}

//  writes the data member float
//      QQuick3DParticleSpriteParticle::SpriteParticleData::animationFrame
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuick3DParticleSpriteParticle18SpriteParticleData14animationFrame(
    QQuick3DParticleSpriteParticle::SpriteParticleData *self,
    float value) {
  self->animationFrame = value;
}

//  reads the data member int
//      QQuick3DParticleSpriteParticle::SpriteParticleData::emitterIndex
extern "C" Q_DECL_EXPORT
int ritual_get_30QQuick3DParticleSpriteParticle18SpriteParticleData12emitterIndex(
    QQuick3DParticleSpriteParticle::SpriteParticleData *self) {
  return self->emitterIndex;
}

//  writes the data member int
//      QQuick3DParticleSpriteParticle::SpriteParticleData::emitterIndex
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuick3DParticleSpriteParticle18SpriteParticleData12emitterIndex(
    QQuick3DParticleSpriteParticle::SpriteParticleData *self,
    int value) {
  self->emitterIndex = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

//  QList<QQuick3DParticleSpriteParticle::SpriteParticleData>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuick3DParticleSpriteParticle::SpriteParticleData> *ritual_list_make_QQuick3DParticleSpriteParticle__SpriteParticleData() {
  return new QList<QQuick3DParticleSpriteParticle::SpriteParticleData>();
}

//  void
//      QList<QQuick3DParticleSpriteParticle::SpriteParticleData>::append(con
//      st QQuick3DParticleSpriteParticle::SpriteParticleData &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuick3DParticleSpriteParticle__SpriteParticleData(
    QList<QQuick3DParticleSpriteParticle::SpriteParticleData> *self,
    const QQuick3DParticleSpriteParticle::SpriteParticleData *element) {
  self->append(*element);
}

//  qsizetype
//      QList<QQuick3DParticleSpriteParticle::SpriteParticleData>::size()
//      const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuick3DParticleSpriteParticle__SpriteParticleData(
    const QList<QQuick3DParticleSpriteParticle::SpriteParticleData> *self) {
  return self->size();
}

//  const QQuick3DParticleSpriteParticle::SpriteParticleData
//      &QList<QQuick3DParticleSpriteParticle::SpriteParticleData>::at(qsizet
//      ype i) const
extern "C" Q_DECL_EXPORT
QQuick3DParticleSpriteParticle::SpriteParticleData *ritual_list_at_QQuick3DParticleSpriteParticle__SpriteParticleData(
    const QList<QQuick3DParticleSpriteParticle::SpriteParticleData> *self,
    long long index) {
  return new QQuick3DParticleSpriteParticle::SpriteParticleData(self->at(index));
}

//  QList<QQuick3DParticleSpriteParticle::SpriteParticleData>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuick3DParticleSpriteParticle__SpriteParticleData(
    QList<QQuick3DParticleSpriteParticle::SpriteParticleData> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuick3DParticleSpriteParticle::SpriteParticleData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuick3DParticleSpriteParticle_SpriteParticleData() {
  return new QMetaType(QMetaType::fromType<QQuick3DParticleSpriteParticle::SpriteParticleData>());
}

//  the QMetaType of
//      QList<QQuick3DParticleSpriteParticle::SpriteParticleData>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQuick3DParticleSpriteParticle__SpriteParticleData() {
  return new QMetaType(QMetaType::fromType<QList<QQuick3DParticleSpriteParticle::SpriteParticleData>>());
}

//  the QMetaSequence of
//      QList<QQuick3DParticleSpriteParticle::SpriteParticleData>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQuick3DParticleSpriteParticle__SpriteParticleData() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQuick3DParticleSpriteParticle::SpriteParticleData>>());
}
