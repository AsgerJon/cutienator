//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4dataview_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4dataview_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Heap::DataViewData::~DataViewData()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Heap12DataViewDataD1Ev(QV4::Heap::DataViewData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Heap::DataViewData::DataViewData()
extern "C" Q_DECL_EXPORT
QV4::Heap::DataViewData *ritual_ZN3QV44Heap12DataViewDataC1Ev() {
  return new QV4::Heap::DataViewData();
}

//  QV4::Heap::DataViewData::DataViewData(const QV4::Heap::DataViewData
//      &other)
extern "C" Q_DECL_EXPORT
QV4::Heap::DataViewData *ritual_ZN3QV44Heap12DataViewDataC1ERKS1_(
    const QV4::Heap::DataViewData *other) {
  return new QV4::Heap::DataViewData(*other);
}

//  reads the data member uint QV4::Heap::DataViewData::byteLength
extern "C" Q_DECL_EXPORT
uint ritual_get_3QV44Heap12DataViewData10byteLength(
    QV4::Heap::DataViewData *self) {
  return self->byteLength;
}

//  writes the data member uint QV4::Heap::DataViewData::byteLength
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap12DataViewData10byteLength(
    QV4::Heap::DataViewData *self,
    uint value) {
  self->byteLength = value;
}

//  reads the data member uint QV4::Heap::DataViewData::byteOffset
extern "C" Q_DECL_EXPORT
uint ritual_get_3QV44Heap12DataViewData10byteOffset(
    QV4::Heap::DataViewData *self) {
  return self->byteOffset;
}

//  writes the data member uint QV4::Heap::DataViewData::byteOffset
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Heap12DataViewData10byteOffset(
    QV4::Heap::DataViewData *self,
    uint value) {
  self->byteOffset = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Heap::DataViewData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Heap_DataViewData() {
  return new QMetaType(QMetaType::fromType<QV4::Heap::DataViewData>());
}
