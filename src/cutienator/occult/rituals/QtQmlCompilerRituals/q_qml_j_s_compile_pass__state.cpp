//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljscompilepass_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljscompilepass_p.h>
#include <QtQmlCompiler/private/qqmljsregistercontent_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlJSRegisterContent QQmlJSCompilePass::State::accumulatorIn() const
extern "C" Q_DECL_EXPORT
QQmlJSRegisterContent *ritual_ZNK17QQmlJSCompilePass5State13accumulatorInEv(
    const QQmlJSCompilePass::State *self) {
  return new QQmlJSRegisterContent(self->accumulatorIn());
}

//  QQmlJSRegisterContent QQmlJSCompilePass::State::accumulatorOut() const
extern "C" Q_DECL_EXPORT
QQmlJSRegisterContent *ritual_ZNK17QQmlJSCompilePass5State14accumulatorOutEv(
    const QQmlJSCompilePass::State *self) {
  return new QQmlJSRegisterContent(self->accumulatorOut());
}

//  void QQmlJSCompilePass::State::setRegister(int registerIndex,
//      QQmlJSRegisterContent content)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlJSCompilePass5State11setRegisterEi21QQmlJSRegisterContent(
    QQmlJSCompilePass::State *self,
    int registerIndex,
    const QQmlJSRegisterContent *content) {
  self->setRegister(registerIndex, *content);
}

//  void QQmlJSCompilePass::State::clearChangedRegister()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlJSCompilePass5State20clearChangedRegisterEv(
    QQmlJSCompilePass::State *self) {
  self->clearChangedRegister();
}

//  int QQmlJSCompilePass::State::changedRegisterIndex() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK17QQmlJSCompilePass5State20changedRegisterIndexEv(
    const QQmlJSCompilePass::State *self) {
  return self->changedRegisterIndex();
}

//  QQmlJSRegisterContent QQmlJSCompilePass::State::changedRegister() const
extern "C" Q_DECL_EXPORT
QQmlJSRegisterContent *ritual_ZNK17QQmlJSCompilePass5State15changedRegisterEv(
    const QQmlJSCompilePass::State *self) {
  return new QQmlJSRegisterContent(self->changedRegister());
}

//  void QQmlJSCompilePass::State::addReadRegister(int registerIndex,
//      QQmlJSRegisterContent reg)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlJSCompilePass5State15addReadRegisterEi21QQmlJSRegisterContent(
    QQmlJSCompilePass::State *self,
    int registerIndex,
    const QQmlJSRegisterContent *reg) {
  self->addReadRegister(registerIndex, *reg);
}

//  void QQmlJSCompilePass::State::addReadAccumulator(QQmlJSRegisterContent
//      reg)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlJSCompilePass5State18addReadAccumulatorE21QQmlJSRegisterContent(
    QQmlJSCompilePass::State *self,
    const QQmlJSRegisterContent *reg) {
  self->addReadAccumulator(*reg);
}

//  VirtualRegisters QQmlJSCompilePass::State::takeReadRegisters() const
extern "C" Q_DECL_EXPORT
QQmlJSCompilePass::VirtualRegisters *ritual_ZNK17QQmlJSCompilePass5State17takeReadRegistersEv(
    const QQmlJSCompilePass::State *self) {
  return new QQmlJSCompilePass::VirtualRegisters(self->takeReadRegisters());
}

//  void QQmlJSCompilePass::State::setReadRegisters(VirtualRegisters
//      readReagisters)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlJSCompilePass5State16setReadRegistersE8QFlatMapIiNS_15VirtualRegisterESt4lessIiE5QListIiES5_IS2_EE(
    QQmlJSCompilePass::State *self,
    const QQmlJSCompilePass::VirtualRegisters *readReagisters) {
  self->setReadRegisters(*readReagisters);
}

//  QQmlJSRegisterContent QQmlJSCompilePass::State::readRegister(int
//      registerIndex) const
extern "C" Q_DECL_EXPORT
QQmlJSRegisterContent *ritual_ZNK17QQmlJSCompilePass5State12readRegisterEi(
    const QQmlJSCompilePass::State *self,
    int registerIndex) {
  return new QQmlJSRegisterContent(self->readRegister(registerIndex));
}

