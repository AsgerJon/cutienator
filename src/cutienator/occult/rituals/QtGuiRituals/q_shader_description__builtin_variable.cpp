//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qshaderdescription.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qshaderdescription.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QShaderDescription::BuiltinVariable::~BuiltinVariable()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QShaderDescription15BuiltinVariableD1Ev(
    QShaderDescription::BuiltinVariable *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QShaderDescription::BuiltinVariable::BuiltinVariable()
extern "C" Q_DECL_EXPORT
QShaderDescription::BuiltinVariable *ritual_ZN18QShaderDescription15BuiltinVariableC1Ev() {
  return new QShaderDescription::BuiltinVariable();
}

//  QShaderDescription::BuiltinVariable::BuiltinVariable(const
//      QShaderDescription::BuiltinVariable &other)
extern "C" Q_DECL_EXPORT
QShaderDescription::BuiltinVariable *ritual_ZN18QShaderDescription15BuiltinVariableC1ERKS0_(
    const QShaderDescription::BuiltinVariable *other) {
  return new QShaderDescription::BuiltinVariable(*other);
}

//  reads the data member BuiltinType
//      QShaderDescription::BuiltinVariable::type
extern "C" Q_DECL_EXPORT
QShaderDescription::BuiltinType ritual_get_18QShaderDescription15BuiltinVariable4type(
    QShaderDescription::BuiltinVariable *self) {
  return self->type;
}

//  writes the data member BuiltinType
//      QShaderDescription::BuiltinVariable::type
extern "C" Q_DECL_EXPORT
void ritual_set_18QShaderDescription15BuiltinVariable4type(
    QShaderDescription::BuiltinVariable *self,
    QShaderDescription::BuiltinType value) {
  self->type = value;
}

//  reads the data member VariableType
//      QShaderDescription::BuiltinVariable::varType
extern "C" Q_DECL_EXPORT
QShaderDescription::VariableType ritual_get_18QShaderDescription15BuiltinVariable7varType(
    QShaderDescription::BuiltinVariable *self) {
  return self->varType;
}

//  writes the data member VariableType
//      QShaderDescription::BuiltinVariable::varType
extern "C" Q_DECL_EXPORT
void ritual_set_18QShaderDescription15BuiltinVariable7varType(
    QShaderDescription::BuiltinVariable *self,
    QShaderDescription::VariableType value) {
  self->varType = value;
}

//  reads the data member QList<int>
//      QShaderDescription::BuiltinVariable::arrayDims
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_18QShaderDescription15BuiltinVariable9arrayDims(
    QShaderDescription::BuiltinVariable *self) {
  return &self->arrayDims;
}

//  writes the data member QList<int>
//      QShaderDescription::BuiltinVariable::arrayDims
extern "C" Q_DECL_EXPORT
void ritual_set_18QShaderDescription15BuiltinVariable9arrayDims(
    QShaderDescription::BuiltinVariable *self,
    const QList<int> *value) {
  self->arrayDims = *value;
}

//  QList<QShaderDescription::BuiltinVariable>::QList()
extern "C" Q_DECL_EXPORT
QList<QShaderDescription::BuiltinVariable> *ritual_list_make_QShaderDescription__BuiltinVariable() {
  return new QList<QShaderDescription::BuiltinVariable>();
}

//  void QList<QShaderDescription::BuiltinVariable>::append(const
//      QShaderDescription::BuiltinVariable &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QShaderDescription__BuiltinVariable(
    QList<QShaderDescription::BuiltinVariable> *self,
    const QShaderDescription::BuiltinVariable *element) {
  self->append(*element);
}

//  qsizetype QList<QShaderDescription::BuiltinVariable>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QShaderDescription__BuiltinVariable(
    const QList<QShaderDescription::BuiltinVariable> *self) {
  return self->size();
}

//  const QShaderDescription::BuiltinVariable
//      &QList<QShaderDescription::BuiltinVariable>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QShaderDescription::BuiltinVariable *ritual_list_at_QShaderDescription__BuiltinVariable(
    const QList<QShaderDescription::BuiltinVariable> *self,
    long long index) {
  return new QShaderDescription::BuiltinVariable(self->at(index));
}

//  QList<QShaderDescription::BuiltinVariable>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QShaderDescription__BuiltinVariable(
    QList<QShaderDescription::BuiltinVariable> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QShaderDescription::BuiltinVariable, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QShaderDescription_BuiltinVariable() {
  return new QMetaType(QMetaType::fromType<QShaderDescription::BuiltinVariable>());
}

//  the QMetaType of QList<QShaderDescription::BuiltinVariable>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QShaderDescription__BuiltinVariable() {
  return new QMetaType(QMetaType::fromType<QList<QShaderDescription::BuiltinVariable>>());
}

//  the QMetaSequence of QList<QShaderDescription::BuiltinVariable>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QShaderDescription__BuiltinVariable() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QShaderDescription::BuiltinVariable>>());
}
