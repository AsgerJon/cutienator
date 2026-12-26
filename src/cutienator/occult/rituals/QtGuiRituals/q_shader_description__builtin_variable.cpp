//  Written by hand on 2026-12-14, on his order of that day: the rituals of
//  QShaderDescription::BuiltinVariable, a struct Qt writes inside
//  QShaderDescription: one variable the shading language itself has that a
//  shader reads or writes, as the position of a corner: which one, and its
//  type. Qt declares it in 'rhi/qshaderdescription.h' and gives its objects
//  in 'QShaderDescription::inputBuiltinVariables' and
//  'outputBuiltinVariables'. It has data members alone, each read and
//  written by rituals of its own; a member that is a class of Qt is read in
//  place. The last five are those of
//  'QList<QShaderDescription::BuiltinVariable>', the list of them. The dev
//  tooling writes no ritual file for a class of that folder.
//  Edited by hand on 2026-12-26 (the ledger's P343): 'ritual_meta_type_'.
#include <QtGui/rhi/qshaderdescription.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>
#include <QtCore/qmetacontainer.h>
#include <QtCore/qmetatype.h>
#include <QtCore/qdebug.h>

//  QShaderDescription::BuiltinVariable::BuiltinVariable(), which the
//      compiler writes: 'type' and 'varType', which Qt's declaration sets
//      nothing for, are zero, as C++ makes them of 'BuiltinVariable()'
extern "C" Q_DECL_EXPORT
QShaderDescription::BuiltinVariable *ritual_cute_shader_builtin_var_new() {
  return new QShaderDescription::BuiltinVariable();
}

//  QShaderDescription::BuiltinVariable::BuiltinVariable(const
//      QShaderDescription::BuiltinVariable &other), which the compiler
//      writes
extern "C" Q_DECL_EXPORT
QShaderDescription::BuiltinVariable *ritual_cute_shader_builtin_var_copy(
    const QShaderDescription::BuiltinVariable *other) {
  return new QShaderDescription::BuiltinVariable(*other);
}

//  QShaderDescription::BuiltinVariable::~BuiltinVariable(), which the
//      compiler writes
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_builtin_var_drop(
    QShaderDescription::BuiltinVariable *self) {
  delete self;
}

//  reads the data member BuiltinType
//      QShaderDescription::BuiltinVariable::type
extern "C" Q_DECL_EXPORT
int ritual_cute_shader_builtin_var_type(
    const QShaderDescription::BuiltinVariable *self) {
  return static_cast<int>(self->type);
}

//  writes the data member BuiltinType
//      QShaderDescription::BuiltinVariable::type
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_builtin_var_set_type(
    QShaderDescription::BuiltinVariable *self,
    int value) {
  self->type = static_cast<QShaderDescription::BuiltinType>(value);
}

//  reads the data member VariableType
//      QShaderDescription::BuiltinVariable::varType
extern "C" Q_DECL_EXPORT
int ritual_cute_shader_builtin_var_var_type(
    const QShaderDescription::BuiltinVariable *self) {
  return static_cast<int>(self->varType);
}

//  writes the data member VariableType
//      QShaderDescription::BuiltinVariable::varType
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_builtin_var_set_var_type(
    QShaderDescription::BuiltinVariable *self,
    int value) {
  self->varType = static_cast<QShaderDescription::VariableType>(value);
}

//  reads the data member QList<int>
//      QShaderDescription::BuiltinVariable::arrayDims
//  Gives the address of the member itself, inside the struct.
extern "C" Q_DECL_EXPORT
QList<int> *ritual_cute_shader_builtin_var_array_dims(
    QShaderDescription::BuiltinVariable *self) {
  return &self->arrayDims;
}

//  writes the data member QList<int>
//      QShaderDescription::BuiltinVariable::arrayDims
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_builtin_var_set_array_dims(
    QShaderDescription::BuiltinVariable *self,
    const QList<int> *value) {
  self->arrayDims = *value;
}

//  bool operator==(const QShaderDescription::BuiltinVariable &lhs, const
//      QShaderDescription::BuiltinVariable &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_cute_shader_builtin_var_equal(
    const QShaderDescription::BuiltinVariable *lhs,
    const QShaderDescription::BuiltinVariable *rhs) {
  return *lhs == *rhs;
}

//  QList<QShaderDescription::BuiltinVariable>::QList()
extern "C" Q_DECL_EXPORT
QList<QShaderDescription::BuiltinVariable> *
ritual_cute_shader_builtin_var_list_make() {
  return new QList<QShaderDescription::BuiltinVariable>();
}

//  the QMetaType of QList<QShaderDescription::BuiltinVariable>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_cute_shader_builtin_var_list_meta_type() {
  return new QMetaType(
      QMetaType::fromType<QList<QShaderDescription::BuiltinVariable>>());
}

//  the QMetaSequence of QList<QShaderDescription::BuiltinVariable>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_cute_shader_builtin_var_list_meta_sequence() {
  return new QMetaSequence(QMetaSequence::fromContainer<
      QList<QShaderDescription::BuiltinVariable>>());
}

//  void QList<QShaderDescription::BuiltinVariable>::append(const
//      QShaderDescription::BuiltinVariable &value)
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_builtin_var_list_add(
    QList<QShaderDescription::BuiltinVariable> *self,
    const QShaderDescription::BuiltinVariable *element) {
  self->append(*element);
}

//  qsizetype QList<QShaderDescription::BuiltinVariable>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_cute_shader_builtin_var_list_size(
    const QList<QShaderDescription::BuiltinVariable> *self) {
  return self->size();
}

//  const QShaderDescription::BuiltinVariable
//      &QList<QShaderDescription::BuiltinVariable>::at(qsizetype i) const
//  Gives a copy, which Python owns.
extern "C" Q_DECL_EXPORT
QShaderDescription::BuiltinVariable *ritual_cute_shader_builtin_var_list_at(
    const QList<QShaderDescription::BuiltinVariable> *self,
    long long index) {
  return new QShaderDescription::BuiltinVariable(self->at(index));
}

//  QList<QShaderDescription::BuiltinVariable>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_builtin_var_list_drop(
    QList<QShaderDescription::BuiltinVariable> *self) {
  delete self;
}

//  the QMetaType of QShaderDescription::BuiltinVariable,
//      as QMetaType::fromType gives it, with Qt's operator writing one to
//      a QDebug. By hand on 2026-12-26 (the ledger's P343).
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QShaderDescription_BuiltinVariable() {
  return new QMetaType(QMetaType::fromType<QShaderDescription::BuiltinVariable>());
}

