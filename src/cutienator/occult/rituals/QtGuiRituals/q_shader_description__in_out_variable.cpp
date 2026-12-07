//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qshaderdescription.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qshaderdescription.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QShaderDescription::InOutVariable::~InOutVariable()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QShaderDescription13InOutVariableD1Ev(
    QShaderDescription::InOutVariable *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>

//  QShaderDescription::InOutVariable::InOutVariable()
extern "C" Q_DECL_EXPORT
QShaderDescription::InOutVariable *ritual_ZN18QShaderDescription13InOutVariableC1Ev() {
  return new QShaderDescription::InOutVariable();
}

//  QShaderDescription::InOutVariable::InOutVariable(const
//      QShaderDescription::InOutVariable &other)
extern "C" Q_DECL_EXPORT
QShaderDescription::InOutVariable *ritual_ZN18QShaderDescription13InOutVariableC1ERKS0_(
    const QShaderDescription::InOutVariable *other) {
  return new QShaderDescription::InOutVariable(*other);
}

//  reads the data member QByteArray QShaderDescription::InOutVariable::name
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_18QShaderDescription13InOutVariable4name(
    QShaderDescription::InOutVariable *self) {
  return &self->name;
}

//  writes the data member QByteArray QShaderDescription::InOutVariable::name
extern "C" Q_DECL_EXPORT
void ritual_set_18QShaderDescription13InOutVariable4name(
    QShaderDescription::InOutVariable *self,
    const QByteArray *value) {
  self->name = *value;
}

//  reads the data member VariableType
//      QShaderDescription::InOutVariable::type
extern "C" Q_DECL_EXPORT
QShaderDescription::VariableType ritual_get_18QShaderDescription13InOutVariable4type(
    QShaderDescription::InOutVariable *self) {
  return self->type;
}

//  writes the data member VariableType
//      QShaderDescription::InOutVariable::type
extern "C" Q_DECL_EXPORT
void ritual_set_18QShaderDescription13InOutVariable4type(
    QShaderDescription::InOutVariable *self,
    QShaderDescription::VariableType value) {
  self->type = value;
}

//  reads the data member int QShaderDescription::InOutVariable::location
extern "C" Q_DECL_EXPORT
int ritual_get_18QShaderDescription13InOutVariable8location(
    QShaderDescription::InOutVariable *self) {
  return self->location;
}

//  writes the data member int QShaderDescription::InOutVariable::location
extern "C" Q_DECL_EXPORT
void ritual_set_18QShaderDescription13InOutVariable8location(
    QShaderDescription::InOutVariable *self,
    int value) {
  self->location = value;
}

//  reads the data member int QShaderDescription::InOutVariable::binding
extern "C" Q_DECL_EXPORT
int ritual_get_18QShaderDescription13InOutVariable7binding(
    QShaderDescription::InOutVariable *self) {
  return self->binding;
}

//  writes the data member int QShaderDescription::InOutVariable::binding
extern "C" Q_DECL_EXPORT
void ritual_set_18QShaderDescription13InOutVariable7binding(
    QShaderDescription::InOutVariable *self,
    int value) {
  self->binding = value;
}

//  reads the data member int
//      QShaderDescription::InOutVariable::descriptorSet
extern "C" Q_DECL_EXPORT
int ritual_get_18QShaderDescription13InOutVariable13descriptorSet(
    QShaderDescription::InOutVariable *self) {
  return self->descriptorSet;
}

//  writes the data member int
//      QShaderDescription::InOutVariable::descriptorSet
extern "C" Q_DECL_EXPORT
void ritual_set_18QShaderDescription13InOutVariable13descriptorSet(
    QShaderDescription::InOutVariable *self,
    int value) {
  self->descriptorSet = value;
}

//  reads the data member ImageFormat
//      QShaderDescription::InOutVariable::imageFormat
extern "C" Q_DECL_EXPORT
QShaderDescription::ImageFormat ritual_get_18QShaderDescription13InOutVariable11imageFormat(
    QShaderDescription::InOutVariable *self) {
  return self->imageFormat;
}

//  writes the data member ImageFormat
//      QShaderDescription::InOutVariable::imageFormat
extern "C" Q_DECL_EXPORT
void ritual_set_18QShaderDescription13InOutVariable11imageFormat(
    QShaderDescription::InOutVariable *self,
    QShaderDescription::ImageFormat value) {
  self->imageFormat = value;
}

