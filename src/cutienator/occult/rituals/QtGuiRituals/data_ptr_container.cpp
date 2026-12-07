//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qpainter_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qpainter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  DataPtrContainer::~DataPtrContainer()
extern "C" Q_DECL_EXPORT
void ritual_ZN16DataPtrContainerD1Ev(DataPtrContainer *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  DataPtrContainer::DataPtrContainer()
extern "C" Q_DECL_EXPORT
DataPtrContainer *ritual_ZN16DataPtrContainerC1Ev() {
  return new DataPtrContainer();
}

//  DataPtrContainer::DataPtrContainer(const DataPtrContainer &other)
extern "C" Q_DECL_EXPORT
DataPtrContainer *ritual_ZN16DataPtrContainerC1ERKS_(
    const DataPtrContainer *other) {
  return new DataPtrContainer(*other);
}

//  reads the data member void * DataPtrContainer::ptr
extern "C" Q_DECL_EXPORT
void *ritual_get_16DataPtrContainer3ptr(DataPtrContainer *self) {
  return self->ptr;
}

//  writes the data member void * DataPtrContainer::ptr
extern "C" Q_DECL_EXPORT
void ritual_set_16DataPtrContainer3ptr(DataPtrContainer *self, void *value) {
  self->ptr = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DataPtrContainer, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DataPtrContainer() {
  return new QMetaType(QMetaType::fromType<DataPtrContainer>());
}
