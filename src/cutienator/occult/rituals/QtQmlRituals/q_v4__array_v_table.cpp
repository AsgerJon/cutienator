//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4arraydata_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4arraydata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::ArrayVTable::~ArrayVTable()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV411ArrayVTableD1Ev(QV4::ArrayVTable *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::ArrayVTable::ArrayVTable(const QV4::ArrayVTable &other)
extern "C" Q_DECL_EXPORT
QV4::ArrayVTable *ritual_ZN3QV411ArrayVTableC1ERKS0_(
    const QV4::ArrayVTable *other) {
  return new QV4::ArrayVTable(*other);
}

//  reads the data member VTable QV4::ArrayVTable::vTable
extern "C" Q_DECL_EXPORT
QV4::VTable *ritual_get_3QV411ArrayVTable6vTable(QV4::ArrayVTable *self) {
  return &self->vTable;
}

//  reads the data member uint QV4::ArrayVTable::type
extern "C" Q_DECL_EXPORT
uint ritual_get_3QV411ArrayVTable4type(QV4::ArrayVTable *self) {
  return self->type;
}

//  writes the data member uint QV4::ArrayVTable::type
extern "C" Q_DECL_EXPORT
void ritual_set_3QV411ArrayVTable4type(QV4::ArrayVTable *self, uint value) {
  self->type = value;
}

//  reads the data member Heap::ArrayData *(*)(Object *, uint, bool)
//      QV4::ArrayVTable::reallocate
extern "C" Q_DECL_EXPORT
void *ritual_get_3QV411ArrayVTable10reallocate(QV4::ArrayVTable *self) {
  return reinterpret_cast<void *>(self->reallocate);
}

//  writes the data member Heap::ArrayData *(*)(Object *, uint, bool)
//      QV4::ArrayVTable::reallocate
extern "C" Q_DECL_EXPORT
void ritual_set_3QV411ArrayVTable10reallocate(
    QV4::ArrayVTable *self,
    void *value) {
  self->reallocate = reinterpret_cast<QV4::Heap::ArrayData *(*)(QV4::Object *, uint, bool)>(value);
}

//  reads the data member ReturnedValue (*)(const Heap::ArrayData *, uint)
//      QV4::ArrayVTable::get
extern "C" Q_DECL_EXPORT
void *ritual_get_3QV411ArrayVTable3get(QV4::ArrayVTable *self) {
  return reinterpret_cast<void *>(self->get);
}

//  writes the data member ReturnedValue (*)(const Heap::ArrayData *, uint)
//      QV4::ArrayVTable::get
extern "C" Q_DECL_EXPORT
void ritual_set_3QV411ArrayVTable3get(QV4::ArrayVTable *self, void *value) {
  self->get = reinterpret_cast<QV4::ReturnedValue (*)(const QV4::Heap::ArrayData *, uint)>(value);
}

//  reads the data member bool (*)(Object *, uint, const Value &)
//      QV4::ArrayVTable::put
extern "C" Q_DECL_EXPORT
void *ritual_get_3QV411ArrayVTable3put(QV4::ArrayVTable *self) {
  return reinterpret_cast<void *>(self->put);
}

//  writes the data member bool (*)(Object *, uint, const Value &)
//      QV4::ArrayVTable::put
extern "C" Q_DECL_EXPORT
void ritual_set_3QV411ArrayVTable3put(QV4::ArrayVTable *self, void *value) {
  self->put = reinterpret_cast<bool (*)(QV4::Object *, uint, const QV4::Value &)>(value);
}

//  reads the data member bool (*)(Object *, uint, const Value *, uint)
//      QV4::ArrayVTable::putArray
extern "C" Q_DECL_EXPORT
void *ritual_get_3QV411ArrayVTable8putArray(QV4::ArrayVTable *self) {
  return reinterpret_cast<void *>(self->putArray);
}

//  writes the data member bool (*)(Object *, uint, const Value *, uint)
//      QV4::ArrayVTable::putArray
extern "C" Q_DECL_EXPORT
void ritual_set_3QV411ArrayVTable8putArray(
    QV4::ArrayVTable *self,
    void *value) {
  self->putArray = reinterpret_cast<bool (*)(QV4::Object *, uint, const QV4::Value *, uint)>(value);
}

