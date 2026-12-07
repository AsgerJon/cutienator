//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4compilercontext_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4compilercontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QV4::Compiler::TemplateObject::operator==(const TemplateObject
//      &other)
extern "C" Q_DECL_EXPORT
bool ritual_ZN3QV48Compiler14TemplateObjecteqERKS1_(
    QV4::Compiler::TemplateObject *self,
    const QV4::Compiler::TemplateObject *other) {
  return self->operator==(*other);
}

//  QV4::Compiler::TemplateObject::~TemplateObject()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV48Compiler14TemplateObjectD1Ev(
    QV4::Compiler::TemplateObject *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QV4::Compiler::TemplateObject::TemplateObject()
extern "C" Q_DECL_EXPORT
QV4::Compiler::TemplateObject *ritual_ZN3QV48Compiler14TemplateObjectC1Ev() {
  return new QV4::Compiler::TemplateObject();
}

//  QV4::Compiler::TemplateObject::TemplateObject(const
//      QV4::Compiler::TemplateObject &other)
extern "C" Q_DECL_EXPORT
QV4::Compiler::TemplateObject *ritual_ZN3QV48Compiler14TemplateObjectC1ERKS1_(
    const QV4::Compiler::TemplateObject *other) {
  return new QV4::Compiler::TemplateObject(*other);
}

//  reads the data member QList<uint> QV4::Compiler::TemplateObject::strings
extern "C" Q_DECL_EXPORT
QList<unsigned int> *ritual_get_3QV48Compiler14TemplateObject7strings(
    QV4::Compiler::TemplateObject *self) {
  return &self->strings;
}

//  writes the data member QList<uint> QV4::Compiler::TemplateObject::strings
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler14TemplateObject7strings(
    QV4::Compiler::TemplateObject *self,
    const QList<unsigned int> *value) {
  self->strings = *value;
}

//  reads the data member QList<uint>
//      QV4::Compiler::TemplateObject::rawStrings
extern "C" Q_DECL_EXPORT
QList<unsigned int> *ritual_get_3QV48Compiler14TemplateObject10rawStrings(
    QV4::Compiler::TemplateObject *self) {
  return &self->rawStrings;
}

//  writes the data member QList<uint>
//      QV4::Compiler::TemplateObject::rawStrings
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler14TemplateObject10rawStrings(
    QV4::Compiler::TemplateObject *self,
    const QList<unsigned int> *value) {
  self->rawStrings = *value;
}

//  QList<QV4::Compiler::TemplateObject>::QList()
extern "C" Q_DECL_EXPORT
QList<QV4::Compiler::TemplateObject> *ritual_list_make_QV4__Compiler__TemplateObject() {
  return new QList<QV4::Compiler::TemplateObject>();
}

//  void QList<QV4::Compiler::TemplateObject>::append(const
//      QV4::Compiler::TemplateObject &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QV4__Compiler__TemplateObject(
    QList<QV4::Compiler::TemplateObject> *self,
    const QV4::Compiler::TemplateObject *element) {
  self->append(*element);
}

//  qsizetype QList<QV4::Compiler::TemplateObject>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QV4__Compiler__TemplateObject(
    const QList<QV4::Compiler::TemplateObject> *self) {
  return self->size();
}

//  const QV4::Compiler::TemplateObject
//      &QList<QV4::Compiler::TemplateObject>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QV4::Compiler::TemplateObject *ritual_list_at_QV4__Compiler__TemplateObject(
    const QList<QV4::Compiler::TemplateObject> *self,
    long long index) {
  return new QV4::Compiler::TemplateObject(self->at(index));
}

//  QList<QV4::Compiler::TemplateObject>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QV4__Compiler__TemplateObject(
    QList<QV4::Compiler::TemplateObject> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Compiler::TemplateObject, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Compiler_TemplateObject() {
  return new QMetaType(QMetaType::fromType<QV4::Compiler::TemplateObject>());
}

//  the QMetaType of QList<QV4::Compiler::TemplateObject>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QV4__Compiler__TemplateObject() {
  return new QMetaType(QMetaType::fromType<QList<QV4::Compiler::TemplateObject>>());
}

//  the QMetaSequence of QList<QV4::Compiler::TemplateObject>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QV4__Compiler__TemplateObject() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QV4::Compiler::TemplateObject>>());
}