//  reads the data member ImageFlags
//      QShaderDescription::InOutVariable::imageFlags
extern "C" Q_DECL_EXPORT
int ritual_get_18QShaderDescription13InOutVariable10imageFlags(
    QShaderDescription::InOutVariable *self) {
  return static_cast<int>(self->imageFlags.toInt());
}

//  writes the data member ImageFlags
//      QShaderDescription::InOutVariable::imageFlags
extern "C" Q_DECL_EXPORT
void ritual_set_18QShaderDescription13InOutVariable10imageFlags(
    QShaderDescription::InOutVariable *self,
    int value) {
  self->imageFlags = QFlags<QShaderDescription::ImageFlag>::fromInt(value);
}

//  reads the data member QList<int>
//      QShaderDescription::InOutVariable::arrayDims
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_18QShaderDescription13InOutVariable9arrayDims(
    QShaderDescription::InOutVariable *self) {
  return &self->arrayDims;
}

//  writes the data member QList<int>
//      QShaderDescription::InOutVariable::arrayDims
extern "C" Q_DECL_EXPORT
void ritual_set_18QShaderDescription13InOutVariable9arrayDims(
    QShaderDescription::InOutVariable *self,
    const QList<int> *value) {
  self->arrayDims = *value;
}

//  reads the data member bool QShaderDescription::InOutVariable::perPatch
extern "C" Q_DECL_EXPORT
bool ritual_get_18QShaderDescription13InOutVariable8perPatch(
    QShaderDescription::InOutVariable *self) {
  return self->perPatch;
}

//  writes the data member bool QShaderDescription::InOutVariable::perPatch
extern "C" Q_DECL_EXPORT
void ritual_set_18QShaderDescription13InOutVariable8perPatch(
    QShaderDescription::InOutVariable *self,
    bool value) {
  self->perPatch = value;
}

//  reads the data member QList<BlockVariable>
//      QShaderDescription::InOutVariable::structMembers
extern "C" Q_DECL_EXPORT
QList<QShaderDescription::BlockVariable> *ritual_get_18QShaderDescription13InOutVariable13structMembers(
    QShaderDescription::InOutVariable *self) {
  return &self->structMembers;
}

//  writes the data member QList<BlockVariable>
//      QShaderDescription::InOutVariable::structMembers
extern "C" Q_DECL_EXPORT
void ritual_set_18QShaderDescription13InOutVariable13structMembers(
    QShaderDescription::InOutVariable *self,
    const QList<QShaderDescription::BlockVariable> *value) {
  self->structMembers = *value;
}

//  QList<QShaderDescription::InOutVariable>::QList()
extern "C" Q_DECL_EXPORT
QList<QShaderDescription::InOutVariable> *ritual_list_make_QShaderDescription__InOutVariable() {
  return new QList<QShaderDescription::InOutVariable>();
}

//  void QList<QShaderDescription::InOutVariable>::append(const
//      QShaderDescription::InOutVariable &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QShaderDescription__InOutVariable(
    QList<QShaderDescription::InOutVariable> *self,
    const QShaderDescription::InOutVariable *element) {
  self->append(*element);
}

//  qsizetype QList<QShaderDescription::InOutVariable>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QShaderDescription__InOutVariable(
    const QList<QShaderDescription::InOutVariable> *self) {
  return self->size();
}

//  const QShaderDescription::InOutVariable
//      &QList<QShaderDescription::InOutVariable>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QShaderDescription::InOutVariable *ritual_list_at_QShaderDescription__InOutVariable(
    const QList<QShaderDescription::InOutVariable> *self,
    long long index) {
  return new QShaderDescription::InOutVariable(self->at(index));
}

//  QList<QShaderDescription::InOutVariable>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QShaderDescription__InOutVariable(
    QList<QShaderDescription::InOutVariable> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QShaderDescription::InOutVariable, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QShaderDescription_InOutVariable() {
  return new QMetaType(QMetaType::fromType<QShaderDescription::InOutVariable>());
}

//  the QMetaType of QList<QShaderDescription::InOutVariable>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QShaderDescription__InOutVariable() {
  return new QMetaType(QMetaType::fromType<QList<QShaderDescription::InOutVariable>>());
}

//  the QMetaSequence of QList<QShaderDescription::InOutVariable>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QShaderDescription__InOutVariable() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QShaderDescription::InOutVariable>>());
}
