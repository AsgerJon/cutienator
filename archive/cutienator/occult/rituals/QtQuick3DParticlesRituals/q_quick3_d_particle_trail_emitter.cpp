//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DParti
//  cles/6.12.0/QtQuick3DParticles/private/qquick3dparticletrailemitter_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DParticles/private/qtquick3dparticlesglobal_p.h>
#include <QtQuick3DParticles/QtQuick3DParticles>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DParticles/private/qquick3dparticletrailemitter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGui/qvectornd.h>

//  const QMetaObject *QQuick3DParticleTrailEmitter::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK28QQuick3DParticleTrailEmitter10metaObjectEv(
    const QQuick3DParticleTrailEmitter *self) {
  return self->metaObject();
}

//  void *QQuick3DParticleTrailEmitter::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN28QQuick3DParticleTrailEmitter11qt_metacastEPKc(
    QQuick3DParticleTrailEmitter *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuick3DParticleTrailEmitter::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN28QQuick3DParticleTrailEmitter11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuick3DParticleTrailEmitter *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuick3DParticleTrailEmitter::tr(const char *s, const char *c,
//      int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN28QQuick3DParticleTrailEmitter2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuick3DParticleTrailEmitter::tr(s, c, n));
}

//  QQuick3DParticleTrailEmitter::QQuick3DParticleTrailEmitter(QQuick3DNode
//      *parent)
extern "C" Q_DECL_EXPORT
QQuick3DParticleTrailEmitter *ritual_ZN28QQuick3DParticleTrailEmitterC1EP12QQuick3DNode(
    QQuick3DNode *parent) {
  return new QQuick3DParticleTrailEmitter(parent);
}

//  QQuick3DParticle *QQuick3DParticleTrailEmitter::follow() const
extern "C" Q_DECL_EXPORT
QQuick3DParticle *ritual_ZNK28QQuick3DParticleTrailEmitter6followEv(
    const QQuick3DParticleTrailEmitter *self) {
  return self->follow();
}

//  void QQuick3DParticleTrailEmitter::burst(int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuick3DParticleTrailEmitter5burstEi(
    QQuick3DParticleTrailEmitter *self,
    int count) {
  self->burst(count);
}

//  void QQuick3DParticleTrailEmitter::setFollow(QQuick3DParticle *follow)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuick3DParticleTrailEmitter9setFollowEP16QQuick3DParticle(
    QQuick3DParticleTrailEmitter *self,
    QQuick3DParticle *follow) {
  self->setFollow(follow);
}

//  void QQuick3DParticleTrailEmitter::followChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuick3DParticleTrailEmitter13followChangedEv(
    QQuick3DParticleTrailEmitter *self) {
  self->followChanged();
}

//  void QQuick3DParticleTrailEmitter::emitTrailParticles(const QVector3D
//      &centerPos, int emitAmount, int triggerType, const QVector3D &normal,
//      const QVector3D &velocity)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuick3DParticleTrailEmitter18emitTrailParticlesERK9QVector3DiiS2_S2_(
    QQuick3DParticleTrailEmitter *self,
    const QVector3D *centerPos,
    int emitAmount,
    int triggerType,
    const QVector3D *normal,
    const QVector3D *velocity) {
  self->emitTrailParticles(
      *centerPos,
      emitAmount,
      triggerType,
      *normal,
      *velocity);
}

//  bool QQuick3DParticleTrailEmitter::hasBursts() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK28QQuick3DParticleTrailEmitter9hasBurstsEv(
    const QQuick3DParticleTrailEmitter *self) {
  return self->hasBursts();
}

//  void QQuick3DParticleTrailEmitter::clearBursts()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuick3DParticleTrailEmitter11clearBurstsEv(
    QQuick3DParticleTrailEmitter *self) {
  self->clearBursts();
}

//  void QQuick3DParticleTrailEmitter::burst(int count)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN28QQuick3DParticleTrailEmitter5burstEi(
    QQuick3DParticleTrailEmitter *self,
    int count) {
  self->QQuick3DParticleTrailEmitter::burst(count);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick3DParticles/private/qquick3dparticledata_p.h>
#include <QtCore/qlist.h>

//  reads the data member QQuick3DParticle *
//      QQuick3DParticleTrailEmitter::m_follow
extern "C" Q_DECL_EXPORT
QQuick3DParticle *ritual_get_28QQuick3DParticleTrailEmitter8m_follow(
    QQuick3DParticleTrailEmitter *self) {
  return self->m_follow;
}

//  writes the data member QQuick3DParticle *
//      QQuick3DParticleTrailEmitter::m_follow
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuick3DParticleTrailEmitter8m_follow(
    QQuick3DParticleTrailEmitter *self,
    QQuick3DParticle *value) {
  self->m_follow = value;
}

//  reads the data member QList<QQuick3DParticleEmitBurstData>
//      QQuick3DParticleTrailEmitter::m_bursts
extern "C" Q_DECL_EXPORT
QList<QQuick3DParticleEmitBurstData> *ritual_get_28QQuick3DParticleTrailEmitter8m_bursts(
    QQuick3DParticleTrailEmitter *self) {
  return &self->m_bursts;
}

//  writes the data member QList<QQuick3DParticleEmitBurstData>
//      QQuick3DParticleTrailEmitter::m_bursts
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuick3DParticleTrailEmitter8m_bursts(
    QQuick3DParticleTrailEmitter *self,
    const QList<QQuick3DParticleEmitBurstData> *value) {
  self->m_bursts = *value;
}

//  QList<QQuick3DParticleTrailEmitter *>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuick3DParticleTrailEmitter *> *ritual_list_make_QQuick3DParticleTrailEmitter_ptr() {
  return new QList<QQuick3DParticleTrailEmitter *>();
}

//  void QList<QQuick3DParticleTrailEmitter *>::append(const
//      QQuick3DParticleTrailEmitter * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuick3DParticleTrailEmitter_ptr(
    QList<QQuick3DParticleTrailEmitter *> *self,
    QQuick3DParticleTrailEmitter *element) {
  self->append(element);
}

//  qsizetype QList<QQuick3DParticleTrailEmitter *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuick3DParticleTrailEmitter_ptr(
    const QList<QQuick3DParticleTrailEmitter *> *self) {
  return self->size();
}

//  const QQuick3DParticleTrailEmitter * &QList<QQuick3DParticleTrailEmitter
//      *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQuick3DParticleTrailEmitter *ritual_list_at_QQuick3DParticleTrailEmitter_ptr(
    const QList<QQuick3DParticleTrailEmitter *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QQuick3DParticleTrailEmitter *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuick3DParticleTrailEmitter_ptr(
    QList<QQuick3DParticleTrailEmitter *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QList<QQuick3DParticleTrailEmitter *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQuick3DParticleTrailEmitter_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QQuick3DParticleTrailEmitter *>>());
}

//  the QMetaSequence of QList<QQuick3DParticleTrailEmitter *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQuick3DParticleTrailEmitter_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQuick3DParticleTrailEmitter *>>());
}
