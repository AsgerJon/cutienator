//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qarraydata.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qarraydata.h>

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtPrivate::AlignedQArrayData::AlignedQArrayData()
extern "C" Q_DECL_EXPORT
QtPrivate::AlignedQArrayData *ritual_ZN9QtPrivate17AlignedQArrayDataC1Ev() {
  return new QtPrivate::AlignedQArrayData();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtPrivate::AlignedQArrayData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtPrivate_AlignedQArrayData() {
  return new QMetaType(QMetaType::fromType<QtPrivate::AlignedQArrayData>());
}
