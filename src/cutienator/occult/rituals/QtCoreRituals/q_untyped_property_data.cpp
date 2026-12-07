//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qpropertyprivate.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qpropertyprivate.h>

//  QUntypedPropertyData::~QUntypedPropertyData()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QUntypedPropertyDataD1Ev(QUntypedPropertyData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QUntypedPropertyData::QUntypedPropertyData()
extern "C" Q_DECL_EXPORT
QUntypedPropertyData *ritual_ZN20QUntypedPropertyDataC1Ev() {
  return new QUntypedPropertyData();
}

//  QUntypedPropertyData::QUntypedPropertyData(const QUntypedPropertyData
//      &other)
extern "C" Q_DECL_EXPORT
QUntypedPropertyData *ritual_ZN20QUntypedPropertyDataC1ERKS_(
    const QUntypedPropertyData *other) {
  return new QUntypedPropertyData(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QUntypedPropertyData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QUntypedPropertyData() {
  return new QMetaType(QMetaType::fromType<QUntypedPropertyData>());
}
