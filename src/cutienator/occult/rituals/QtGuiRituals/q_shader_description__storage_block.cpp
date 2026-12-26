//  Written by hand on 2026-12-14, on his order of that day: the rituals of
//  QShaderDescription::StorageBlock, a struct Qt writes inside
//  QShaderDescription: one storage block a shader reads or writes: its
//  names, how many bytes of it are known, the binding it is at, and its
//  variables. Qt declares it in 'rhi/qshaderdescription.h' and gives its
//  objects in 'QShaderDescription::storageBlocks'. It has data members
//  alone, each read and written by rituals of its own; a member that is a
//  class of Qt is read in place. The last five are those of
//  'QList<QShaderDescription::StorageBlock>', the list of them. The dev
//  tooling writes no ritual file for a class of that folder.
//  Edited by hand on 2026-12-26 (the ledger's P343): 'ritual_meta_type_'.
#include <QtGui/rhi/qshaderdescription.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>
#include <QtCore/qmetacontainer.h>
#include <QtCore/qmetatype.h>
#include <QtCore/qdebug.h>

//  QShaderDescription::StorageBlock::StorageBlock(), which the compiler
//      writes: every data member as Qt's declaration sets it
extern "C" Q_DECL_EXPORT
QShaderDescription::StorageBlock *ritual_cute_shader_storage_block_new() {
  return new QShaderDescription::StorageBlock();
}

//  QShaderDescription::StorageBlock::StorageBlock(const
//      QShaderDescription::StorageBlock &other), which the compiler writes
extern "C" Q_DECL_EXPORT
QShaderDescription::StorageBlock *ritual_cute_shader_storage_block_copy(
    const QShaderDescription::StorageBlock *other) {
  return new QShaderDescription::StorageBlock(*other);
}

//  QShaderDescription::StorageBlock::~StorageBlock(), which the compiler
//      writes
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_storage_block_drop(
    QShaderDescription::StorageBlock *self) {
  delete self;
}

//  reads the data member QByteArray
//      QShaderDescription::StorageBlock::blockName
//  Gives the address of the member itself, inside the struct.
extern "C" Q_DECL_EXPORT
QByteArray *ritual_cute_shader_storage_block_block_name(
    QShaderDescription::StorageBlock *self) {
  return &self->blockName;
}

//  writes the data member QByteArray
//      QShaderDescription::StorageBlock::blockName
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_storage_block_set_block_name(
    QShaderDescription::StorageBlock *self,
    const QByteArray *value) {
  self->blockName = *value;
}

//  reads the data member QByteArray
//      QShaderDescription::StorageBlock::instanceName
//  Gives the address of the member itself, inside the struct.
extern "C" Q_DECL_EXPORT
QByteArray *ritual_cute_shader_storage_block_instance_name(
    QShaderDescription::StorageBlock *self) {
  return &self->instanceName;
}

//  writes the data member QByteArray
//      QShaderDescription::StorageBlock::instanceName
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_storage_block_set_instance_name(
    QShaderDescription::StorageBlock *self,
    const QByteArray *value) {
  self->instanceName = *value;
}

//  reads the data member int QShaderDescription::StorageBlock::knownSize
extern "C" Q_DECL_EXPORT
int ritual_cute_shader_storage_block_known_size(
    const QShaderDescription::StorageBlock *self) {
  return self->knownSize;
}

//  writes the data member int QShaderDescription::StorageBlock::knownSize
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_storage_block_set_known_size(
    QShaderDescription::StorageBlock *self,
    int value) {
  self->knownSize = value;
}

//  reads the data member int QShaderDescription::StorageBlock::binding
extern "C" Q_DECL_EXPORT
int ritual_cute_shader_storage_block_binding(
    const QShaderDescription::StorageBlock *self) {
  return self->binding;
}

//  writes the data member int QShaderDescription::StorageBlock::binding
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_storage_block_set_binding(
    QShaderDescription::StorageBlock *self,
    int value) {
  self->binding = value;
}

//  reads the data member int QShaderDescription::StorageBlock::descriptorSet
extern "C" Q_DECL_EXPORT
int ritual_cute_shader_storage_block_descriptor_set(
    const QShaderDescription::StorageBlock *self) {
  return self->descriptorSet;
}

//  writes the data member int
//      QShaderDescription::StorageBlock::descriptorSet
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_storage_block_set_descriptor_set(
    QShaderDescription::StorageBlock *self,
    int value) {
  self->descriptorSet = value;
}

