//  Written by dev_tooling.RitualGenerator from the records of QtQuickParticl
//  es/6.12.0/QtQuickParticles/private/qquickparticlesystem_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuickParticles/private/qtquickparticlesglobal_p.h>
#include <QtQuickParticles/QtQuickParticles>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickParticles/private/qquickparticlesystem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  QQuickParticleGroupData::QQuickParticleGroupData(const QString &name,
//      QQuickParticleSystem *sys)
extern "C" Q_DECL_EXPORT
QQuickParticleGroupData *ritual_ZN23QQuickParticleGroupDataC1ERK7QStringP20QQuickParticleSystem(
    const QString *name,
    QQuickParticleSystem *sys) {
  return new QQuickParticleGroupData(*name, sys);
}

//  QQuickParticleGroupData::~QQuickParticleGroupData()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickParticleGroupDataD1Ev(QQuickParticleGroupData *self) {
  delete self;
}

//  int QQuickParticleGroupData::size() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK23QQuickParticleGroupData4sizeEv(
    const QQuickParticleGroupData *self) {
  return self->size();
}

//  bool QQuickParticleGroupData::isActive()
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QQuickParticleGroupData8isActiveEv(
    QQuickParticleGroupData *self) {
  return self->isActive();
}

//  QString QQuickParticleGroupData::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK23QQuickParticleGroupData4nameEv(
    const QQuickParticleGroupData *self) {
  return new QString(self->name());
}

//  void QQuickParticleGroupData::setSize(int newSize)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickParticleGroupData7setSizeEi(
    QQuickParticleGroupData *self,
    int newSize) {
  self->setSize(newSize);
}

//  bool QQuickParticleGroupData::recycle()
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QQuickParticleGroupData7recycleEv(
    QQuickParticleGroupData *self) {
  return self->recycle();
}

//  void QQuickParticleGroupData::initList()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickParticleGroupData8initListEv(
    QQuickParticleGroupData *self) {
  self->initList();
}

//  void QQuickParticleGroupData::kill(QQuickParticleData *d)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickParticleGroupData4killEP18QQuickParticleData(
    QQuickParticleGroupData *self,
    QQuickParticleData *d) {
  self->kill(d);
}

//  QQuickParticleData *QQuickParticleGroupData::newDatum(bool
//      respectsLimits)
extern "C" Q_DECL_EXPORT
QQuickParticleData *ritual_ZN23QQuickParticleGroupData8newDatumEb(
    QQuickParticleGroupData *self,
    bool respectsLimits) {
  return self->newDatum(respectsLimits);
}

//  void QQuickParticleGroupData::prepareRecycler(QQuickParticleData *d)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickParticleGroupData15prepareRecyclerEP18QQuickParticleData(
    QQuickParticleGroupData *self,
    QQuickParticleData *d) {
  self->prepareRecycler(d);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QQuickParticleGroupData::QQuickParticleGroupData(const
//      QQuickParticleGroupData &other)
extern "C" Q_DECL_EXPORT
QQuickParticleGroupData *ritual_ZN23QQuickParticleGroupDataC1ERKS_(
    const QQuickParticleGroupData *other) {
  return new QQuickParticleGroupData(*other);
}

//  reads the data member const ID QQuickParticleGroupData::index
extern "C" Q_DECL_EXPORT
QQuickParticleGroupData::ID ritual_get_23QQuickParticleGroupData5index(
    QQuickParticleGroupData *self) {
  return self->index;
}

//  reads the data member QList<QQuickParticleData *>
//      QQuickParticleGroupData::data
extern "C" Q_DECL_EXPORT
QList<QQuickParticleData *> *ritual_get_23QQuickParticleGroupData4data(
    QQuickParticleGroupData *self) {
  return &self->data;
}

//  writes the data member QList<QQuickParticleData *>
//      QQuickParticleGroupData::data
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuickParticleGroupData4data(
    QQuickParticleGroupData *self,
    const QList<QQuickParticleData *> *value) {
  self->data = *value;
}

//  reads the data member QQuickParticleDataHeap
//      QQuickParticleGroupData::dataHeap
extern "C" Q_DECL_EXPORT
QQuickParticleDataHeap *ritual_get_23QQuickParticleGroupData8dataHeap(
    QQuickParticleGroupData *self) {
  return &self->dataHeap;
}

//  writes the data member QQuickParticleDataHeap
//      QQuickParticleGroupData::dataHeap
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuickParticleGroupData8dataHeap(
    QQuickParticleGroupData *self,
    const QQuickParticleDataHeap *value) {
  self->dataHeap = *value;
}

//  reads the data member int QQuickParticleGroupData::m_size
extern "C" Q_DECL_EXPORT
int ritual_get_23QQuickParticleGroupData6m_size(
    QQuickParticleGroupData *self) {
  return self->m_size;
}

//  writes the data member int QQuickParticleGroupData::m_size
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuickParticleGroupData6m_size(
    QQuickParticleGroupData *self,
    int value) {
  self->m_size = value;
}

//  reads the data member QQuickParticleSystem *
//      QQuickParticleGroupData::m_system
extern "C" Q_DECL_EXPORT
QQuickParticleSystem *ritual_get_23QQuickParticleGroupData8m_system(
    QQuickParticleGroupData *self) {
  return self->m_system;
}

//  writes the data member QQuickParticleSystem *
//      QQuickParticleGroupData::m_system
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuickParticleGroupData8m_system(
    QQuickParticleGroupData *self,
    QQuickParticleSystem *value) {
  self->m_system = value;
}

//  reads the data member QList<QQuickParticleData *>
//      QQuickParticleGroupData::m_latestAliveParticles
extern "C" Q_DECL_EXPORT
QList<QQuickParticleData *> *ritual_get_23QQuickParticleGroupData22m_latestAliveParticles(
    QQuickParticleGroupData *self) {
  return &self->m_latestAliveParticles;
}

//  writes the data member QList<QQuickParticleData *>
//      QQuickParticleGroupData::m_latestAliveParticles
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuickParticleGroupData22m_latestAliveParticles(
    QQuickParticleGroupData *self,
    const QList<QQuickParticleData *> *value) {
  self->m_latestAliveParticles = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member FreeList QQuickParticleGroupData::freeList
extern "C" Q_DECL_EXPORT
QQuickParticleGroupData::FreeList *ritual_get_23QQuickParticleGroupData8freeList(
    QQuickParticleGroupData *self) {
  return &self->freeList;
}

//  writes the data member FreeList QQuickParticleGroupData::freeList
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuickParticleGroupData8freeList(
    QQuickParticleGroupData *self,
    const QQuickParticleGroupData::FreeList *value) {
  self->freeList = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickParticleGroupData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickParticleGroupData() {
  return new QMetaType(QMetaType::fromType<QQuickParticleGroupData>());
}
