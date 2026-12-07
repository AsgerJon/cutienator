//  Written by dev_tooling.RitualGenerator from the records of QtQuickParticl
//  es/6.12.0/QtQuickParticles/private/qquickparticlesystem_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/qset.h>
#include <iterator>
#include <QtQuickParticles/private/qtquickparticlesglobal_p.h>
#include <QtQuickParticles/QtQuickParticles>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickParticles/private/qquickparticlesystem_p.h>
#include <QtQuickParticles/private/qquickv4particledata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>

//  void QQuickParticleData::setInstantaneousAX(float ax,
//      QQuickParticleSystem *particleSystem)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickParticleData18setInstantaneousAXEfP20QQuickParticleSystem(
    QQuickParticleData *self,
    float ax,
    QQuickParticleSystem *particleSystem) {
  self->setInstantaneousAX(ax, particleSystem);
}

//  void QQuickParticleData::setInstantaneousVX(float vx,
//      QQuickParticleSystem *particleSystem)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickParticleData18setInstantaneousVXEfP20QQuickParticleSystem(
    QQuickParticleData *self,
    float vx,
    QQuickParticleSystem *particleSystem) {
  self->setInstantaneousVX(vx, particleSystem);
}

//  void QQuickParticleData::setInstantaneousX(float x, QQuickParticleSystem
//      *particleSystem)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickParticleData17setInstantaneousXEfP20QQuickParticleSystem(
    QQuickParticleData *self,
    float x,
    QQuickParticleSystem *particleSystem) {
  self->setInstantaneousX(x, particleSystem);
}

//  void QQuickParticleData::setInstantaneousAY(float ay,
//      QQuickParticleSystem *particleSystem)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickParticleData18setInstantaneousAYEfP20QQuickParticleSystem(
    QQuickParticleData *self,
    float ay,
    QQuickParticleSystem *particleSystem) {
  self->setInstantaneousAY(ay, particleSystem);
}

//  void QQuickParticleData::setInstantaneousVY(float vy,
//      QQuickParticleSystem *particleSystem)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickParticleData18setInstantaneousVYEfP20QQuickParticleSystem(
    QQuickParticleData *self,
    float vy,
    QQuickParticleSystem *particleSystem) {
  self->setInstantaneousVY(vy, particleSystem);
}

//  void QQuickParticleData::setInstantaneousY(float y, QQuickParticleSystem
//      *particleSystem)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickParticleData17setInstantaneousYEfP20QQuickParticleSystem(
    QQuickParticleData *self,
    float y,
    QQuickParticleSystem *particleSystem) {
  self->setInstantaneousY(y, particleSystem);
}

//  float QQuickParticleData::curX(QQuickParticleSystem *particleSystem)
//      const
extern "C" Q_DECL_EXPORT
float ritual_ZNK18QQuickParticleData4curXEP20QQuickParticleSystem(
    const QQuickParticleData *self,
    QQuickParticleSystem *particleSystem) {
  return self->curX(particleSystem);
}

//  float QQuickParticleData::curVX(QQuickParticleSystem *particleSystem)
//      const
extern "C" Q_DECL_EXPORT
float ritual_ZNK18QQuickParticleData5curVXEP20QQuickParticleSystem(
    const QQuickParticleData *self,
    QQuickParticleSystem *particleSystem) {
  return self->curVX(particleSystem);
}

//  float QQuickParticleData::curAX() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK18QQuickParticleData5curAXEv(
    const QQuickParticleData *self) {
  return self->curAX();
}

//  float QQuickParticleData::curAX(QQuickParticleSystem *a0) const
extern "C" Q_DECL_EXPORT
float ritual_ZNK18QQuickParticleData5curAXEP20QQuickParticleSystem(
    const QQuickParticleData *self,
    QQuickParticleSystem *a0) {
  return self->curAX(a0);
}

//  float QQuickParticleData::curY(QQuickParticleSystem *particleSystem)
//      const
extern "C" Q_DECL_EXPORT
float ritual_ZNK18QQuickParticleData4curYEP20QQuickParticleSystem(
    const QQuickParticleData *self,
    QQuickParticleSystem *particleSystem) {
  return self->curY(particleSystem);
}

