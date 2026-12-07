//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qfutureinterface_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(future)
#if QT_CONFIG(future)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qfutureinterface_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QFutureInterfaceBasePrivate::RefCount::RefCount(int r, int rt)
extern "C" Q_DECL_EXPORT
QFutureInterfaceBasePrivate::RefCount *ritual_ZN27QFutureInterfaceBasePrivate8RefCountC1Eii(
    int r,
    int rt) {
  return new QFutureInterfaceBasePrivate::RefCount(r, rt);
}

//  bool QFutureInterfaceBasePrivate::RefCount::ref()
extern "C" Q_DECL_EXPORT
bool ritual_ZN27QFutureInterfaceBasePrivate8RefCount3refEv(
    QFutureInterfaceBasePrivate::RefCount *self) {
  return self->ref();
}

//  bool QFutureInterfaceBasePrivate::RefCount::deref()
extern "C" Q_DECL_EXPORT
bool ritual_ZN27QFutureInterfaceBasePrivate8RefCount5derefEv(
    QFutureInterfaceBasePrivate::RefCount *self) {
  return self->deref();
}

//  int QFutureInterfaceBasePrivate::RefCount::load() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK27QFutureInterfaceBasePrivate8RefCount4loadEv(
    const QFutureInterfaceBasePrivate::RefCount *self) {
  return self->load();
}

//  bool QFutureInterfaceBasePrivate::RefCount::refT()
extern "C" Q_DECL_EXPORT
bool ritual_ZN27QFutureInterfaceBasePrivate8RefCount4refTEv(
    QFutureInterfaceBasePrivate::RefCount *self) {
  return self->refT();
}

//  bool QFutureInterfaceBasePrivate::RefCount::derefT()
extern "C" Q_DECL_EXPORT
bool ritual_ZN27QFutureInterfaceBasePrivate8RefCount6derefTEv(
    QFutureInterfaceBasePrivate::RefCount *self) {
  return self->derefT();
}

//  int QFutureInterfaceBasePrivate::RefCount::loadT() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK27QFutureInterfaceBasePrivate8RefCount5loadTEv(
    const QFutureInterfaceBasePrivate::RefCount *self) {
  return self->loadT();
}

//  QFutureInterfaceBasePrivate::RefCount::~RefCount()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QFutureInterfaceBasePrivate8RefCountD1Ev(
    QFutureInterfaceBasePrivate::RefCount *self) {
  delete self;
}

#endif  // QT_CONFIG(future)
#endif  // QT_CONFIG(future)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(future)
#if QT_CONFIG(future)
#include <QtCore/qatomic.h>

//  QFutureInterfaceBasePrivate::RefCount::RefCount(const
//      QFutureInterfaceBasePrivate::RefCount &other)
extern "C" Q_DECL_EXPORT
QFutureInterfaceBasePrivate::RefCount *ritual_ZN27QFutureInterfaceBasePrivate8RefCountC1ERKS0_(
    const QFutureInterfaceBasePrivate::RefCount *other) {
  return new QFutureInterfaceBasePrivate::RefCount(*other);
}

//  reads the data member QAtomicInt
//      QFutureInterfaceBasePrivate::RefCount::m_refCount
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_get_27QFutureInterfaceBasePrivate8RefCount10m_refCount(
    QFutureInterfaceBasePrivate::RefCount *self) {
  return &self->m_refCount;
}

//  writes the data member QAtomicInt
//      QFutureInterfaceBasePrivate::RefCount::m_refCount
extern "C" Q_DECL_EXPORT
void ritual_set_27QFutureInterfaceBasePrivate8RefCount10m_refCount(
    QFutureInterfaceBasePrivate::RefCount *self,
    const QAtomicInt *value) {
  self->m_refCount = *value;
}

//  reads the data member QAtomicInt
//      QFutureInterfaceBasePrivate::RefCount::m_refCountT
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_get_27QFutureInterfaceBasePrivate8RefCount11m_refCountT(
    QFutureInterfaceBasePrivate::RefCount *self) {
  return &self->m_refCountT;
}

//  writes the data member QAtomicInt
//      QFutureInterfaceBasePrivate::RefCount::m_refCountT
extern "C" Q_DECL_EXPORT
void ritual_set_27QFutureInterfaceBasePrivate8RefCount11m_refCountT(
    QFutureInterfaceBasePrivate::RefCount *self,
    const QAtomicInt *value) {
  self->m_refCountT = *value;
}

#endif  // QT_CONFIG(future)
#endif  // QT_CONFIG(future)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(future)
#if QT_CONFIG(future)

//  the QMetaType of QFutureInterfaceBasePrivate::RefCount, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFutureInterfaceBasePrivate_RefCount() {
  return new QMetaType(QMetaType::fromType<QFutureInterfaceBasePrivate::RefCount>());
}

#endif  // QT_CONFIG(future)
#endif  // QT_CONFIG(future)
