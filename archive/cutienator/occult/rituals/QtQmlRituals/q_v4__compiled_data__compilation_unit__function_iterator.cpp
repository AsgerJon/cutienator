//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4compileddata_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4compileddata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::CompiledData::CompilationUnit::FunctionIterator::FunctionIterator(co
//      nst CompiledData::Unit *unit, const CompiledObject *object, int
//      index)
extern "C" Q_DECL_EXPORT
QV4::CompiledData::CompilationUnit::FunctionIterator *ritual_ZN3QV412CompiledData15CompilationUnit16FunctionIteratorC1EPKNS0_4UnitEPKNS0_6ObjectEi(
    const QV4::CompiledData::Unit *unit,
    const QV4::CompiledData::CompilationUnit::CompiledObject *object,
    int index) {
  return new QV4::CompiledData::CompilationUnit::FunctionIterator(
      unit,
      object,
      index);
}

//  const CompiledFunction
//      *QV4::CompiledData::CompilationUnit::FunctionIterator::operator->()
//      const
extern "C" Q_DECL_EXPORT
const QV4::CompiledData::CompilationUnit::CompiledFunction *ritual_ZNK3QV412CompiledData15CompilationUnit16FunctionIteratorptEv(
    const QV4::CompiledData::CompilationUnit::FunctionIterator *self) {
  return self->operator->();
}

//  void QV4::CompiledData::CompilationUnit::FunctionIterator::operator++()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV412CompiledData15CompilationUnit16FunctionIteratorppEv(
    QV4::CompiledData::CompilationUnit::FunctionIterator *self) {
  self->operator++();
}

//  bool
//      QV4::CompiledData::CompilationUnit::FunctionIterator::operator==(cons
//      t FunctionIterator &rhs) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV412CompiledData15CompilationUnit16FunctionIteratoreqERKS2_(
    const QV4::CompiledData::CompilationUnit::FunctionIterator *self,
    const QV4::CompiledData::CompilationUnit::FunctionIterator *rhs) {
  return self->operator==(*rhs);
}

//  bool
//      QV4::CompiledData::CompilationUnit::FunctionIterator::operator!=(cons
//      t FunctionIterator &rhs) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV412CompiledData15CompilationUnit16FunctionIteratorneERKS2_(
    const QV4::CompiledData::CompilationUnit::FunctionIterator *self,
    const QV4::CompiledData::CompilationUnit::FunctionIterator *rhs) {
  return self->operator!=(*rhs);
}

//  QV4::CompiledData::CompilationUnit::FunctionIterator::~FunctionIterator()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV412CompiledData15CompilationUnit16FunctionIteratorD1Ev(
    QV4::CompiledData::CompilationUnit::FunctionIterator *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::CompiledData::CompilationUnit::FunctionIterator::FunctionIterator(co
//      nst QV4::CompiledData::CompilationUnit::FunctionIterator &other)
extern "C" Q_DECL_EXPORT
QV4::CompiledData::CompilationUnit::FunctionIterator *ritual_ZN3QV412CompiledData15CompilationUnit16FunctionIteratorC1ERKS2_(
    const QV4::CompiledData::CompilationUnit::FunctionIterator *other) {
  return new QV4::CompiledData::CompilationUnit::FunctionIterator(*other);
}

//  reads the data member const CompiledData::Unit *
//      QV4::CompiledData::CompilationUnit::FunctionIterator::unit
extern "C" Q_DECL_EXPORT
const QV4::CompiledData::Unit *ritual_get_3QV412CompiledData15CompilationUnit16FunctionIterator4unit(
    QV4::CompiledData::CompilationUnit::FunctionIterator *self) {
  return self->unit;
}

//  writes the data member const CompiledData::Unit *
//      QV4::CompiledData::CompilationUnit::FunctionIterator::unit
extern "C" Q_DECL_EXPORT
void ritual_set_3QV412CompiledData15CompilationUnit16FunctionIterator4unit(
    QV4::CompiledData::CompilationUnit::FunctionIterator *self,
    const QV4::CompiledData::Unit *value) {
  self->unit = value;
}

//  reads the data member const CompiledObject *
//      QV4::CompiledData::CompilationUnit::FunctionIterator::object
extern "C" Q_DECL_EXPORT
const QV4::CompiledData::CompilationUnit::CompiledObject *ritual_get_3QV412CompiledData15CompilationUnit16FunctionIterator6object(
    QV4::CompiledData::CompilationUnit::FunctionIterator *self) {
  return self->object;
}

//  writes the data member const CompiledObject *
//      QV4::CompiledData::CompilationUnit::FunctionIterator::object
extern "C" Q_DECL_EXPORT
void ritual_set_3QV412CompiledData15CompilationUnit16FunctionIterator6object(
    QV4::CompiledData::CompilationUnit::FunctionIterator *self,
    const QV4::CompiledData::CompilationUnit::CompiledObject *value) {
  self->object = value;
}

//  reads the data member int
//      QV4::CompiledData::CompilationUnit::FunctionIterator::index
extern "C" Q_DECL_EXPORT
int ritual_get_3QV412CompiledData15CompilationUnit16FunctionIterator5index(
    QV4::CompiledData::CompilationUnit::FunctionIterator *self) {
  return self->index;
}

//  writes the data member int
//      QV4::CompiledData::CompilationUnit::FunctionIterator::index
extern "C" Q_DECL_EXPORT
void ritual_set_3QV412CompiledData15CompilationUnit16FunctionIterator5index(
    QV4::CompiledData::CompilationUnit::FunctionIterator *self,
    int value) {
  self->index = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::CompiledData::CompilationUnit::FunctionIterator, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_CompiledData_CompilationUnit_FunctionIterator() {
  return new QMetaType(QMetaType::fromType<QV4::CompiledData::CompilationUnit::FunctionIterator>());
}
