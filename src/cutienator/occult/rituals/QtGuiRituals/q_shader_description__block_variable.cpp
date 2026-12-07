//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qshaderdescription.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qshaderdescription.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QShaderDescription::BlockVariable::~BlockVariable()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QShaderDescription13BlockVariableD1Ev(
    QShaderDescription::BlockVariable *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>

//  QShaderDescription::BlockVariable::BlockVariable()
extern "C" Q_DECL_EXPORT
QShaderDescription::BlockVariable *ritual_ZN18QShaderDescription13BlockVariableC1Ev() {
  return new QShaderDescription::BlockVariable();
}

//  QShaderDescription::BlockVariable::BlockVariable(const
//      QShaderDescription::BlockVariable &other)
extern "C" Q_DECL_EXPORT
QShaderDescription::BlockVariable *ritual_ZN18QShaderDescription13BlockVariableC1ERKS0_(
    const QShaderDescription::BlockVariable *other) {
  return new QShaderDescription::BlockVariable(*other);
}

//  reads the data member QByteArray QShaderDescription::BlockVariable::name
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_18QShaderDescription13BlockVariable4name(
    QShaderDescription::BlockVariable *self) {
  return &self->name;
}

//  writes the data member QByteArray QShaderDescription::BlockVariable::name
extern "C" Q_DECL_EXPORT
void ritual_set_18QShaderDescription13BlockVariable4name(
    QShaderDescription::BlockVariable *self,
    const QByteArray *value) {
  self->name = *value;
}

//  reads the data member VariableType
//      QShaderDescription::BlockVariable::type
extern "C" Q_DECL_EXPORT
QShaderDescription::VariableType ritual_get_18QShaderDescription13BlockVariable4type(
    QShaderDescription::BlockVariable *self) {
  return self->type;
}

//  writes the data member VariableType
//      QShaderDescription::BlockVariable::type
extern "C" Q_DECL_EXPORT
void ritual_set_18QShaderDescription13BlockVariable4type(
    QShaderDescription::BlockVariable *self,
    QShaderDescription::VariableType value) {
  self->type = value;
}

//  reads the data member int QShaderDescription::BlockVariable::offset
extern "C" Q_DECL_EXPORT
int ritual_get_18QShaderDescription13BlockVariable6offset(
    QShaderDescription::BlockVariable *self) {
  return self->offset;
}

//  writes the data member int QShaderDescription::BlockVariable::offset
extern "C" Q_DECL_EXPORT
void ritual_set_18QShaderDescription13BlockVariable6offset(
    QShaderDescription::BlockVariable *self,
    int value) {
  self->offset = value;
}

//  reads the data member int QShaderDescription::BlockVariable::size
extern "C" Q_DECL_EXPORT
int ritual_get_18QShaderDescription13BlockVariable4size(
    QShaderDescription::BlockVariable *self) {
  return self->size;
}

//  writes the data member int QShaderDescription::BlockVariable::size
extern "C" Q_DECL_EXPORT
void ritual_set_18QShaderDescription13BlockVariable4size(
    QShaderDescription::BlockVariable *self,
    int value) {
  self->size = value;
}

//  reads the data member QList<int>
//      QShaderDescription::BlockVariable::arrayDims
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_18QShaderDescription13BlockVariable9arrayDims(
    QShaderDescription::BlockVariable *self) {
  return &self->arrayDims;
}

//  writes the data member QList<int>
//      QShaderDescription::BlockVariable::arrayDims
extern "C" Q_DECL_EXPORT
void ritual_set_18QShaderDescription13BlockVariable9arrayDims(
    QShaderDescription::BlockVariable *self,
    const QList<int> *value) {
  self->arrayDims = *value;
}

//  reads the data member int QShaderDescription::BlockVariable::arrayStride
extern "C" Q_DECL_EXPORT
int ritual_get_18QShaderDescription13BlockVariable11arrayStride(
    QShaderDescription::BlockVariable *self) {
  return self->arrayStride;
}