//  reads the data member QList<QShaderDescription::BlockVariable>
//      QShaderDescription::StorageBlock::members
//  Gives the address of the member itself, inside the struct.
extern "C" Q_DECL_EXPORT
QList<QShaderDescription::BlockVariable> *
ritual_cute_shader_storage_block_members(
    QShaderDescription::StorageBlock *self) {
  return &self->members;
}

//  writes the data member QList<QShaderDescription::BlockVariable>
//      QShaderDescription::StorageBlock::members
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_storage_block_set_members(
    QShaderDescription::StorageBlock *self,
    const QList<QShaderDescription::BlockVariable> *value) {
  self->members = *value;
}

//  reads the data member int
//      QShaderDescription::StorageBlock::runtimeArrayStride
extern "C" Q_DECL_EXPORT
int ritual_cute_shader_storage_block_runtime_array_stride(
    const QShaderDescription::StorageBlock *self) {
  return self->runtimeArrayStride;
}

//  writes the data member int
//      QShaderDescription::StorageBlock::runtimeArrayStride
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_storage_block_set_runtime_array_stride(
    QShaderDescription::StorageBlock *self,
    int value) {
  self->runtimeArrayStride = value;
}

//  reads the data member QualifierFlags
//      QShaderDescription::StorageBlock::qualifierFlags
extern "C" Q_DECL_EXPORT
int ritual_cute_shader_storage_block_qualifier_flags(
    const QShaderDescription::StorageBlock *self) {
  return static_cast<int>(self->qualifierFlags.toInt());
}

//  writes the data member QualifierFlags
//      QShaderDescription::StorageBlock::qualifierFlags
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_storage_block_set_qualifier_flags(
    QShaderDescription::StorageBlock *self,
    int value) {
  self->qualifierFlags = QShaderDescription::QualifierFlags::fromInt(value);
}

//  bool operator==(const QShaderDescription::StorageBlock &lhs, const
//      QShaderDescription::StorageBlock &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_cute_shader_storage_block_equal(
    const QShaderDescription::StorageBlock *lhs,
    const QShaderDescription::StorageBlock *rhs) {
  return *lhs == *rhs;
}

//  QList<QShaderDescription::StorageBlock>::QList()
extern "C" Q_DECL_EXPORT
QList<QShaderDescription::StorageBlock> *
ritual_cute_shader_storage_block_list_make() {
  return new QList<QShaderDescription::StorageBlock>();
}

//  the QMetaType of QList<QShaderDescription::StorageBlock>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_cute_shader_storage_block_list_meta_type() {
  return new QMetaType(
      QMetaType::fromType<QList<QShaderDescription::StorageBlock>>());
}

//  the QMetaSequence of QList<QShaderDescription::StorageBlock>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_cute_shader_storage_block_list_meta_sequence() {
  return new QMetaSequence(QMetaSequence::fromContainer<
      QList<QShaderDescription::StorageBlock>>());
}

//  void QList<QShaderDescription::StorageBlock>::append(const
//      QShaderDescription::StorageBlock &value)
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_storage_block_list_add(
    QList<QShaderDescription::StorageBlock> *self,
    const QShaderDescription::StorageBlock *element) {
  self->append(*element);
}

//  qsizetype QList<QShaderDescription::StorageBlock>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_cute_shader_storage_block_list_size(
    const QList<QShaderDescription::StorageBlock> *self) {
  return self->size();
}

//  const QShaderDescription::StorageBlock
//      &QList<QShaderDescription::StorageBlock>::at(qsizetype i) const
//  Gives a copy, which Python owns.
extern "C" Q_DECL_EXPORT
QShaderDescription::StorageBlock *ritual_cute_shader_storage_block_list_at(
    const QList<QShaderDescription::StorageBlock> *self,
    long long index) {
  return new QShaderDescription::StorageBlock(self->at(index));
}

//  QList<QShaderDescription::StorageBlock>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_storage_block_list_drop(
    QList<QShaderDescription::StorageBlock> *self) {
  delete self;
}

//  the QMetaType of QShaderDescription::StorageBlock,
//      as QMetaType::fromType gives it, with Qt's operator writing one to
//      a QDebug. By hand on 2026-12-26 (the ledger's P343).
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QShaderDescription_StorageBlock() {
  return new QMetaType(QMetaType::fromType<QShaderDescription::StorageBlock>());
}

