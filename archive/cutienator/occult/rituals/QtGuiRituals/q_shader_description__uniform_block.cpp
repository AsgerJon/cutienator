//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qshaderdescription.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qshaderdescription.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QShaderDescription::UniformBlock::~UniformBlock()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QShaderDescription12UniformBlockD1Ev(
    QShaderDescription::UniformBlock *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>

//  QShaderDescription::UniformBlock::UniformBlock()
extern "C" Q_DECL_EXPORT
QShaderDescription::UniformBlock *ritual_ZN18QShaderDescription12UniformBlockC1Ev() {
  return new QShaderDescription::UniformBlock();
}

//  QShaderDescription::UniformBlock::UniformBlock(const
//      QShaderDescription::UniformBlock &other)
extern "C" Q_DECL_EXPORT
QShaderDescription::UniformBlock *ritual_ZN18QShaderDescription12UniformBlockC1ERKS0_(
    const QShaderDescription::UniformBlock *other) {
  return new QShaderDescription::UniformBlock(*other);
}

//  reads the data member QByteArray
//      QShaderDescription::UniformBlock::blockName
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_18QShaderDescription12UniformBlock9blockName(
    QShaderDescription::UniformBlock *self) {
  return &self->blockName;
}

//  writes the data member QByteArray
//      QShaderDescription::UniformBlock::blockName
extern "C" Q_DECL_EXPORT
void ritual_set_18QShaderDescription12UniformBlock9blockName(
    QShaderDescription::UniformBlock *self,
    const QByteArray *value) {
  self->blockName = *value;
}

//  reads the data member QByteArray
//      QShaderDescription::UniformBlock::structName
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_18QShaderDescription12UniformBlock10structName(
    QShaderDescription::UniformBlock *self) {
  return &self->structName;
}

//  writes the data member QByteArray
//      QShaderDescription::UniformBlock::structName
extern "C" Q_DECL_EXPORT
void ritual_set_18QShaderDescription12UniformBlock10structName(
    QShaderDescription::UniformBlock *self,
    const QByteArray *value) {
  self->structName = *value;
}

//  reads the data member int QShaderDescription::UniformBlock::size
extern "C" Q_DECL_EXPORT
int ritual_get_18QShaderDescription12UniformBlock4size(
    QShaderDescription::UniformBlock *self) {
  return self->size;
}

//  writes the data member int QShaderDescription::UniformBlock::size
extern "C" Q_DECL_EXPORT
void ritual_set_18QShaderDescription12UniformBlock4size(
    QShaderDescription::UniformBlock *self,
    int value) {
  self->size = value;
}

//  reads the data member int QShaderDescription::UniformBlock::binding
extern "C" Q_DECL_EXPORT
int ritual_get_18QShaderDescription12UniformBlock7binding(
    QShaderDescription::UniformBlock *self) {
  return self->binding;
}

//  writes the data member int QShaderDescription::UniformBlock::binding
extern "C" Q_DECL_EXPORT
void ritual_set_18QShaderDescription12UniformBlock7binding(
    QShaderDescription::UniformBlock *self,
    int value) {
  self->binding = value;
}

//  reads the data member int QShaderDescription::UniformBlock::descriptorSet
extern "C" Q_DECL_EXPORT
int ritual_get_18QShaderDescription12UniformBlock13descriptorSet(
    QShaderDescription::UniformBlock *self) {
  return self->descriptorSet;
}

//  writes the data member int
//      QShaderDescription::UniformBlock::descriptorSet
extern "C" Q_DECL_EXPORT
void ritual_set_18QShaderDescription12UniformBlock13descriptorSet(
    QShaderDescription::UniformBlock *self,
    int value) {
  self->descriptorSet = value;
}

//  reads the data member QList<BlockVariable>
//      QShaderDescription::UniformBlock::members
extern "C" Q_DECL_EXPORT
QList<QShaderDescription::BlockVariable> *ritual_get_18QShaderDescription12UniformBlock7members(
    QShaderDescription::UniformBlock *self) {
  return &self->members;
}

//  writes the data member QList<BlockVariable>
//      QShaderDescription::UniformBlock::members
extern "C" Q_DECL_EXPORT
void ritual_set_18QShaderDescription12UniformBlock7members(
    QShaderDescription::UniformBlock *self,
    const QList<QShaderDescription::BlockVariable> *value) {
  self->members = *value;
}

//  QList<QShaderDescription::UniformBlock>::QList()
extern "C" Q_DECL_EXPORT
QList<QShaderDescription::UniformBlock> *ritual_list_make_QShaderDescription__UniformBlock() {
  return new QList<QShaderDescription::UniformBlock>();
}

//  void QList<QShaderDescription::UniformBlock>::append(const
//      QShaderDescription::UniformBlock &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QShaderDescription__UniformBlock(
    QList<QShaderDescription::UniformBlock> *self,
    const QShaderDescription::UniformBlock *element) {
  self->append(*element);
}

//  qsizetype QList<QShaderDescription::UniformBlock>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QShaderDescription__UniformBlock(
    const QList<QShaderDescription::UniformBlock> *self) {
  return self->size();
}

//  const QShaderDescription::UniformBlock
//      &QList<QShaderDescription::UniformBlock>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QShaderDescription::UniformBlock *ritual_list_at_QShaderDescription__UniformBlock(
    const QList<QShaderDescription::UniformBlock> *self,
    long long index) {
  return new QShaderDescription::UniformBlock(self->at(index));
}

//  QList<QShaderDescription::UniformBlock>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QShaderDescription__UniformBlock(
    QList<QShaderDescription::UniformBlock> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QShaderDescription::UniformBlock, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QShaderDescription_UniformBlock() {
  return new QMetaType(QMetaType::fromType<QShaderDescription::UniformBlock>());
}

//  the QMetaType of QList<QShaderDescription::UniformBlock>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QShaderDescription__UniformBlock() {
  return new QMetaType(QMetaType::fromType<QList<QShaderDescription::UniformBlock>>());
}

//  the QMetaSequence of QList<QShaderDescription::UniformBlock>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QShaderDescription__UniformBlock() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QShaderDescription::UniformBlock>>());
}
