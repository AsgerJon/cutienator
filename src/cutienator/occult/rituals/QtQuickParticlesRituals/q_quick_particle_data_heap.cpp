//  Written by dev_tooling.RitualGenerator from the records of QtQuickParticl
//  es/6.12.0/QtQuickParticles/private/qquickparticlesystem_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuickParticles/private/qtquickparticlesglobal_p.h>
#include <QtQuickParticles/QtQuickParticles>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickParticles/private/qquickparticlesystem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/QSet>

//  QQuickParticleDataHeap::QQuickParticleDataHeap()
extern "C" Q_DECL_EXPORT
QQuickParticleDataHeap *ritual_ZN22QQuickParticleDataHeapC1Ev() {
  return new QQuickParticleDataHeap();
}

//  void QQuickParticleDataHeap::insert(QQuickParticleData *data)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickParticleDataHeap6insertEP18QQuickParticleData(
    QQuickParticleDataHeap *self,
    QQuickParticleData *data) {
  self->insert(data);
}

//  void QQuickParticleDataHeap::insertTimed(QQuickParticleData *data, int
//      time)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickParticleDataHeap11insertTimedEP18QQuickParticleDatai(
    QQuickParticleDataHeap *self,
    QQuickParticleData *data,
    int time) {
  self->insertTimed(data, time);
}

//  int QQuickParticleDataHeap::top()
extern "C" Q_DECL_EXPORT
int ritual_ZN22QQuickParticleDataHeap3topEv(QQuickParticleDataHeap *self) {
  return self->top();
}

//  bool QQuickParticleDataHeap::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QQuickParticleDataHeap7isEmptyEv(
    const QQuickParticleDataHeap *self) {
  return self->isEmpty();
}

//  QSet<QQuickParticleData *> QQuickParticleDataHeap::pop()
extern "C" Q_DECL_EXPORT
QSet<QQuickParticleData *> *ritual_ZN22QQuickParticleDataHeap3popEv(
    QQuickParticleDataHeap *self) {
  return new QSet<QQuickParticleData *>(self->pop());
}

//  void QQuickParticleDataHeap::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickParticleDataHeap5clearEv(
    QQuickParticleDataHeap *self) {
  self->clear();
}

//  bool QQuickParticleDataHeap::contains(QQuickParticleData *a0)
extern "C" Q_DECL_EXPORT
bool ritual_ZN22QQuickParticleDataHeap8containsEP18QQuickParticleData(
    QQuickParticleDataHeap *self,
    QQuickParticleData *a0) {
  return self->contains(a0);
}

//  void QQuickParticleDataHeap::grow()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickParticleDataHeap4growEv(QQuickParticleDataHeap *self) {
  self->grow();
}

//  void QQuickParticleDataHeap::swap(int a0, int a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickParticleDataHeap4swapEii(
    QQuickParticleDataHeap *self,
    int a0,
    int a1) {
  self->swap(a0, a1);
}

//  void QQuickParticleDataHeap::bubbleUp(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickParticleDataHeap8bubbleUpEi(
    QQuickParticleDataHeap *self,
    int a0) {
  self->bubbleUp(a0);
}

//  void QQuickParticleDataHeap::bubbleDown(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickParticleDataHeap10bubbleDownEi(
    QQuickParticleDataHeap *self,
    int a0) {
  self->bubbleDown(a0);
}

//  QQuickParticleDataHeap::~QQuickParticleDataHeap()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickParticleDataHeapD1Ev(QQuickParticleDataHeap *self) {
  delete self;
}

//  a QSet<QQuickParticleData *> a ritual of QQuickParticleDataHeap gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQuickParticleDataHeap__QSet_QQuickParticleData(
    QSet<QQuickParticleData *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QQuickParticleDataHeap::QQuickParticleDataHeap(const
//      QQuickParticleDataHeap &other)
extern "C" Q_DECL_EXPORT
QQuickParticleDataHeap *ritual_ZN22QQuickParticleDataHeapC1ERKS_(
    const QQuickParticleDataHeap *other) {
  return new QQuickParticleDataHeap(*other);
}

//  reads the data member int QQuickParticleDataHeap::m_size
extern "C" Q_DECL_EXPORT
int ritual_get_22QQuickParticleDataHeap6m_size(
    QQuickParticleDataHeap *self) {
  return self->m_size;
}

//  writes the data member int QQuickParticleDataHeap::m_size
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickParticleDataHeap6m_size(
    QQuickParticleDataHeap *self,
    int value) {
  self->m_size = value;
}

//  reads the data member int QQuickParticleDataHeap::m_end
extern "C" Q_DECL_EXPORT
int ritual_get_22QQuickParticleDataHeap5m_end(QQuickParticleDataHeap *self) {
  return self->m_end;
}

//  writes the data member int QQuickParticleDataHeap::m_end
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickParticleDataHeap5m_end(
    QQuickParticleDataHeap *self,
    int value) {
  self->m_end = value;
}

//  reads the data member QQuickParticleDataHeapNode
//      QQuickParticleDataHeap::m_tmp
extern "C" Q_DECL_EXPORT
QQuickParticleDataHeapNode *ritual_get_22QQuickParticleDataHeap5m_tmp(
    QQuickParticleDataHeap *self) {
  return &self->m_tmp;
}

//  writes the data member QQuickParticleDataHeapNode
//      QQuickParticleDataHeap::m_tmp
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickParticleDataHeap5m_tmp(
    QQuickParticleDataHeap *self,
    const QQuickParticleDataHeapNode *value) {
  self->m_tmp = *value;
}

//  reads the data member QList<QQuickParticleDataHeapNode>
//      QQuickParticleDataHeap::m_data
extern "C" Q_DECL_EXPORT
QList<QQuickParticleDataHeapNode> *ritual_get_22QQuickParticleDataHeap6m_data(
    QQuickParticleDataHeap *self) {
  return &self->m_data;
}

//  writes the data member QList<QQuickParticleDataHeapNode>
//      QQuickParticleDataHeap::m_data
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickParticleDataHeap6m_data(
    QQuickParticleDataHeap *self,
    const QList<QQuickParticleDataHeapNode> *value) {
  self->m_data = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member QHash<int, int> QQuickParticleDataHeap::m_lookups
extern "C" Q_DECL_EXPORT
QHash<int, int> *ritual_get_22QQuickParticleDataHeap9m_lookups(
    QQuickParticleDataHeap *self) {
  return &self->m_lookups;
}

//  writes the data member QHash<int, int> QQuickParticleDataHeap::m_lookups
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickParticleDataHeap9m_lookups(
    QQuickParticleDataHeap *self,
    const QHash<int, int> *value) {
  self->m_lookups = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickParticleDataHeap, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickParticleDataHeap() {
  return new QMetaType(QMetaType::fromType<QQuickParticleDataHeap>());
}