//  float QQuickParticleData::curVY(QQuickParticleSystem *particleSystem)
//      const
extern "C" Q_DECL_EXPORT
float ritual_ZNK18QQuickParticleData5curVYEP20QQuickParticleSystem(
    const QQuickParticleData *self,
    QQuickParticleSystem *particleSystem) {
  return self->curVY(particleSystem);
}

//  float QQuickParticleData::curAY() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK18QQuickParticleData5curAYEv(
    const QQuickParticleData *self) {
  return self->curAY();
}

//  float QQuickParticleData::curAY(QQuickParticleSystem *a0) const
extern "C" Q_DECL_EXPORT
float ritual_ZNK18QQuickParticleData5curAYEP20QQuickParticleSystem(
    const QQuickParticleData *self,
    QQuickParticleSystem *a0) {
  return self->curAY(a0);
}

//  void QQuickParticleData::debugDump(QQuickParticleSystem *particleSystem)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK18QQuickParticleData9debugDumpEP20QQuickParticleSystem(
    const QQuickParticleData *self,
    QQuickParticleSystem *particleSystem) {
  self->debugDump(particleSystem);
}

//  bool QQuickParticleData::stillAlive(QQuickParticleSystem *particleSystem)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QQuickParticleData10stillAliveEP20QQuickParticleSystem(
    const QQuickParticleData *self,
    QQuickParticleSystem *particleSystem) {
  return self->stillAlive(particleSystem);
}

//  bool QQuickParticleData::alive(QQuickParticleSystem *particleSystem)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QQuickParticleData5aliveEP20QQuickParticleSystem(
    const QQuickParticleData *self,
    QQuickParticleSystem *particleSystem) {
  return self->alive(particleSystem);
}

//  float QQuickParticleData::lifeLeft(QQuickParticleSystem *particleSystem)
//      const
extern "C" Q_DECL_EXPORT
float ritual_ZNK18QQuickParticleData8lifeLeftEP20QQuickParticleSystem(
    const QQuickParticleData *self,
    QQuickParticleSystem *particleSystem) {
  return self->lifeLeft(particleSystem);
}

//  float QQuickParticleData::curSize(QQuickParticleSystem *particleSystem)
//      const
extern "C" Q_DECL_EXPORT
float ritual_ZNK18QQuickParticleData7curSizeEP20QQuickParticleSystem(
    const QQuickParticleData *self,
    QQuickParticleSystem *particleSystem) {
  return self->curSize(particleSystem);
}

//  QQuickV4ParticleData QQuickParticleData::v4Value(QQuickParticleSystem
//      *particleSystem)
extern "C" Q_DECL_EXPORT
QQuickV4ParticleData *ritual_ZN18QQuickParticleData7v4ValueEP20QQuickParticleSystem(
    QQuickParticleData *self,
    QQuickParticleSystem *particleSystem) {
  return new QQuickV4ParticleData(self->v4Value(particleSystem));
}

//  void QQuickParticleData::extendLife(float time, QQuickParticleSystem
//      *particleSystem)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickParticleData10extendLifeEfP20QQuickParticleSystem(
    QQuickParticleData *self,
    float time,
    QQuickParticleSystem *particleSystem) {
  self->extendLife(time, particleSystem);
}

//  float QQuickParticleData::EPSILON()
extern "C" Q_DECL_EXPORT
float ritual_ZN18QQuickParticleData7EPSILONEv() {
  return QQuickParticleData::EPSILON();
}

//  QQuickParticleData::~QQuickParticleData()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickParticleDataD1Ev(QQuickParticleData *self) {
  delete self;
}

//  QList<QQuickParticleData *>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuickParticleData *> *ritual_list_make_QQuickParticleData_ptr() {
  return new QList<QQuickParticleData *>();
}

//  void QList<QQuickParticleData *>::append(const QQuickParticleData *
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuickParticleData_ptr(
    QList<QQuickParticleData *> *self,
    QQuickParticleData *element) {
  self->append(element);
}

//  qsizetype QList<QQuickParticleData *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuickParticleData_ptr(
    const QList<QQuickParticleData *> *self) {
  return self->size();
}

