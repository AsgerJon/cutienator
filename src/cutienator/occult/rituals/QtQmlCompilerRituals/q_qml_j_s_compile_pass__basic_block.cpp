//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljscompilepass_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljscompilepass_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlJSCompilePass::BasicBlock::~BasicBlock()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlJSCompilePass10BasicBlockD1Ev(
    QQmlJSCompilePass::BasicBlock *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QQmlJSCompilePass::BasicBlock::BasicBlock()
extern "C" Q_DECL_EXPORT
QQmlJSCompilePass::BasicBlock *ritual_ZN17QQmlJSCompilePass10BasicBlockC1Ev() {
  return new QQmlJSCompilePass::BasicBlock();
}

//  QQmlJSCompilePass::BasicBlock::BasicBlock(const
//      QQmlJSCompilePass::BasicBlock &other)
extern "C" Q_DECL_EXPORT
QQmlJSCompilePass::BasicBlock *ritual_ZN17QQmlJSCompilePass10BasicBlockC1ERKS0_(
    const QQmlJSCompilePass::BasicBlock *other) {
  return new QQmlJSCompilePass::BasicBlock(*other);
}

//  reads the data member QList<int>
//      QQmlJSCompilePass::BasicBlock::jumpOrigins
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_17QQmlJSCompilePass10BasicBlock11jumpOrigins(
    QQmlJSCompilePass::BasicBlock *self) {
  return &self->jumpOrigins;
}

//  writes the data member QList<int>
//      QQmlJSCompilePass::BasicBlock::jumpOrigins
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSCompilePass10BasicBlock11jumpOrigins(
    QQmlJSCompilePass::BasicBlock *self,
    const QList<int> *value) {
  self->jumpOrigins = *value;
}

//  reads the data member QList<int>
//      QQmlJSCompilePass::BasicBlock::readRegisters
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_17QQmlJSCompilePass10BasicBlock13readRegisters(
    QQmlJSCompilePass::BasicBlock *self) {
  return &self->readRegisters;
}

//  writes the data member QList<int>
//      QQmlJSCompilePass::BasicBlock::readRegisters
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSCompilePass10BasicBlock13readRegisters(
    QQmlJSCompilePass::BasicBlock *self,
    const QList<int> *value) {
  self->readRegisters = *value;
}

//  reads the data member int QQmlJSCompilePass::BasicBlock::jumpTarget
extern "C" Q_DECL_EXPORT
int ritual_get_17QQmlJSCompilePass10BasicBlock10jumpTarget(
    QQmlJSCompilePass::BasicBlock *self) {
  return self->jumpTarget;
}

//  writes the data member int QQmlJSCompilePass::BasicBlock::jumpTarget
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSCompilePass10BasicBlock10jumpTarget(
    QQmlJSCompilePass::BasicBlock *self,
    int value) {
  self->jumpTarget = value;
}

//  reads the data member bool
//      QQmlJSCompilePass::BasicBlock::jumpIsUnconditional
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQmlJSCompilePass10BasicBlock19jumpIsUnconditional(
    QQmlJSCompilePass::BasicBlock *self) {
  return self->jumpIsUnconditional;
}

//  writes the data member bool
//      QQmlJSCompilePass::BasicBlock::jumpIsUnconditional
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSCompilePass10BasicBlock19jumpIsUnconditional(
    QQmlJSCompilePass::BasicBlock *self,
    bool value) {
  self->jumpIsUnconditional = value;
}

//  reads the data member bool QQmlJSCompilePass::BasicBlock::isReturnBlock
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQmlJSCompilePass10BasicBlock13isReturnBlock(
    QQmlJSCompilePass::BasicBlock *self) {
  return self->isReturnBlock;
}

//  writes the data member bool QQmlJSCompilePass::BasicBlock::isReturnBlock
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSCompilePass10BasicBlock13isReturnBlock(
    QQmlJSCompilePass::BasicBlock *self,
    bool value) {
  self->isReturnBlock = value;
}

//  reads the data member bool QQmlJSCompilePass::BasicBlock::isThrowBlock
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQmlJSCompilePass10BasicBlock12isThrowBlock(
    QQmlJSCompilePass::BasicBlock *self) {
  return self->isThrowBlock;
}

//  writes the data member bool QQmlJSCompilePass::BasicBlock::isThrowBlock
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSCompilePass10BasicBlock12isThrowBlock(
    QQmlJSCompilePass::BasicBlock *self,
    bool value) {
  self->isThrowBlock = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJSCompilePass::BasicBlock, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJSCompilePass_BasicBlock() {
  return new QMetaType(QMetaType::fromType<QQmlJSCompilePass::BasicBlock>());
}
