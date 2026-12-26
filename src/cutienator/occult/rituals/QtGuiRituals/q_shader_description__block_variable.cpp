//  Written by hand on 2026-12-14, on his order of that day: the rituals of
//  QShaderDescription::BlockVariable, a struct Qt writes inside
//  QShaderDescription: one variable of a block of uniforms, of a block of
//  push constants or of a storage block: its name, its type, where it lies
//  in the block and how many bytes it takes. Qt declares it in
//  'rhi/qshaderdescription.h' and gives its objects in the data members
//  'members' of UniformBlock, PushConstantBlock and StorageBlock, and
//  'structMembers' of InOutVariable and of BlockVariable itself. It has data
//  members alone, each read and written by rituals of its own; a member that
//  is a class of Qt is read in place. The last five are those of
//  'QList<QShaderDescription::BlockVariable>', the list of them. The dev
//  tooling writes no ritual file for a class of that folder.
//  Edited by hand on 2026-12-26 (the ledger's P343): 'ritual_meta_type_'.
#include <QtGui/rhi/qshaderdescription.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>
#include <QtCore/qmetacontainer.h>
#include <QtCore/qmetatype.h>
#include <QtCore/qdebug.h>

//  QShaderDescription::BlockVariable::BlockVariable(), which the compiler
//      writes: every data member as Qt's declaration sets it
extern "C" Q_DECL_EXPORT
QShaderDescription::BlockVariable *ritual_cute_shader_block_var_new() {
  return new QShaderDescription::BlockVariable();
}

//  QShaderDescription::BlockVariable::BlockVariable(const
//      QShaderDescription::BlockVariable &other), which the compiler writes
extern "C" Q_DECL_EXPORT
QShaderDescription::BlockVariable *ritual_cute_shader_block_var_copy(
    const QShaderDescription::BlockVariable *other) {
  return new QShaderDescription::BlockVariable(*other);
}

//  QShaderDescription::BlockVariable::~BlockVariable(), which the compiler
//      writes
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_block_var_drop(
    QShaderDescription::BlockVariable *self) {
  delete self;
}

//  reads the data member QByteArray QShaderDescription::BlockVariable::name
//  Gives the address of the member itself, inside the struct.
extern "C" Q_DECL_EXPORT
QByteArray *ritual_cute_shader_block_var_name(
    QShaderDescription::BlockVariable *self) {
  return &self->name;
}

//  writes the data member QByteArray QShaderDescription::BlockVariable::name
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_block_var_set_name(
    QShaderDescription::BlockVariable *self,
    const QByteArray *value) {
  self->name = *value;
}

//  reads the data member VariableType
//      QShaderDescription::BlockVariable::type
extern "C" Q_DECL_EXPORT
int ritual_cute_shader_block_var_type(
    const QShaderDescription::BlockVariable *self) {
  return static_cast<int>(self->type);
}

//  writes the data member VariableType
//      QShaderDescription::BlockVariable::type
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_block_var_set_type(
    QShaderDescription::BlockVariable *self,
    int value) {
  self->type = static_cast<QShaderDescription::VariableType>(value);
}

//  reads the data member int QShaderDescription::BlockVariable::offset
extern "C" Q_DECL_EXPORT
int ritual_cute_shader_block_var_offset(
    const QShaderDescription::BlockVariable *self) {
  return self->offset;
}

//  writes the data member int QShaderDescription::BlockVariable::offset
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_block_var_set_offset(
    QShaderDescription::BlockVariable *self,
    int value) {
  self->offset = value;
}

//  reads the data member int QShaderDescription::BlockVariable::size
extern "C" Q_DECL_EXPORT
int ritual_cute_shader_block_var_size(
    const QShaderDescription::BlockVariable *self) {
  return self->size;
}

//  writes the data member int QShaderDescription::BlockVariable::size
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_block_var_set_size(
    QShaderDescription::BlockVariable *self,
    int value) {
  self->size = value;
}

//  reads the data member QList<int>
//      QShaderDescription::BlockVariable::arrayDims
//  Gives the address of the member itself, inside the struct.
extern "C" Q_DECL_EXPORT
QList<int> *ritual_cute_shader_block_var_array_dims(
    QShaderDescription::BlockVariable *self) {
  return &self->arrayDims;
}

//  writes the data member QList<int>
//      QShaderDescription::BlockVariable::arrayDims
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_block_var_set_array_dims(
    QShaderDescription::BlockVariable *self,
    const QList<int> *value) {
  self->arrayDims = *value;
}

