//  Written by hand on 2026-12-14, on his order of that day: the rituals of
//  QShaderDescription::UniformBlock, a struct Qt writes inside
//  QShaderDescription: one block of uniforms a shader reads: its names, how
//  many bytes it takes, the binding it is at, and its variables. Qt declares
//  it in 'rhi/qshaderdescription.h' and gives its objects in
//  'QShaderDescription::uniformBlocks'. It has data members alone, each read
//  and written by rituals of its own; a member that is a class of Qt is read
//  in place. The last five are those of
//  'QList<QShaderDescription::UniformBlock>', the list of them. The dev
//  tooling writes no ritual file for a class of that folder.
//  Edited by hand on 2026-12-26 (the ledger's P343): 'ritual_meta_type_'.
#include <QtGui/rhi/qshaderdescription.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>
#include <QtCore/qmetacontainer.h>
#include <QtCore/qmetatype.h>
#include <QtCore/qdebug.h>

//  QShaderDescription::UniformBlock::UniformBlock(), which the compiler
//      writes: every data member as Qt's declaration sets it
extern "C" Q_DECL_EXPORT
QShaderDescription::UniformBlock *ritual_cute_shader_uniform_block_new() {
  return new QShaderDescription::UniformBlock();
}

//  QShaderDescription::UniformBlock::UniformBlock(const
//      QShaderDescription::UniformBlock &other), which the compiler writes
extern "C" Q_DECL_EXPORT
QShaderDescription::UniformBlock *ritual_cute_shader_uniform_block_copy(
    const QShaderDescription::UniformBlock *other) {
  return new QShaderDescription::UniformBlock(*other);
}

//  QShaderDescription::UniformBlock::~UniformBlock(), which the compiler
//      writes
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_uniform_block_drop(
    QShaderDescription::UniformBlock *self) {
  delete self;
}

//  reads the data member QByteArray
//      QShaderDescription::UniformBlock::blockName
//  Gives the address of the member itself, inside the struct.
extern "C" Q_DECL_EXPORT
QByteArray *ritual_cute_shader_uniform_block_block_name(
    QShaderDescription::UniformBlock *self) {
  return &self->blockName;
}

//  writes the data member QByteArray
//      QShaderDescription::UniformBlock::blockName
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_uniform_block_set_block_name(
    QShaderDescription::UniformBlock *self,
    const QByteArray *value) {
  self->blockName = *value;
}

//  reads the data member QByteArray
//      QShaderDescription::UniformBlock::structName
//  Gives the address of the member itself, inside the struct.
extern "C" Q_DECL_EXPORT
QByteArray *ritual_cute_shader_uniform_block_struct_name(
    QShaderDescription::UniformBlock *self) {
  return &self->structName;
}

//  writes the data member QByteArray
//      QShaderDescription::UniformBlock::structName
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_uniform_block_set_struct_name(
    QShaderDescription::UniformBlock *self,
    const QByteArray *value) {
  self->structName = *value;
}

//  reads the data member int QShaderDescription::UniformBlock::size
extern "C" Q_DECL_EXPORT
int ritual_cute_shader_uniform_block_size(
    const QShaderDescription::UniformBlock *self) {
  return self->size;
}

//  writes the data member int QShaderDescription::UniformBlock::size
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_uniform_block_set_size(
    QShaderDescription::UniformBlock *self,
    int value) {
  self->size = value;
}

//  reads the data member int QShaderDescription::UniformBlock::binding
extern "C" Q_DECL_EXPORT
int ritual_cute_shader_uniform_block_binding(
    const QShaderDescription::UniformBlock *self) {
  return self->binding;
}

//  writes the data member int QShaderDescription::UniformBlock::binding
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_uniform_block_set_binding(
    QShaderDescription::UniformBlock *self,
    int value) {
  self->binding = value;
}

//  reads the data member int QShaderDescription::UniformBlock::descriptorSet
extern "C" Q_DECL_EXPORT
int ritual_cute_shader_uniform_block_descriptor_set(
    const QShaderDescription::UniformBlock *self) {
  return self->descriptorSet;
}

//  writes the data member int
//      QShaderDescription::UniformBlock::descriptorSet
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_uniform_block_set_descriptor_set(
    QShaderDescription::UniformBlock *self,
    int value) {
  self->descriptorSet = value;
}

//  reads the data member QList<QShaderDescription::BlockVariable>
//      QShaderDescription::UniformBlock::members
//  Gives the address of the member itself, inside the struct.
extern "C" Q_DECL_EXPORT
QList<QShaderDescription::BlockVariable> *
ritual_cute_shader_uniform_block_members(
    QShaderDescription::UniformBlock *self) {
  return &self->members;
}

//  writes the data member QList<QShaderDescription::BlockVariable>
//      QShaderDescription::UniformBlock::members
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_uniform_block_set_members(
    QShaderDescription::UniformBlock *self,
    const QList<QShaderDescription::BlockVariable> *value) {
  self->members = *value;
}

//  bool operator==(const QShaderDescription::UniformBlock &lhs, const
//      QShaderDescription::UniformBlock &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_cute_shader_uniform_block_equal(
    const QShaderDescription::UniformBlock *lhs,
    const QShaderDescription::UniformBlock *rhs) {
  return *lhs == *rhs;
}

//  QList<QShaderDescription::UniformBlock>::QList()
extern "C" Q_DECL_EXPORT
QList<QShaderDescription::UniformBlock> *
ritual_cute_shader_uniform_block_list_make() {
  return new QList<QShaderDescription::UniformBlock>();
}

//  the QMetaType of QList<QShaderDescription::UniformBlock>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_cute_shader_uniform_block_list_meta_type() {
  return new QMetaType(
      QMetaType::fromType<QList<QShaderDescription::UniformBlock>>());
}

//  the QMetaSequence of QList<QShaderDescription::UniformBlock>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_cute_shader_uniform_block_list_meta_sequence() {
  return new QMetaSequence(QMetaSequence::fromContainer<
      QList<QShaderDescription::UniformBlock>>());
}

//  void QList<QShaderDescription::UniformBlock>::append(const
//      QShaderDescription::UniformBlock &value)
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_uniform_block_list_add(
    QList<QShaderDescription::UniformBlock> *self,
    const QShaderDescription::UniformBlock *element) {
  self->append(*element);
}

//  qsizetype QList<QShaderDescription::UniformBlock>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_cute_shader_uniform_block_list_size(
    const QList<QShaderDescription::UniformBlock> *self) {
  return self->size();
}

//  const QShaderDescription::UniformBlock
//      &QList<QShaderDescription::UniformBlock>::at(qsizetype i) const
//  Gives a copy, which Python owns.
extern "C" Q_DECL_EXPORT
QShaderDescription::UniformBlock *ritual_cute_shader_uniform_block_list_at(
    const QList<QShaderDescription::UniformBlock> *self,
    long long index) {
  return new QShaderDescription::UniformBlock(self->at(index));
}

//  QList<QShaderDescription::UniformBlock>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_uniform_block_list_drop(
    QList<QShaderDescription::UniformBlock> *self) {
  delete self;
}

//  the QMetaType of QShaderDescription::UniformBlock,
//      as QMetaType::fromType gives it, with Qt's operator writing one to
//      a QDebug. By hand on 2026-12-26 (the ledger's P343).
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QShaderDescription_UniformBlock() {
  return new QMetaType(QMetaType::fromType<QShaderDescription::UniformBlock>());
}