//  writes the data member int QShaderDescription::BlockVariable::arrayStride
extern "C" Q_DECL_EXPORT
void ritual_set_18QShaderDescription13BlockVariable11arrayStride(
    QShaderDescription::BlockVariable *self,
    int value) {
  self->arrayStride = value;
}

//  reads the data member int QShaderDescription::BlockVariable::matrixStride
extern "C" Q_DECL_EXPORT
int ritual_get_18QShaderDescription13BlockVariable12matrixStride(
    QShaderDescription::BlockVariable *self) {
  return self->matrixStride;
}

//  writes the data member int
//      QShaderDescription::BlockVariable::matrixStride
extern "C" Q_DECL_EXPORT
void ritual_set_18QShaderDescription13BlockVariable12matrixStride(
    QShaderDescription::BlockVariable *self,
    int value) {
  self->matrixStride = value;
}

//  reads the data member bool
//      QShaderDescription::BlockVariable::matrixIsRowMajor
extern "C" Q_DECL_EXPORT
bool ritual_get_18QShaderDescription13BlockVariable16matrixIsRowMajor(
    QShaderDescription::BlockVariable *self) {
  return self->matrixIsRowMajor;
}

//  writes the data member bool
//      QShaderDescription::BlockVariable::matrixIsRowMajor
extern "C" Q_DECL_EXPORT
void ritual_set_18QShaderDescription13BlockVariable16matrixIsRowMajor(
    QShaderDescription::BlockVariable *self,
    bool value) {
  self->matrixIsRowMajor = value;
}

//  reads the data member QList<BlockVariable>
//      QShaderDescription::BlockVariable::structMembers
extern "C" Q_DECL_EXPORT
QList<QShaderDescription::BlockVariable> *ritual_get_18QShaderDescription13BlockVariable13structMembers(
    QShaderDescription::BlockVariable *self) {
  return &self->structMembers;
}

//  writes the data member QList<BlockVariable>
//      QShaderDescription::BlockVariable::structMembers
extern "C" Q_DECL_EXPORT
void ritual_set_18QShaderDescription13BlockVariable13structMembers(
    QShaderDescription::BlockVariable *self,
    const QList<QShaderDescription::BlockVariable> *value) {
  self->structMembers = *value;
}

//  QList<QShaderDescription::BlockVariable>::QList()
extern "C" Q_DECL_EXPORT
QList<QShaderDescription::BlockVariable> *ritual_list_make_QShaderDescription__BlockVariable() {
  return new QList<QShaderDescription::BlockVariable>();
}

//  void QList<QShaderDescription::BlockVariable>::append(const
//      QShaderDescription::BlockVariable &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QShaderDescription__BlockVariable(
    QList<QShaderDescription::BlockVariable> *self,
    const QShaderDescription::BlockVariable *element) {
  self->append(*element);
}

//  qsizetype QList<QShaderDescription::BlockVariable>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QShaderDescription__BlockVariable(
    const QList<QShaderDescription::BlockVariable> *self) {
  return self->size();
}

//  const QShaderDescription::BlockVariable
//      &QList<QShaderDescription::BlockVariable>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QShaderDescription::BlockVariable *ritual_list_at_QShaderDescription__BlockVariable(
    const QList<QShaderDescription::BlockVariable> *self,
    long long index) {
  return new QShaderDescription::BlockVariable(self->at(index));
}

//  QList<QShaderDescription::BlockVariable>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QShaderDescription__BlockVariable(
    QList<QShaderDescription::BlockVariable> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QShaderDescription::BlockVariable, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QShaderDescription_BlockVariable() {
  return new QMetaType(QMetaType::fromType<QShaderDescription::BlockVariable>());
}

//  the QMetaType of QList<QShaderDescription::BlockVariable>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QShaderDescription__BlockVariable() {
  return new QMetaType(QMetaType::fromType<QList<QShaderDescription::BlockVariable>>());
}

//  the QMetaSequence of QList<QShaderDescription::BlockVariable>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QShaderDescription__BlockVariable() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QShaderDescription::BlockVariable>>());
}
