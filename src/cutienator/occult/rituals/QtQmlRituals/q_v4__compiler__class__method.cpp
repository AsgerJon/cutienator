//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4compilercontext_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4compilercontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Compiler::Class::Method::~Method()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV48Compiler5Class6MethodD1Ev(
    QV4::Compiler::Class::Method *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QV4::Compiler::Class::Method::Method()
extern "C" Q_DECL_EXPORT
QV4::Compiler::Class::Method *ritual_ZN3QV48Compiler5Class6MethodC1Ev() {
  return new QV4::Compiler::Class::Method();
}

//  QV4::Compiler::Class::Method::Method(const QV4::Compiler::Class::Method
//      &other)
extern "C" Q_DECL_EXPORT
QV4::Compiler::Class::Method *ritual_ZN3QV48Compiler5Class6MethodC1ERKS2_(
    const QV4::Compiler::Class::Method *other) {
  return new QV4::Compiler::Class::Method(*other);
}

//  reads the data member uint QV4::Compiler::Class::Method::nameIndex
extern "C" Q_DECL_EXPORT
uint ritual_get_3QV48Compiler5Class6Method9nameIndex(
    QV4::Compiler::Class::Method *self) {
  return self->nameIndex;
}

//  writes the data member uint QV4::Compiler::Class::Method::nameIndex
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler5Class6Method9nameIndex(
    QV4::Compiler::Class::Method *self,
    uint value) {
  self->nameIndex = value;
}

//  reads the data member Type QV4::Compiler::Class::Method::type
extern "C" Q_DECL_EXPORT
QV4::Compiler::Class::Method::Type ritual_get_3QV48Compiler5Class6Method4type(
    QV4::Compiler::Class::Method *self) {
  return self->type;
}

//  writes the data member Type QV4::Compiler::Class::Method::type
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler5Class6Method4type(
    QV4::Compiler::Class::Method *self,
    QV4::Compiler::Class::Method::Type value) {
  self->type = value;
}

//  reads the data member uint QV4::Compiler::Class::Method::functionIndex
extern "C" Q_DECL_EXPORT
uint ritual_get_3QV48Compiler5Class6Method13functionIndex(
    QV4::Compiler::Class::Method *self) {
  return self->functionIndex;
}

//  writes the data member uint QV4::Compiler::Class::Method::functionIndex
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler5Class6Method13functionIndex(
    QV4::Compiler::Class::Method *self,
    uint value) {
  self->functionIndex = value;
}

//  QList<QV4::Compiler::Class::Method>::QList()
extern "C" Q_DECL_EXPORT
QList<QV4::Compiler::Class::Method> *ritual_list_make_QV4__Compiler__Class__Method() {
  return new QList<QV4::Compiler::Class::Method>();
}

//  void QList<QV4::Compiler::Class::Method>::append(const
//      QV4::Compiler::Class::Method &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QV4__Compiler__Class__Method(
    QList<QV4::Compiler::Class::Method> *self,
    const QV4::Compiler::Class::Method *element) {
  self->append(*element);
}

//  qsizetype QList<QV4::Compiler::Class::Method>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QV4__Compiler__Class__Method(
    const QList<QV4::Compiler::Class::Method> *self) {
  return self->size();
}

//  const QV4::Compiler::Class::Method
//      &QList<QV4::Compiler::Class::Method>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QV4::Compiler::Class::Method *ritual_list_at_QV4__Compiler__Class__Method(
    const QList<QV4::Compiler::Class::Method> *self,
    long long index) {
  return new QV4::Compiler::Class::Method(self->at(index));
}

//  QList<QV4::Compiler::Class::Method>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QV4__Compiler__Class__Method(
    QList<QV4::Compiler::Class::Method> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Compiler::Class::Method, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Compiler_Class_Method() {
  return new QMetaType(QMetaType::fromType<QV4::Compiler::Class::Method>());
}

//  the QMetaType of QList<QV4::Compiler::Class::Method>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QV4__Compiler__Class__Method() {
  return new QMetaType(QMetaType::fromType<QList<QV4::Compiler::Class::Method>>());
}

//  the QMetaSequence of QList<QV4::Compiler::Class::Method>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QV4__Compiler__Class__Method() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QV4::Compiler::Class::Method>>());
}