//  reads the data member int QShaderDescription::BlockVariable::arrayStride
extern "C" Q_DECL_EXPORT
int ritual_cute_shader_block_var_array_stride(
    const QShaderDescription::BlockVariable *self) {
  return self->arrayStride;
}

//  writes the data member int QShaderDescription::BlockVariable::arrayStride
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_block_var_set_array_stride(
    QShaderDescription::BlockVariable *self,
    int value) {
  self->arrayStride = value;
}

//  reads the data member int QShaderDescription::BlockVariable::matrixStride
extern "C" Q_DECL_EXPORT
int ritual_cute_shader_block_var_matrix_stride(
    const QShaderDescription::BlockVariable *self) {
  return self->matrixStride;
}

//  writes the data member int
//      QShaderDescription::BlockVariable::matrixStride
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_block_var_set_matrix_stride(
    QShaderDescription::BlockVariable *self,
    int value) {
  self->matrixStride = value;
}

//  reads the data member bool
//      QShaderDescription::BlockVariable::matrixIsRowMajor
extern "C" Q_DECL_EXPORT
bool ritual_cute_shader_block_var_matrix_is_row_major(
    const QShaderDescription::BlockVariable *self) {
  return self->matrixIsRowMajor;
}

//  writes the data member bool
//      QShaderDescription::BlockVariable::matrixIsRowMajor
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_block_var_set_matrix_is_row_major(
    QShaderDescription::BlockVariable *self,
    bool value) {
  self->matrixIsRowMajor = value;
}

//  reads the data member QList<QShaderDescription::BlockVariable>
//      QShaderDescription::BlockVariable::structMembers
//  Gives the address of the member itself, inside the struct.
extern "C" Q_DECL_EXPORT
QList<QShaderDescription::BlockVariable> *
ritual_cute_shader_block_var_struct_members(
    QShaderDescription::BlockVariable *self) {
  return &self->structMembers;
}

//  writes the data member QList<QShaderDescription::BlockVariable>
//      QShaderDescription::BlockVariable::structMembers
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_block_var_set_struct_members(
    QShaderDescription::BlockVariable *self,
    const QList<QShaderDescription::BlockVariable> *value) {
  self->structMembers = *value;
}

//  bool operator==(const QShaderDescription::BlockVariable &lhs, const
//      QShaderDescription::BlockVariable &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_cute_shader_block_var_equal(
    const QShaderDescription::BlockVariable *lhs,
    const QShaderDescription::BlockVariable *rhs) {
  return *lhs == *rhs;
}

//  QList<QShaderDescription::BlockVariable>::QList()
extern "C" Q_DECL_EXPORT
QList<QShaderDescription::BlockVariable> *
ritual_cute_shader_block_var_list_make() {
  return new QList<QShaderDescription::BlockVariable>();
}

//  the QMetaType of QList<QShaderDescription::BlockVariable>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_cute_shader_block_var_list_meta_type() {
  return new QMetaType(
      QMetaType::fromType<QList<QShaderDescription::BlockVariable>>());
}

//  the QMetaSequence of QList<QShaderDescription::BlockVariable>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_cute_shader_block_var_list_meta_sequence() {
  return new QMetaSequence(QMetaSequence::fromContainer<
      QList<QShaderDescription::BlockVariable>>());
}

//  void QList<QShaderDescription::BlockVariable>::append(const
//      QShaderDescription::BlockVariable &value)
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_block_var_list_add(
    QList<QShaderDescription::BlockVariable> *self,
    const QShaderDescription::BlockVariable *element) {
  self->append(*element);
}

//  qsizetype QList<QShaderDescription::BlockVariable>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_cute_shader_block_var_list_size(
    const QList<QShaderDescription::BlockVariable> *self) {
  return self->size();
}

//  const QShaderDescription::BlockVariable
//      &QList<QShaderDescription::BlockVariable>::at(qsizetype i) const
//  Gives a copy, which Python owns.
extern "C" Q_DECL_EXPORT
QShaderDescription::BlockVariable *ritual_cute_shader_block_var_list_at(
    const QList<QShaderDescription::BlockVariable> *self,
    long long index) {
  return new QShaderDescription::BlockVariable(self->at(index));
}

//  QList<QShaderDescription::BlockVariable>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_block_var_list_drop(
    QList<QShaderDescription::BlockVariable> *self) {
  delete self;
}

//  the QMetaType of QShaderDescription::BlockVariable,
//      as QMetaType::fromType gives it, with Qt's operator writing one to
//      a QDebug. By hand on 2026-12-26 (the ledger's P343).
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QShaderDescription_BlockVariable() {
  return new QMetaType(QMetaType::fromType<QShaderDescription::BlockVariable>());
}

