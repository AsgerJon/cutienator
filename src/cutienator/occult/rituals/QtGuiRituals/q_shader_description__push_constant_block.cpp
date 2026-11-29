//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qshaderdescription.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/rhi/qshaderdescription.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QShaderDescription::PushConstantBlock::~PushConstantBlock()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QShaderDescription17PushConstantBlockD1Ev(
    QShaderDescription::PushConstantBlock *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>

//  QShaderDescription::PushConstantBlock::PushConstantBlock()
extern "C" Q_DECL_EXPORT
QShaderDescription::PushConstantBlock *ritual_ZN18QShaderDescription17PushConstantBlockC1Ev() {
  return new QShaderDescription::PushConstantBlock();
}

//  QShaderDescription::PushConstantBlock::PushConstantBlock(const
//      QShaderDescription::PushConstantBlock &other)
extern "C" Q_DECL_EXPORT
QShaderDescription::PushConstantBlock *ritual_ZN18QShaderDescription17PushConstantBlockC1ERKS0_(
    const QShaderDescription::PushConstantBlock *other) {
  return new QShaderDescription::PushConstantBlock(*other);
}

//  reads the data member QByteArray
//      QShaderDescription::PushConstantBlock::name
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_18QShaderDescription17PushConstantBlock4name(
    QShaderDescription::PushConstantBlock *self) {
  return &self->name;
}

//  writes the data member QByteArray
//      QShaderDescription::PushConstantBlock::name
extern "C" Q_DECL_EXPORT
void ritual_set_18QShaderDescription17PushConstantBlock4name(
    QShaderDescription::PushConstantBlock *self,
    const QByteArray *value) {
  self->name = *value;
}

//  reads the data member int QShaderDescription::PushConstantBlock::size
extern "C" Q_DECL_EXPORT
int ritual_get_18QShaderDescription17PushConstantBlock4size(
    QShaderDescription::PushConstantBlock *self) {
  return self->size;
}

//  writes the data member int QShaderDescription::PushConstantBlock::size
extern "C" Q_DECL_EXPORT
void ritual_set_18QShaderDescription17PushConstantBlock4size(
    QShaderDescription::PushConstantBlock *self,
    int value) {
  self->size = value;
}

//  reads the data member QList<BlockVariable>
//      QShaderDescription::PushConstantBlock::members
extern "C" Q_DECL_EXPORT
QList<QShaderDescription::BlockVariable> *ritual_get_18QShaderDescription17PushConstantBlock7members(
    QShaderDescription::PushConstantBlock *self) {
  return &self->members;
}

//  writes the data member QList<BlockVariable>
//      QShaderDescription::PushConstantBlock::members
extern "C" Q_DECL_EXPORT
void ritual_set_18QShaderDescription17PushConstantBlock7members(
    QShaderDescription::PushConstantBlock *self,
    const QList<QShaderDescription::BlockVariable> *value) {
  self->members = *value;
}

//  QList<QShaderDescription::PushConstantBlock>::QList()
extern "C" Q_DECL_EXPORT
QList<QShaderDescription::PushConstantBlock> *ritual_list_make_QShaderDescription__PushConstantBlock() {
  return new QList<QShaderDescription::PushConstantBlock>();
}

//  void QList<QShaderDescription::PushConstantBlock>::append(const
//      QShaderDescription::PushConstantBlock &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QShaderDescription__PushConstantBlock(
    QList<QShaderDescription::PushConstantBlock> *self,
    const QShaderDescription::PushConstantBlock *element) {
  self->append(*element);
}

//  qsizetype QList<QShaderDescription::PushConstantBlock>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QShaderDescription__PushConstantBlock(
    const QList<QShaderDescription::PushConstantBlock> *self) {
  return self->size();
}

//  const QShaderDescription::PushConstantBlock
//      &QList<QShaderDescription::PushConstantBlock>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QShaderDescription::PushConstantBlock *ritual_list_at_QShaderDescription__PushConstantBlock(
    const QList<QShaderDescription::PushConstantBlock> *self,
    long long index) {
  return new QShaderDescription::PushConstantBlock(self->at(index));
}

//  QList<QShaderDescription::PushConstantBlock>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QShaderDescription__PushConstantBlock(
    QList<QShaderDescription::PushConstantBlock> *self) {
  delete self;
}