//  reads the data member bool (*)(Object *, uint) QV4::ArrayVTable::del
extern "C" Q_DECL_EXPORT
void *ritual_get_3QV411ArrayVTable3del(QV4::ArrayVTable *self) {
  return reinterpret_cast<void *>(self->del);
}

//  writes the data member bool (*)(Object *, uint) QV4::ArrayVTable::del
extern "C" Q_DECL_EXPORT
void ritual_set_3QV411ArrayVTable3del(QV4::ArrayVTable *self, void *value) {
  self->del = reinterpret_cast<bool (*)(QV4::Object *, uint)>(value);
}

//  reads the data member void (*)(Object *, uint, PropertyAttributes)
//      QV4::ArrayVTable::setAttribute
extern "C" Q_DECL_EXPORT
void *ritual_get_3QV411ArrayVTable12setAttribute(QV4::ArrayVTable *self) {
  return reinterpret_cast<void *>(self->setAttribute);
}

//  writes the data member void (*)(Object *, uint, PropertyAttributes)
//      QV4::ArrayVTable::setAttribute
extern "C" Q_DECL_EXPORT
void ritual_set_3QV411ArrayVTable12setAttribute(
    QV4::ArrayVTable *self,
    void *value) {
  self->setAttribute = reinterpret_cast<void (*)(QV4::Object *, uint, QV4::PropertyAttributes)>(value);
}

//  reads the data member void (*)(Object *, const Value *, uint)
//      QV4::ArrayVTable::push_front
extern "C" Q_DECL_EXPORT
void *ritual_get_3QV411ArrayVTable10push_front(QV4::ArrayVTable *self) {
  return reinterpret_cast<void *>(self->push_front);
}

//  writes the data member void (*)(Object *, const Value *, uint)
//      QV4::ArrayVTable::push_front
extern "C" Q_DECL_EXPORT
void ritual_set_3QV411ArrayVTable10push_front(
    QV4::ArrayVTable *self,
    void *value) {
  self->push_front = reinterpret_cast<void (*)(QV4::Object *, const QV4::Value *, uint)>(value);
}

//  reads the data member ReturnedValue (*)(Object *)
//      QV4::ArrayVTable::pop_front
extern "C" Q_DECL_EXPORT
void *ritual_get_3QV411ArrayVTable9pop_front(QV4::ArrayVTable *self) {
  return reinterpret_cast<void *>(self->pop_front);
}

//  writes the data member ReturnedValue (*)(Object *)
//      QV4::ArrayVTable::pop_front
extern "C" Q_DECL_EXPORT
void ritual_set_3QV411ArrayVTable9pop_front(
    QV4::ArrayVTable *self,
    void *value) {
  self->pop_front = reinterpret_cast<QV4::ReturnedValue (*)(QV4::Object *)>(value);
}

//  reads the data member uint (*)(Object *, uint) QV4::ArrayVTable::truncate
extern "C" Q_DECL_EXPORT
void *ritual_get_3QV411ArrayVTable8truncate(QV4::ArrayVTable *self) {
  return reinterpret_cast<void *>(self->truncate);
}

//  writes the data member uint (*)(Object *, uint)
//      QV4::ArrayVTable::truncate
extern "C" Q_DECL_EXPORT
void ritual_set_3QV411ArrayVTable8truncate(
    QV4::ArrayVTable *self,
    void *value) {
  self->truncate = reinterpret_cast<uint (*)(QV4::Object *, uint)>(value);
}

//  reads the data member uint (*)(const Heap::ArrayData *)
//      QV4::ArrayVTable::length
extern "C" Q_DECL_EXPORT
void *ritual_get_3QV411ArrayVTable6length(QV4::ArrayVTable *self) {
  return reinterpret_cast<void *>(self->length);
}

//  writes the data member uint (*)(const Heap::ArrayData *)
//      QV4::ArrayVTable::length
extern "C" Q_DECL_EXPORT
void ritual_set_3QV411ArrayVTable6length(
    QV4::ArrayVTable *self,
    void *value) {
  self->length = reinterpret_cast<uint (*)(const QV4::Heap::ArrayData *)>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::ArrayVTable, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_ArrayVTable() {
  return new QMetaType(QMetaType::fromType<QV4::ArrayVTable>());
}