//  bool QQmlJSCompilePass::State::canMoveReadRegister(int registerIndex)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QQmlJSCompilePass5State19canMoveReadRegisterEi(
    const QQmlJSCompilePass::State *self,
    int registerIndex) {
  return self->canMoveReadRegister(registerIndex);
}

//  bool QQmlJSCompilePass::State::isRegisterAffectedBySideEffects(int
//      registerIndex) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QQmlJSCompilePass5State31isRegisterAffectedBySideEffectsEi(
    const QQmlJSCompilePass::State *self,
    int registerIndex) {
  return self->isRegisterAffectedBySideEffects(registerIndex);
}

//  QQmlJSRegisterContent QQmlJSCompilePass::State::readAccumulator() const
extern "C" Q_DECL_EXPORT
QQmlJSRegisterContent *ritual_ZNK17QQmlJSCompilePass5State15readAccumulatorEv(
    const QQmlJSCompilePass::State *self) {
  return new QQmlJSRegisterContent(self->readAccumulator());
}

//  bool QQmlJSCompilePass::State::readsRegister(int registerIndex) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QQmlJSCompilePass5State13readsRegisterEi(
    const QQmlJSCompilePass::State *self,
    int registerIndex) {
  return self->readsRegister(registerIndex);
}

//  bool QQmlJSCompilePass::State::hasInternalSideEffects() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QQmlJSCompilePass5State22hasInternalSideEffectsEv(
    const QQmlJSCompilePass::State *self) {
  return self->hasInternalSideEffects();
}

//  bool QQmlJSCompilePass::State::hasExternalSideEffects() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QQmlJSCompilePass5State22hasExternalSideEffectsEv(
    const QQmlJSCompilePass::State *self) {
  return self->hasExternalSideEffects();
}

//  void QQmlJSCompilePass::State::resetSideEffects()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlJSCompilePass5State16resetSideEffectsEv(
    QQmlJSCompilePass::State *self) {
  self->resetSideEffects();
}

//  void QQmlJSCompilePass::State::applyExternalSideEffects(bool
//      hasExternalSideEffects)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlJSCompilePass5State24applyExternalSideEffectsEb(
    QQmlJSCompilePass::State *self,
    bool hasExternalSideEffects) {
  self->applyExternalSideEffects(hasExternalSideEffects);
}

//  void QQmlJSCompilePass::State::setHasInternalSideEffects()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlJSCompilePass5State25setHasInternalSideEffectsEv(
    QQmlJSCompilePass::State *self) {
  self->setHasInternalSideEffects();
}

//  void QQmlJSCompilePass::State::setHasExternalSideEffects()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlJSCompilePass5State25setHasExternalSideEffectsEv(
    QQmlJSCompilePass::State *self) {
  self->setHasExternalSideEffects();
}

//  bool QQmlJSCompilePass::State::isRename() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QQmlJSCompilePass5State8isRenameEv(
    const QQmlJSCompilePass::State *self) {
  return self->isRename();
}

//  void QQmlJSCompilePass::State::setIsRename(bool isRename)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlJSCompilePass5State11setIsRenameEb(
    QQmlJSCompilePass::State *self,
    bool isRename) {
  self->setIsRename(isRename);
}

//  bool QQmlJSCompilePass::State::isShadowable() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QQmlJSCompilePass5State12isShadowableEv(
    const QQmlJSCompilePass::State *self) {
  return self->isShadowable();
}

//  void QQmlJSCompilePass::State::setIsShadowable(bool isShadowable)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlJSCompilePass5State15setIsShadowableEb(
    QQmlJSCompilePass::State *self,
    bool isShadowable) {
  self->setIsShadowable(isShadowable);
}

//  int QQmlJSCompilePass::State::renameSourceRegisterIndex() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK17QQmlJSCompilePass5State25renameSourceRegisterIndexEv(
    const QQmlJSCompilePass::State *self) {
  return self->renameSourceRegisterIndex();
}

//  void QQmlJSCompilePass::State::applyAnnotation(const
//      InstructionAnnotation &annotation)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlJSCompilePass5State15applyAnnotationERKNS_21InstructionAnnotationE(
    QQmlJSCompilePass::State *self,
    const QQmlJSCompilePass::InstructionAnnotation *annotation) {
  self->applyAnnotation(*annotation);
}

