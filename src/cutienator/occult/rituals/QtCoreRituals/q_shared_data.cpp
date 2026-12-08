//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qshareddata.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qshareddata.h>
#include <QtCore/qatomic.h>
#include <QtCore/qmetatype.h>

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

//  the QMetaType of QSharedData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSharedData() {
  return new QMetaType(QMetaType::fromType<QSharedData>());
}