//  const QQuickParticleData * &QList<QQuickParticleData *>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QQuickParticleData *ritual_list_at_QQuickParticleData_ptr(
    const QList<QQuickParticleData *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QQuickParticleData *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuickParticleData_ptr(
    QList<QQuickParticleData *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickParticleData::QQuickParticleData()
extern "C" Q_DECL_EXPORT
QQuickParticleData *ritual_ZN18QQuickParticleDataC1Ev() {
  return new QQuickParticleData();
}

//  QQuickParticleData::QQuickParticleData(const QQuickParticleData &other)
extern "C" Q_DECL_EXPORT
QQuickParticleData *ritual_ZN18QQuickParticleDataC1ERKS_(
    const QQuickParticleData *other) {
  return new QQuickParticleData(*other);
}

//  reads the data member int QQuickParticleData::index
extern "C" Q_DECL_EXPORT
int ritual_get_18QQuickParticleData5index(QQuickParticleData *self) {
  return self->index;
}

//  writes the data member int QQuickParticleData::index
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickParticleData5index(
    QQuickParticleData *self,
    int value) {
  self->index = value;
}

//  reads the data member int QQuickParticleData::systemIndex
extern "C" Q_DECL_EXPORT
int ritual_get_18QQuickParticleData11systemIndex(QQuickParticleData *self) {
  return self->systemIndex;
}

//  writes the data member int QQuickParticleData::systemIndex
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickParticleData11systemIndex(
    QQuickParticleData *self,
    int value) {
  self->systemIndex = value;
}

//  reads the data member float QQuickParticleData::x
extern "C" Q_DECL_EXPORT
float ritual_get_18QQuickParticleData1x(QQuickParticleData *self) {
  return self->x;
}

//  writes the data member float QQuickParticleData::x
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickParticleData1x(
    QQuickParticleData *self,
    float value) {
  self->x = value;
}

//  reads the data member float QQuickParticleData::y
extern "C" Q_DECL_EXPORT
float ritual_get_18QQuickParticleData1y(QQuickParticleData *self) {
  return self->y;
}

//  writes the data member float QQuickParticleData::y
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickParticleData1y(
    QQuickParticleData *self,
    float value) {
  self->y = value;
}

//  reads the data member float QQuickParticleData::t
extern "C" Q_DECL_EXPORT
float ritual_get_18QQuickParticleData1t(QQuickParticleData *self) {
  return self->t;
}

//  writes the data member float QQuickParticleData::t
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickParticleData1t(
    QQuickParticleData *self,
    float value) {
  self->t = value;
}

//  reads the data member float QQuickParticleData::lifeSpan
extern "C" Q_DECL_EXPORT
float ritual_get_18QQuickParticleData8lifeSpan(QQuickParticleData *self) {
  return self->lifeSpan;
}

//  writes the data member float QQuickParticleData::lifeSpan
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickParticleData8lifeSpan(
    QQuickParticleData *self,
    float value) {
  self->lifeSpan = value;
}

//  reads the data member float QQuickParticleData::size
extern "C" Q_DECL_EXPORT
float ritual_get_18QQuickParticleData4size(QQuickParticleData *self) {
  return self->size;
}

//  writes the data member float QQuickParticleData::size
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickParticleData4size(
    QQuickParticleData *self,
    float value) {
  self->size = value;
}

//  reads the data member float QQuickParticleData::endSize
extern "C" Q_DECL_EXPORT
float ritual_get_18QQuickParticleData7endSize(QQuickParticleData *self) {
  return self->endSize;
}

//  writes the data member float QQuickParticleData::endSize
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickParticleData7endSize(
    QQuickParticleData *self,
    float value) {
  self->endSize = value;
}

//  reads the data member float QQuickParticleData::vx
extern "C" Q_DECL_EXPORT
float ritual_get_18QQuickParticleData2vx(QQuickParticleData *self) {
  return self->vx;
}

//  writes the data member float QQuickParticleData::vx
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickParticleData2vx(
    QQuickParticleData *self,
    float value) {
  self->vx = value;
}

//  reads the data member float QQuickParticleData::vy
extern "C" Q_DECL_EXPORT
float ritual_get_18QQuickParticleData2vy(QQuickParticleData *self) {
  return self->vy;
}

//  writes the data member float QQuickParticleData::vy
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickParticleData2vy(
    QQuickParticleData *self,
    float value) {
  self->vy = value;
}

//  reads the data member float QQuickParticleData::ax
extern "C" Q_DECL_EXPORT
float ritual_get_18QQuickParticleData2ax(QQuickParticleData *self) {
  return self->ax;
}

//  writes the data member float QQuickParticleData::ax
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickParticleData2ax(
    QQuickParticleData *self,
    float value) {
  self->ax = value;
}

//  reads the data member float QQuickParticleData::ay
extern "C" Q_DECL_EXPORT
float ritual_get_18QQuickParticleData2ay(QQuickParticleData *self) {
  return self->ay;
}

//  writes the data member float QQuickParticleData::ay
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickParticleData2ay(
    QQuickParticleData *self,
    float value) {
  self->ay = value;
}

//  reads the data member Color4ub QQuickParticleData::color
extern "C" Q_DECL_EXPORT
Color4ub *ritual_get_18QQuickParticleData5color(QQuickParticleData *self) {
  return &self->color;
}

//  writes the data member Color4ub QQuickParticleData::color
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickParticleData5color(
    QQuickParticleData *self,
    const Color4ub *value) {
  self->color = *value;
}

//  reads the data member float QQuickParticleData::xx
extern "C" Q_DECL_EXPORT
float ritual_get_18QQuickParticleData2xx(QQuickParticleData *self) {
  return self->xx;
}

//  writes the data member float QQuickParticleData::xx
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickParticleData2xx(
    QQuickParticleData *self,
    float value) {
  self->xx = value;
}

//  reads the data member float QQuickParticleData::xy
extern "C" Q_DECL_EXPORT
float ritual_get_18QQuickParticleData2xy(QQuickParticleData *self) {
  return self->xy;
}

//  writes the data member float QQuickParticleData::xy
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickParticleData2xy(
    QQuickParticleData *self,
    float value) {
  self->xy = value;
}

//  reads the data member float QQuickParticleData::yx
extern "C" Q_DECL_EXPORT
float ritual_get_18QQuickParticleData2yx(QQuickParticleData *self) {
  return self->yx;
}

//  writes the data member float QQuickParticleData::yx
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickParticleData2yx(
    QQuickParticleData *self,
    float value) {
  self->yx = value;
}

//  reads the data member float QQuickParticleData::yy
extern "C" Q_DECL_EXPORT
float ritual_get_18QQuickParticleData2yy(QQuickParticleData *self) {
  return self->yy;
}

//  writes the data member float QQuickParticleData::yy
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickParticleData2yy(
    QQuickParticleData *self,
    float value) {
  self->yy = value;
}

//  reads the data member float QQuickParticleData::rotation
extern "C" Q_DECL_EXPORT
float ritual_get_18QQuickParticleData8rotation(QQuickParticleData *self) {
  return self->rotation;
}

//  writes the data member float QQuickParticleData::rotation
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickParticleData8rotation(
    QQuickParticleData *self,
    float value) {
  self->rotation = value;
}

//  reads the data member float QQuickParticleData::rotationVelocity
extern "C" Q_DECL_EXPORT
float ritual_get_18QQuickParticleData16rotationVelocity(
    QQuickParticleData *self) {
  return self->rotationVelocity;
}

//  writes the data member float QQuickParticleData::rotationVelocity
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickParticleData16rotationVelocity(
    QQuickParticleData *self,
    float value) {
  self->rotationVelocity = value;
}

//  reads the data member uchar QQuickParticleData::autoRotate
extern "C" Q_DECL_EXPORT
uchar ritual_get_18QQuickParticleData10autoRotate(QQuickParticleData *self) {
  return self->autoRotate;
}

//  writes the data member uchar QQuickParticleData::autoRotate
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickParticleData10autoRotate(
    QQuickParticleData *self,
    uchar value) {
  self->autoRotate = value;
}

//  reads the data member float QQuickParticleData::animIdx
extern "C" Q_DECL_EXPORT
float ritual_get_18QQuickParticleData7animIdx(QQuickParticleData *self) {
  return self->animIdx;
}

//  writes the data member float QQuickParticleData::animIdx
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickParticleData7animIdx(
    QQuickParticleData *self,
    float value) {
  self->animIdx = value;
}

//  reads the data member float QQuickParticleData::frameDuration
extern "C" Q_DECL_EXPORT
float ritual_get_18QQuickParticleData13frameDuration(
    QQuickParticleData *self) {
  return self->frameDuration;
}

//  writes the data member float QQuickParticleData::frameDuration
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickParticleData13frameDuration(
    QQuickParticleData *self,
    float value) {
  self->frameDuration = value;
}

//  reads the data member float QQuickParticleData::frameAt
extern "C" Q_DECL_EXPORT
float ritual_get_18QQuickParticleData7frameAt(QQuickParticleData *self) {
  return self->frameAt;
}

//  writes the data member float QQuickParticleData::frameAt
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickParticleData7frameAt(
    QQuickParticleData *self,
    float value) {
  self->frameAt = value;
}

//  reads the data member float QQuickParticleData::frameCount
extern "C" Q_DECL_EXPORT
float ritual_get_18QQuickParticleData10frameCount(QQuickParticleData *self) {
  return self->frameCount;
}

//  writes the data member float QQuickParticleData::frameCount
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickParticleData10frameCount(
    QQuickParticleData *self,
    float value) {
  self->frameCount = value;
}

//  reads the data member float QQuickParticleData::animT
extern "C" Q_DECL_EXPORT
float ritual_get_18QQuickParticleData5animT(QQuickParticleData *self) {
  return self->animT;
}

//  writes the data member float QQuickParticleData::animT
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickParticleData5animT(
    QQuickParticleData *self,
    float value) {
  self->animT = value;
}

//  reads the data member float QQuickParticleData::animX
extern "C" Q_DECL_EXPORT
float ritual_get_18QQuickParticleData5animX(QQuickParticleData *self) {
  return self->animX;
}

//  writes the data member float QQuickParticleData::animX
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickParticleData5animX(
    QQuickParticleData *self,
    float value) {
  self->animX = value;
}

//  reads the data member float QQuickParticleData::animY
extern "C" Q_DECL_EXPORT
float ritual_get_18QQuickParticleData5animY(QQuickParticleData *self) {
  return self->animY;
}

//  writes the data member float QQuickParticleData::animY
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickParticleData5animY(
    QQuickParticleData *self,
    float value) {
  self->animY = value;
}

//  reads the data member float QQuickParticleData::animWidth
extern "C" Q_DECL_EXPORT
float ritual_get_18QQuickParticleData9animWidth(QQuickParticleData *self) {
  return self->animWidth;
}

//  writes the data member float QQuickParticleData::animWidth
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickParticleData9animWidth(
    QQuickParticleData *self,
    float value) {
  self->animWidth = value;
}

//  reads the data member float QQuickParticleData::animHeight
extern "C" Q_DECL_EXPORT
float ritual_get_18QQuickParticleData10animHeight(QQuickParticleData *self) {
  return self->animHeight;
}

//  writes the data member float QQuickParticleData::animHeight
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickParticleData10animHeight(
    QQuickParticleData *self,
    float value) {
  self->animHeight = value;
}

//  reads the data member QQuickParticleGroupData::ID
//      QQuickParticleData::groupId
extern "C" Q_DECL_EXPORT
QQuickParticleGroupData::ID ritual_get_18QQuickParticleData7groupId(
    QQuickParticleData *self) {
  return self->groupId;
}

//  writes the data member QQuickParticleGroupData::ID
//      QQuickParticleData::groupId
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickParticleData7groupId(
    QQuickParticleData *self,
    QQuickParticleGroupData::ID value) {
  self->groupId = value;
}

//  reads the data member QQuickImageParticle *
//      QQuickParticleData::colorOwner
extern "C" Q_DECL_EXPORT
QQuickImageParticle *ritual_get_18QQuickParticleData10colorOwner(
    QQuickParticleData *self) {
  return self->colorOwner;
}

//  writes the data member QQuickImageParticle *
//      QQuickParticleData::colorOwner
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickParticleData10colorOwner(
    QQuickParticleData *self,
    QQuickImageParticle *value) {
  self->colorOwner = value;
}

//  reads the data member QQuickImageParticle *
//      QQuickParticleData::rotationOwner
extern "C" Q_DECL_EXPORT
QQuickImageParticle *ritual_get_18QQuickParticleData13rotationOwner(
    QQuickParticleData *self) {
  return self->rotationOwner;
}

//  writes the data member QQuickImageParticle *
//      QQuickParticleData::rotationOwner
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickParticleData13rotationOwner(
    QQuickParticleData *self,
    QQuickImageParticle *value) {
  self->rotationOwner = value;
}

//  reads the data member QQuickImageParticle *
//      QQuickParticleData::deformationOwner
extern "C" Q_DECL_EXPORT
QQuickImageParticle *ritual_get_18QQuickParticleData16deformationOwner(
    QQuickParticleData *self) {
  return self->deformationOwner;
}

//  writes the data member QQuickImageParticle *
//      QQuickParticleData::deformationOwner
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickParticleData16deformationOwner(
    QQuickParticleData *self,
    QQuickImageParticle *value) {
  self->deformationOwner = value;
}

//  reads the data member QQuickImageParticle *
//      QQuickParticleData::animationOwner
extern "C" Q_DECL_EXPORT
QQuickImageParticle *ritual_get_18QQuickParticleData14animationOwner(
    QQuickParticleData *self) {
  return self->animationOwner;
}

//  writes the data member QQuickImageParticle *
//      QQuickParticleData::animationOwner
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickParticleData14animationOwner(
    QQuickParticleData *self,
    QQuickImageParticle *value) {
  self->animationOwner = value;
}

//  reads the data member QQuickItem * QQuickParticleData::delegate
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_18QQuickParticleData8delegate(
    QQuickParticleData *self) {
  return self->delegate;
}

//  writes the data member QQuickItem * QQuickParticleData::delegate
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickParticleData8delegate(
    QQuickParticleData *self,
    QQuickItem *value) {
  self->delegate = value;
}

//  reads the data member float QQuickParticleData::update
extern "C" Q_DECL_EXPORT
float ritual_get_18QQuickParticleData6update(QQuickParticleData *self) {
  return self->update;
}

//  writes the data member float QQuickParticleData::update
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickParticleData6update(
    QQuickParticleData *self,
    float value) {
  self->update = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSet<QQuickParticleData *>::QSet()
extern "C" Q_DECL_EXPORT
QSet<QQuickParticleData *> *ritual_qset_make_QQuickParticleData_ptr() {
  return new QSet<QQuickParticleData *>();
}

//  void QSet<QQuickParticleData *>::insert(const QQuickParticleData *
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_qset_add_QQuickParticleData_ptr(
    QSet<QQuickParticleData *> *self,
    QQuickParticleData *element) {
  self->insert(element);
}

//  qsizetype QSet<QQuickParticleData *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_qset_size_QQuickParticleData_ptr(
    const QSet<QQuickParticleData *> *self) {
  return self->size();
}

//  const QQuickParticleData * &QSet<QQuickParticleData
//      *>::const_iterator::operator*() const
extern "C" Q_DECL_EXPORT
QQuickParticleData *ritual_qset_at_QQuickParticleData_ptr(
    const QSet<QQuickParticleData *> *self,
    long long index) {
  return *std::next(self->cbegin(), index);
}

//  QSet<QQuickParticleData *>::~QSet()
extern "C" Q_DECL_EXPORT
void ritual_qset_drop_QQuickParticleData_ptr(
    QSet<QQuickParticleData *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickParticleData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickParticleData() {
  return new QMetaType(QMetaType::fromType<QQuickParticleData>());
}

//  the QMetaType of QSet<QQuickParticleData *>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_qset_meta_type_QQuickParticleData_ptr() {
  return new QMetaType(QMetaType::fromType<QSet<QQuickParticleData *>>());
}

//  the QMetaSequence of QSet<QQuickParticleData *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_qset_meta_sequence_QQuickParticleData_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QSet<QQuickParticleData *>>());
}

//  the QMetaType of QList<QQuickParticleData *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQuickParticleData_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QQuickParticleData *>>());
}

//  the QMetaSequence of QList<QQuickParticleData *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQuickParticleData_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQuickParticleData *>>());
}
