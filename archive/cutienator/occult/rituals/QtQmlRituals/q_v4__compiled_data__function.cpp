//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4compileddata_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4compileddata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  size_t QV4::CompiledData::Function::lineAndStatementNumberOffset() const
extern "C" Q_DECL_EXPORT
size_t ritual_ZNK3QV412CompiledData8Function28lineAndStatementNumberOffsetEv(
    const QV4::CompiledData::Function *self) {
  return self->lineAndStatementNumberOffset();
}

//  size_t QV4::CompiledData::Function::labelInfosOffset() const
extern "C" Q_DECL_EXPORT
size_t ritual_ZNK3QV412CompiledData8Function16labelInfosOffsetEv(
    const QV4::CompiledData::Function *self) {
  return self->labelInfosOffset();
}

//  const Parameter *QV4::CompiledData::Function::formalsTable() const
extern "C" Q_DECL_EXPORT
const QV4::CompiledData::Parameter *ritual_ZNK3QV412CompiledData8Function12formalsTableEv(
    const QV4::CompiledData::Function *self) {
  return self->formalsTable();
}

//  const quint32_le *QV4::CompiledData::Function::localsTable() const
extern "C" Q_DECL_EXPORT
const quint32_le *ritual_ZNK3QV412CompiledData8Function11localsTableEv(
    const QV4::CompiledData::Function *self) {
  return self->localsTable();
}

//  const CodeOffsetToLineAndStatement
//      *QV4::CompiledData::Function::lineAndStatementNumberTable() const
extern "C" Q_DECL_EXPORT
const QV4::CompiledData::CodeOffsetToLineAndStatement *ritual_ZNK3QV412CompiledData8Function27lineAndStatementNumberTableEv(
    const QV4::CompiledData::Function *self) {
  return self->lineAndStatementNumberTable();
}

//  const Parameter *QV4::CompiledData::Function::formalsBegin() const
extern "C" Q_DECL_EXPORT
const QV4::CompiledData::Parameter *ritual_ZNK3QV412CompiledData8Function12formalsBeginEv(
    const QV4::CompiledData::Function *self) {
  return self->formalsBegin();
}

//  const Parameter *QV4::CompiledData::Function::formalsEnd() const
extern "C" Q_DECL_EXPORT
const QV4::CompiledData::Parameter *ritual_ZNK3QV412CompiledData8Function10formalsEndEv(
    const QV4::CompiledData::Function *self) {
  return self->formalsEnd();
}

//  const quint32_le *QV4::CompiledData::Function::labelInfoTable() const
extern "C" Q_DECL_EXPORT
const quint32_le *ritual_ZNK3QV412CompiledData8Function14labelInfoTableEv(
    const QV4::CompiledData::Function *self) {
  return self->labelInfoTable();
}

//  const char *QV4::CompiledData::Function::code() const
extern "C" Q_DECL_EXPORT
const char *ritual_ZNK3QV412CompiledData8Function4codeEv(
    const QV4::CompiledData::Function *self) {
  return self->code();
}

//  int QV4::CompiledData::Function::calculateSize(int nFormals, int nLocals,
//      int nLinesAndStatements, int labelInfoSize, int codeSize)
extern "C" Q_DECL_EXPORT
int ritual_ZN3QV412CompiledData8Function13calculateSizeEiiiii(
    int nFormals,
    int nLocals,
    int nLinesAndStatements,
    int labelInfoSize,
    int codeSize) {
  return QV4::CompiledData::Function::calculateSize(
      nFormals,
      nLocals,
      nLinesAndStatements,
      labelInfoSize,
      codeSize);
}

//  size_t QV4::CompiledData::Function::align(size_t a)
extern "C" Q_DECL_EXPORT
size_t ritual_ZN3QV412CompiledData8Function5alignEm(size_t a) {
  return QV4::CompiledData::Function::align(a);
}

//  QV4::CompiledData::Function::~Function()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV412CompiledData8FunctionD1Ev(
    QV4::CompiledData::Function *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::CompiledData::Function::Function()
extern "C" Q_DECL_EXPORT
QV4::CompiledData::Function *ritual_ZN3QV412CompiledData8FunctionC1Ev() {
  return new QV4::CompiledData::Function();
}

//  QV4::CompiledData::Function::Function(const QV4::CompiledData::Function
//      &other)
extern "C" Q_DECL_EXPORT
QV4::CompiledData::Function *ritual_ZN3QV412CompiledData8FunctionC1ERKS1_(
    const QV4::CompiledData::Function *other) {
  return new QV4::CompiledData::Function(*other);
}

//  reads the data member ParameterType
//      QV4::CompiledData::Function::returnType
extern "C" Q_DECL_EXPORT
QV4::CompiledData::ParameterType *ritual_get_3QV412CompiledData8Function10returnType(
    QV4::CompiledData::Function *self) {
  return &self->returnType;
}

//  writes the data member ParameterType
//      QV4::CompiledData::Function::returnType
extern "C" Q_DECL_EXPORT
void ritual_set_3QV412CompiledData8Function10returnType(
    QV4::CompiledData::Function *self,
    const QV4::CompiledData::ParameterType *value) {
  self->returnType = *value;
}

//  reads the data member Location QV4::CompiledData::Function::location
extern "C" Q_DECL_EXPORT
QV4::CompiledData::Location *ritual_get_3QV412CompiledData8Function8location(
    QV4::CompiledData::Function *self) {
  return &self->location;
}

//  writes the data member Location QV4::CompiledData::Function::location
extern "C" Q_DECL_EXPORT
void ritual_set_3QV412CompiledData8Function8location(
    QV4::CompiledData::Function *self,
    const QV4::CompiledData::Location *value) {
  self->location = *value;
}

//  reads the data member quint8 QV4::CompiledData::Function::flags
extern "C" Q_DECL_EXPORT
quint8 ritual_get_3QV412CompiledData8Function5flags(
    QV4::CompiledData::Function *self) {
  return self->flags;
}

//  writes the data member quint8 QV4::CompiledData::Function::flags
extern "C" Q_DECL_EXPORT
void ritual_set_3QV412CompiledData8Function5flags(
    QV4::CompiledData::Function *self,
    quint8 value) {
  self->flags = value;
}

//  reads the data member quint8 QV4::CompiledData::Function::padding1
extern "C" Q_DECL_EXPORT
quint8 ritual_get_3QV412CompiledData8Function8padding1(
    QV4::CompiledData::Function *self) {
  return self->padding1;
}

//  writes the data member quint8 QV4::CompiledData::Function::padding1
extern "C" Q_DECL_EXPORT
void ritual_set_3QV412CompiledData8Function8padding1(
    QV4::CompiledData::Function *self,
    quint8 value) {
  self->padding1 = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::CompiledData::Function, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_CompiledData_Function() {
  return new QMetaType(QMetaType::fromType<QV4::CompiledData::Function>());
}
