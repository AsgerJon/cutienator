//  Written by hand on 2026-12-14, on his order of that day: the rituals of
//  QShaderDescription::PushConstantBlock, a struct Qt writes inside
//  QShaderDescription: one block of push constants a shader reads: its name,
//  how many bytes it takes, and its variables. Qt declares it in
//  'rhi/qshaderdescription.h' and gives its objects in
//  'QShaderDescription::pushConstantBlocks'. It has data members alone, each
//  read and written by rituals of its own; a member that is a class of Qt is
//  read in place. The last five are those of
//  'QList<QShaderDescription::PushConstantBlock>', the list of them. The dev
//  tooling writes no ritual file for a class of that folder.
//  Edited by hand on 2026-12-26 (the ledger's P343): 'ritual_meta_type_'.
#include <QtGui/rhi/qshaderdescription.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>
#include <QtCore/qmetacontainer.h>
#include <QtCore/qmetatype.h>
#include <QtCore/qdebug.h>

//  QShaderDescription::PushConstantBlock::PushConstantBlock(), which the
//      compiler writes: every data member as Qt's declaration sets it
extern "C" Q_DECL_EXPORT
QShaderDescription::PushConstantBlock *ritual_cute_shader_push_block_new() {
  return new QShaderDescription::PushConstantBlock();
}

//  QShaderDescription::PushConstantBlock::PushConstantBlock(const
//      QShaderDescription::PushConstantBlock &other), which the compiler
//      writes
extern "C" Q_DECL_EXPORT
QShaderDescription::PushConstantBlock *ritual_cute_shader_push_block_copy(
    const QShaderDescription::PushConstantBlock *other) {
  return new QShaderDescription::PushConstantBlock(*other);
}

//  QShaderDescription::PushConstantBlock::~PushConstantBlock(), which the
//      compiler writes
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_push_block_drop(
    QShaderDescription::PushConstantBlock *self) {
  delete self;
}

//  reads the data member QByteArray
//      QShaderDescription::PushConstantBlock::name
//  Gives the address of the member itself, inside the struct.
extern "C" Q_DECL_EXPORT
QByteArray *ritual_cute_shader_push_block_name(
    QShaderDescription::PushConstantBlock *self) {
  return &self->name;
}

//  writes the data member QByteArray
//      QShaderDescription::PushConstantBlock::name
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_push_block_set_name(
    QShaderDescription::PushConstantBlock *self,
    const QByteArray *value) {
  self->name = *value;
}

//  reads the data member int QShaderDescription::PushConstantBlock::size
extern "C" Q_DECL_EXPORT
int ritual_cute_shader_push_block_size(
    const QShaderDescription::PushConstantBlock *self) {
  return self->size;
}

//  writes the data member int QShaderDescription::PushConstantBlock::size
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_push_block_set_size(
    QShaderDescription::PushConstantBlock *self,
    int value) {
  self->size = value;
}

//  reads the data member QList<QShaderDescription::BlockVariable>
//      QShaderDescription::PushConstantBlock::members
//  Gives the address of the member itself, inside the struct.
extern "C" Q_DECL_EXPORT
QList<QShaderDescription::BlockVariable> *
ritual_cute_shader_push_block_members(
    QShaderDescription::PushConstantBlock *self) {
  return &self->members;
}

//  writes the data member QList<QShaderDescription::BlockVariable>
//      QShaderDescription::PushConstantBlock::members
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_push_block_set_members(
    QShaderDescription::PushConstantBlock *self,
    const QList<QShaderDescription::BlockVariable> *value) {
  self->members = *value;
}

//  bool operator==(const QShaderDescription::PushConstantBlock &lhs, const
//      QShaderDescription::PushConstantBlock &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_cute_shader_push_block_equal(
    const QShaderDescription::PushConstantBlock *lhs,
    const QShaderDescription::PushConstantBlock *rhs) {
  return *lhs == *rhs;
}

//  QList<QShaderDescription::PushConstantBlock>::QList()
extern "C" Q_DECL_EXPORT
QList<QShaderDescription::PushConstantBlock> *
ritual_cute_shader_push_block_list_make() {
  return new QList<QShaderDescription::PushConstantBlock>();
}

//  the QMetaType of QList<QShaderDescription::PushConstantBlock>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_cute_shader_push_block_list_meta_type() {
  return new QMetaType(
      QMetaType::fromType<QList<QShaderDescription::PushConstantBlock>>());
}

//  the QMetaSequence of QList<QShaderDescription::PushConstantBlock>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_cute_shader_push_block_list_meta_sequence() {
  return new QMetaSequence(QMetaSequence::fromContainer<
      QList<QShaderDescription::PushConstantBlock>>());
}

//  void QList<QShaderDescription::PushConstantBlock>::append(const
//      QShaderDescription::PushConstantBlock &value)
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_push_block_list_add(
    QList<QShaderDescription::PushConstantBlock> *self,
    const QShaderDescription::PushConstantBlock *element) {
  self->append(*element);
}

//  qsizetype QList<QShaderDescription::PushConstantBlock>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_cute_shader_push_block_list_size(
    const QList<QShaderDescription::PushConstantBlock> *self) {
  return self->size();
}

//  const QShaderDescription::PushConstantBlock
//      &QList<QShaderDescription::PushConstantBlock>::at(qsizetype i) const
//  Gives a copy, which Python owns.
extern "C" Q_DECL_EXPORT
QShaderDescription::PushConstantBlock *ritual_cute_shader_push_block_list_at(
    const QList<QShaderDescription::PushConstantBlock> *self,
    long long index) {
  return new QShaderDescription::PushConstantBlock(self->at(index));
}

//  QList<QShaderDescription::PushConstantBlock>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_push_block_list_drop(
    QList<QShaderDescription::PushConstantBlock> *self) {
  delete self;
}

//  the QMetaType of QShaderDescription::PushConstantBlock,
//      as QMetaType::fromType gives it, with Qt's operator writing one to
//      a QDebug. By hand on 2026-12-26 (the ledger's P343).
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QShaderDescription_PushConstantBlock() {
  return new QMetaType(QMetaType::fromType<QShaderDescription::PushConstantBlock>());
}

