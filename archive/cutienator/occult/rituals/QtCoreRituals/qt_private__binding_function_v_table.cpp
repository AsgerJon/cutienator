//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qpropertyprivate.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qpropertyprivate.h>

//  QtPrivate::BindingFunctionVTable::~BindingFunctionVTable()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtPrivate21BindingFunctionVTableD1Ev(
    QtPrivate::BindingFunctionVTable *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtPrivate::BindingFunctionVTable::BindingFunctionVTable(const
//      QtPrivate::BindingFunctionVTable &other)
extern "C" Q_DECL_EXPORT
QtPrivate::BindingFunctionVTable *ritual_ZN9QtPrivate21BindingFunctionVTableC1ERKS0_(
    const QtPrivate::BindingFunctionVTable *other) {
  return new QtPrivate::BindingFunctionVTable(*other);
}

//  reads the data member const qsizetype
//      QtPrivate::BindingFunctionVTable::size
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_9QtPrivate21BindingFunctionVTable4size(
    QtPrivate::BindingFunctionVTable *self) {
  return self->size;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtPrivate::BindingFunctionVTable, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtPrivate_BindingFunctionVTable() {
  return new QMetaType(QMetaType::fromType<QtPrivate::BindingFunctionVTable>());
}
