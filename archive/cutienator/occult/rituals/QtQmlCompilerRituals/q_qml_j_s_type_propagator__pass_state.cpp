//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljstypepropagator_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljstypepropagator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlJSTypePropagator::PassState::PassState()
extern "C" Q_DECL_EXPORT
QQmlJSTypePropagator::PassState *ritual_ZN20QQmlJSTypePropagator9PassStateC1Ev() {
  return new QQmlJSTypePropagator::PassState();
}

//  reads the data member bool
//      QQmlJSTypePropagator::PassState::skipInstructionsUntilNextJumpTarget
extern "C" Q_DECL_EXPORT
bool ritual_get_20QQmlJSTypePropagator9PassState35skipInstructionsUntilNextJumpTarget(
    QQmlJSTypePropagator::PassState *self) {
  return self->skipInstructionsUntilNextJumpTarget;
}

//  writes the data member bool
//      QQmlJSTypePropagator::PassState::skipInstructionsUntilNextJumpTarget
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlJSTypePropagator9PassState35skipInstructionsUntilNextJumpTarget(
    QQmlJSTypePropagator::PassState *self,
    bool value) {
  self->skipInstructionsUntilNextJumpTarget = value;
}

//  reads the data member bool
//      QQmlJSTypePropagator::PassState::needsMorePasses
extern "C" Q_DECL_EXPORT
bool ritual_get_20QQmlJSTypePropagator9PassState15needsMorePasses(
    QQmlJSTypePropagator::PassState *self) {
  return self->needsMorePasses;
}

//  writes the data member bool
//      QQmlJSTypePropagator::PassState::needsMorePasses
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlJSTypePropagator9PassState15needsMorePasses(
    QQmlJSTypePropagator::PassState *self,
    bool value) {
  self->needsMorePasses = value;
}

//  reads the data member bool
//      QQmlJSTypePropagator::PassState::instructionHasError
extern "C" Q_DECL_EXPORT
bool ritual_get_20QQmlJSTypePropagator9PassState19instructionHasError(
    QQmlJSTypePropagator::PassState *self) {
  return self->instructionHasError;
}

//  writes the data member bool
//      QQmlJSTypePropagator::PassState::instructionHasError
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlJSTypePropagator9PassState19instructionHasError(
    QQmlJSTypePropagator::PassState *self,
    bool value) {
  self->instructionHasError = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

//  QQmlJSTypePropagator::PassState::~PassState()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlJSTypePropagator9PassStateD1Ev(
    QQmlJSTypePropagator::PassState *self) {
  delete self;
}

//  reads the data member QSet<int>
//      QQmlJSTypePropagator::PassState::jumpTargets
extern "C" Q_DECL_EXPORT
QSet<int> *ritual_get_20QQmlJSTypePropagator9PassState11jumpTargets(
    QQmlJSTypePropagator::PassState *self) {
  return &self->jumpTargets;
}

//  writes the data member QSet<int>
//      QQmlJSTypePropagator::PassState::jumpTargets
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlJSTypePropagator9PassState11jumpTargets(
    QQmlJSTypePropagator::PassState *self,
    const QSet<int> *value) {
  self->jumpTargets = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJSTypePropagator::PassState, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJSTypePropagator_PassState() {
  return new QMetaType(QMetaType::fromType<QQmlJSTypePropagator::PassState>());
}
