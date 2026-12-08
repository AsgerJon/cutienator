//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qshaderdescription.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qshaderdescription.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QShaderDescription::StorageBlock::~StorageBlock()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QShaderDescription12StorageBlockD1Ev(
    QShaderDescription::StorageBlock *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>

//  QShaderDescription::StorageBlock::StorageBlock()
extern "C" Q_DECL_EXPORT
QShaderDescription::StorageBlock *ritual_ZN18QShaderDescription12StorageBlockC1Ev() {
  return new QShaderDescription::StorageBlock();
}

//  QShaderDescription::StorageBlock::StorageBlock(const
//      QShaderDescription::StorageBlock &other)
extern "C" Q_DECL_EXPORT
QShaderDescription::StorageBlock *ritual_ZN18QShaderDescription12StorageBlockC1ERKS0_(
    const QShaderDescription::StorageBlock *other) {
  return new QShaderDescription::StorageBlock(*other);
}

//  reads the data member QByteArray
//      QShaderDescription::StorageBlock::blockName
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_18QShaderDescription12StorageBlock9blockName(
    QShaderDescription::StorageBlock *self) {
  return &self->blockName;
}

//  writes the data member QByteArray
//      QShaderDescription::StorageBlock::blockName
extern "C" Q_DECL_EXPORT
void ritual_set_18QShaderDescription12StorageBlock9blockName(
    QShaderDescription::StorageBlock *self,
    const QByteArray *value) {
  self->blockName = *value;
}

//  reads the data member QByteArray
//      QShaderDescription::StorageBlock::instanceName
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_18QShaderDescription12StorageBlock12instanceName(
    QShaderDescription::StorageBlock *self) {
  return &self->instanceName;
}

//  writes the data member QByteArray
//      QShaderDescription::StorageBlock::instanceName
extern "C" Q_DECL_EXPORT
void ritual_set_18QShaderDescription12StorageBlock12instanceName(
    QShaderDescription::StorageBlock *self,
    const QByteArray *value) {
  self->instanceName = *value;
}

//  reads the data member int QShaderDescription::StorageBlock::knownSize
extern "C" Q_DECL_EXPORT
int ritual_get_18QShaderDescription12StorageBlock9knownSize(
    QShaderDescription::StorageBlock *self) {
  return self->knownSize;
}

//  writes the data member int QShaderDescription::StorageBlock::knownSize
extern "C" Q_DECL_EXPORT
void ritual_set_18QShaderDescription12StorageBlock9knownSize(
    QShaderDescription::StorageBlock *self,
    int value) {
  self->knownSize = value;
}

//  reads the data member int QShaderDescription::StorageBlock::binding
extern "C" Q_DECL_EXPORT
int ritual_get_18QShaderDescription12StorageBlock7binding(
    QShaderDescription::StorageBlock *self) {
  return self->binding;
}

//  writes the data member int QShaderDescription::StorageBlock::binding
extern "C" Q_DECL_EXPORT
void ritual_set_18QShaderDescription12StorageBlock7binding(
    QShaderDescription::StorageBlock *self,
    int value) {
  self->binding = value;
}

//  reads the data member int QShaderDescription::StorageBlock::descriptorSet
extern "C" Q_DECL_EXPORT
int ritual_get_18QShaderDescription12StorageBlock13descriptorSet(
    QShaderDescription::StorageBlock *self) {
  return self->descriptorSet;
}

//  writes the data member int
//      QShaderDescription::StorageBlock::descriptorSet
extern "C" Q_DECL_EXPORT
void ritual_set_18QShaderDescription12StorageBlock13descriptorSet(
    QShaderDescription::StorageBlock *self,
    int value) {
  self->descriptorSet = value;
}

//  reads the data member QList<BlockVariable>
//      QShaderDescription::StorageBlock::members
extern "C" Q_DECL_EXPORT
QList<QShaderDescription::BlockVariable> *ritual_get_18QShaderDescription12StorageBlock7members(
    QShaderDescription::StorageBlock *self) {
  return &self->members;
}

//  writes the data member QList<BlockVariable>
//      QShaderDescription::StorageBlock::members
extern "C" Q_DECL_EXPORT
void ritual_set_18QShaderDescription12StorageBlock7members(
    QShaderDescription::StorageBlock *self,
    const QList<QShaderDescription::BlockVariable> *value) {
  self->members = *value;
}

//  reads the data member int
//      QShaderDescription::StorageBlock::runtimeArrayStride
extern "C" Q_DECL_EXPORT
int ritual_get_18QShaderDescription12StorageBlock18runtimeArrayStride(
    QShaderDescription::StorageBlock *self) {
  return self->runtimeArrayStride;
}

//  writes the data member int
//      QShaderDescription::StorageBlock::runtimeArrayStride
extern "C" Q_DECL_EXPORT
void ritual_set_18QShaderDescription12StorageBlock18runtimeArrayStride(
    QShaderDescription::StorageBlock *self,
    int value) {
  self->runtimeArrayStride = value;
}

//  reads the data member QualifierFlags
//      QShaderDescription::StorageBlock::qualifierFlags
extern "C" Q_DECL_EXPORT
int ritual_get_18QShaderDescription12StorageBlock14qualifierFlags(
    QShaderDescription::StorageBlock *self) {
  return static_cast<int>(self->qualifierFlags.toInt());
}

//  writes the data member QualifierFlags
//      QShaderDescription::StorageBlock::qualifierFlags
extern "C" Q_DECL_EXPORT
void ritual_set_18QShaderDescription12StorageBlock14qualifierFlags(
    QShaderDescription::StorageBlock *self,
    int value) {
  self->qualifierFlags = QFlags<QShaderDescription::QualifierFlag>::fromInt(value);
}

//  QList<QShaderDescription::StorageBlock>::QList()
extern "C" Q_DECL_EXPORT
QList<QShaderDescription::StorageBlock> *ritual_list_make_QShaderDescription__StorageBlock() {
  return new QList<QShaderDescription::StorageBlock>();
}

//  void QList<QShaderDescription::StorageBlock>::append(const
//      QShaderDescription::StorageBlock &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QShaderDescription__StorageBlock(
    QList<QShaderDescription::StorageBlock> *self,
    const QShaderDescription::StorageBlock *element) {
  self->append(*element);
}

//  qsizetype QList<QShaderDescription::StorageBlock>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QShaderDescription__StorageBlock(
    const QList<QShaderDescription::StorageBlock> *self) {
  return self->size();
}

//  const QShaderDescription::StorageBlock
//      &QList<QShaderDescription::StorageBlock>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QShaderDescription::StorageBlock *ritual_list_at_QShaderDescription__StorageBlock(
    const QList<QShaderDescription::StorageBlock> *self,
    long long index) {
  return new QShaderDescription::StorageBlock(self->at(index));
}

//  QList<QShaderDescription::StorageBlock>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QShaderDescription__StorageBlock(
    QList<QShaderDescription::StorageBlock> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QShaderDescription::StorageBlock, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QShaderDescription_StorageBlock() {
  return new QMetaType(QMetaType::fromType<QShaderDescription::StorageBlock>());
}

//  the QMetaType of QList<QShaderDescription::StorageBlock>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QShaderDescription__StorageBlock() {
  return new QMetaType(QMetaType::fromType<QList<QShaderDescription::StorageBlock>>());
}

//  the QMetaSequence of QList<QShaderDescription::StorageBlock>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QShaderDescription__StorageBlock() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QShaderDescription::StorageBlock>>());
}
