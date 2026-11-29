//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qshareddata.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qshareddata.h>

//  QSharedData::QSharedData()
extern "C" Q_DECL_EXPORT
QSharedData *ritual_ZN11QSharedDataC1Ev() {
  return new QSharedData();
}

//  QSharedData::QSharedData(const QSharedData &a0)
extern "C" Q_DECL_EXPORT
QSharedData *ritual_ZN11QSharedDataC1ERKS_(const QSharedData *a0) {
  return new QSharedData(*a0);
}

//  QSharedData::~QSharedData()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSharedDataD1Ev(QSharedData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qatomic.h>

//  reads the data member QAtomicInt QSharedData::ref
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_get_11QSharedData3ref(QSharedData *self) {
  return &self->ref;
}

//  writes the data member QAtomicInt QSharedData::ref
extern "C" Q_DECL_EXPORT
void ritual_set_11QSharedData3ref(
    QSharedData *self,
    const QAtomicInt *value) {
  self->ref = *value;
}
