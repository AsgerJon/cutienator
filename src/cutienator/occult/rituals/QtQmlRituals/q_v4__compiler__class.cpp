//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4compilercontext_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4compilercontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Compiler::Class::~Class()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV48Compiler5ClassD1Ev(QV4::Compiler::Class *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QV4::Compiler::Class::Class()
extern "C" Q_DECL_EXPORT
QV4::Compiler::Class *ritual_ZN3QV48Compiler5ClassC1Ev() {
  return new QV4::Compiler::Class();
}

//  QV4::Compiler::Class::Class(const QV4::Compiler::Class &other)
extern "C" Q_DECL_EXPORT
QV4::Compiler::Class *ritual_ZN3QV48Compiler5ClassC1ERKS1_(
    const QV4::Compiler::Class *other) {
  return new QV4::Compiler::Class(*other);
}

//  reads the data member uint QV4::Compiler::Class::nameIndex
extern "C" Q_DECL_EXPORT
uint ritual_get_3QV48Compiler5Class9nameIndex(QV4::Compiler::Class *self) {
  return self->nameIndex;
}

//  writes the data member uint QV4::Compiler::Class::nameIndex
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler5Class9nameIndex(
    QV4::Compiler::Class *self,
    uint value) {
  self->nameIndex = value;
}

//  reads the data member uint QV4::Compiler::Class::constructorIndex
extern "C" Q_DECL_EXPORT
uint ritual_get_3QV48Compiler5Class16constructorIndex(
    QV4::Compiler::Class *self) {
  return self->constructorIndex;
}

//  writes the data member uint QV4::Compiler::Class::constructorIndex
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler5Class16constructorIndex(
    QV4::Compiler::Class *self,
    uint value) {
  self->constructorIndex = value;
}

//  reads the data member QList<Method> QV4::Compiler::Class::staticMethods
extern "C" Q_DECL_EXPORT
QList<QV4::Compiler::Class::Method> *ritual_get_3QV48Compiler5Class13staticMethods(
    QV4::Compiler::Class *self) {
  return &self->staticMethods;
}

//  writes the data member QList<Method> QV4::Compiler::Class::staticMethods
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler5Class13staticMethods(
    QV4::Compiler::Class *self,
    const QList<QV4::Compiler::Class::Method> *value) {
  self->staticMethods = *value;
}

//  reads the data member QList<Method> QV4::Compiler::Class::methods
extern "C" Q_DECL_EXPORT
QList<QV4::Compiler::Class::Method> *ritual_get_3QV48Compiler5Class7methods(
    QV4::Compiler::Class *self) {
  return &self->methods;
}

//  writes the data member QList<Method> QV4::Compiler::Class::methods
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler5Class7methods(
    QV4::Compiler::Class *self,
    const QList<QV4::Compiler::Class::Method> *value) {
  self->methods = *value;
}

//  QList<QV4::Compiler::Class>::QList()
extern "C" Q_DECL_EXPORT
QList<QV4::Compiler::Class> *ritual_list_make_QV4__Compiler__Class() {
  return new QList<QV4::Compiler::Class>();
}

//  void QList<QV4::Compiler::Class>::append(const QV4::Compiler::Class
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QV4__Compiler__Class(
    QList<QV4::Compiler::Class> *self,
    const QV4::Compiler::Class *element) {
  self->append(*element);
}

//  qsizetype QList<QV4::Compiler::Class>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QV4__Compiler__Class(
    const QList<QV4::Compiler::Class> *self) {
  return self->size();
}

//  const QV4::Compiler::Class &QList<QV4::Compiler::Class>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QV4::Compiler::Class *ritual_list_at_QV4__Compiler__Class(
    const QList<QV4::Compiler::Class> *self,
    long long index) {
  return new QV4::Compiler::Class(self->at(index));
}

//  QList<QV4::Compiler::Class>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QV4__Compiler__Class(
    QList<QV4::Compiler::Class> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Compiler::Class, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Compiler_Class() {
  return new QMetaType(QMetaType::fromType<QV4::Compiler::Class>());
}

//  the QMetaType of QList<QV4::Compiler::Class>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QV4__Compiler__Class() {
  return new QMetaType(QMetaType::fromType<QList<QV4::Compiler::Class>>());
}

//  the QMetaSequence of QList<QV4::Compiler::Class>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QV4__Compiler__Class() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QV4::Compiler::Class>>());
}