//  QQmlJSCompilePass::State::~State()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlJSCompilePass5StateD1Ev(QQmlJSCompilePass::State *self) {
  delete self;
}

//  a QQmlJSCompilePass::VirtualRegisters a ritual of
//      QQmlJSCompilePass::State gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlJSCompilePass_State__QQmlJSCompilePass_VirtualRegisters(
    QQmlJSCompilePass::VirtualRegisters *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlJSCompilePass::State::State()
extern "C" Q_DECL_EXPORT
QQmlJSCompilePass::State *ritual_ZN17QQmlJSCompilePass5StateC1Ev() {
  return new QQmlJSCompilePass::State();
}

//  QQmlJSCompilePass::State::State(const QQmlJSCompilePass::State &other)
extern "C" Q_DECL_EXPORT
QQmlJSCompilePass::State *ritual_ZN17QQmlJSCompilePass5StateC1ERKS0_(
    const QQmlJSCompilePass::State *other) {
  return new QQmlJSCompilePass::State(*other);
}

//  reads the data member QQmlJSRegisterContent
//      QQmlJSCompilePass::State::m_changedRegister
extern "C" Q_DECL_EXPORT
QQmlJSRegisterContent *ritual_get_17QQmlJSCompilePass5State17m_changedRegister(
    QQmlJSCompilePass::State *self) {
  return &self->m_changedRegister;
}

//  writes the data member QQmlJSRegisterContent
//      QQmlJSCompilePass::State::m_changedRegister
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSCompilePass5State17m_changedRegister(
    QQmlJSCompilePass::State *self,
    const QQmlJSRegisterContent *value) {
  self->m_changedRegister = *value;
}

//  reads the data member int
//      QQmlJSCompilePass::State::m_changedRegisterIndex
extern "C" Q_DECL_EXPORT
int ritual_get_17QQmlJSCompilePass5State22m_changedRegisterIndex(
    QQmlJSCompilePass::State *self) {
  return self->m_changedRegisterIndex;
}

//  writes the data member int
//      QQmlJSCompilePass::State::m_changedRegisterIndex
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSCompilePass5State22m_changedRegisterIndex(
    QQmlJSCompilePass::State *self,
    int value) {
  self->m_changedRegisterIndex = value;
}

//  reads the data member bool
//      QQmlJSCompilePass::State::m_hasInternalSideEffects
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQmlJSCompilePass5State24m_hasInternalSideEffects(
    QQmlJSCompilePass::State *self) {
  return self->m_hasInternalSideEffects;
}

//  writes the data member bool
//      QQmlJSCompilePass::State::m_hasInternalSideEffects
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSCompilePass5State24m_hasInternalSideEffects(
    QQmlJSCompilePass::State *self,
    bool value) {
  self->m_hasInternalSideEffects = value;
}

//  reads the data member bool
//      QQmlJSCompilePass::State::m_hasExternalSideEffects
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQmlJSCompilePass5State24m_hasExternalSideEffects(
    QQmlJSCompilePass::State *self) {
  return self->m_hasExternalSideEffects;
}

//  writes the data member bool
//      QQmlJSCompilePass::State::m_hasExternalSideEffects
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSCompilePass5State24m_hasExternalSideEffects(
    QQmlJSCompilePass::State *self,
    bool value) {
  self->m_hasExternalSideEffects = value;
}

//  reads the data member bool QQmlJSCompilePass::State::m_isRename
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQmlJSCompilePass5State10m_isRename(
    QQmlJSCompilePass::State *self) {
  return self->m_isRename;
}

//  writes the data member bool QQmlJSCompilePass::State::m_isRename
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSCompilePass5State10m_isRename(
    QQmlJSCompilePass::State *self,
    bool value) {
  self->m_isRename = value;
}

//  reads the data member bool QQmlJSCompilePass::State::m_isShadowable
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQmlJSCompilePass5State14m_isShadowable(
    QQmlJSCompilePass::State *self) {
  return self->m_isShadowable;
}

//  writes the data member bool QQmlJSCompilePass::State::m_isShadowable
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSCompilePass5State14m_isShadowable(
    QQmlJSCompilePass::State *self,
    bool value) {
  self->m_isShadowable = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJSCompilePass::State, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJSCompilePass_State() {
  return new QMetaType(QMetaType::fromType<QQmlJSCompilePass::State>());
}
