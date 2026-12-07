//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljscompilepass_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljscompilepass_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlJSCompilePass::InstructionAnnotation::~InstructionAnnotation()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlJSCompilePass21InstructionAnnotationD1Ev(
    QQmlJSCompilePass::InstructionAnnotation *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQmlCompiler/private/qqmljsregistercontent_p.h>

//  QQmlJSCompilePass::InstructionAnnotation::InstructionAnnotation()
extern "C" Q_DECL_EXPORT
QQmlJSCompilePass::InstructionAnnotation *ritual_ZN17QQmlJSCompilePass21InstructionAnnotationC1Ev() {
  return new QQmlJSCompilePass::InstructionAnnotation();
}

//  QQmlJSCompilePass::InstructionAnnotation::InstructionAnnotation(const
//      QQmlJSCompilePass::InstructionAnnotation &other)
extern "C" Q_DECL_EXPORT
QQmlJSCompilePass::InstructionAnnotation *ritual_ZN17QQmlJSCompilePass21InstructionAnnotationC1ERKS0_(
    const QQmlJSCompilePass::InstructionAnnotation *other) {
  return new QQmlJSCompilePass::InstructionAnnotation(*other);
}

//  reads the data member QQmlJSRegisterContent
//      QQmlJSCompilePass::InstructionAnnotation::changedRegister
extern "C" Q_DECL_EXPORT
QQmlJSRegisterContent *ritual_get_17QQmlJSCompilePass21InstructionAnnotation15changedRegister(
    QQmlJSCompilePass::InstructionAnnotation *self) {
  return &self->changedRegister;
}

//  writes the data member QQmlJSRegisterContent
//      QQmlJSCompilePass::InstructionAnnotation::changedRegister
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSCompilePass21InstructionAnnotation15changedRegister(
    QQmlJSCompilePass::InstructionAnnotation *self,
    const QQmlJSRegisterContent *value) {
  self->changedRegister = *value;
}

//  reads the data member int
//      QQmlJSCompilePass::InstructionAnnotation::changedRegisterIndex
extern "C" Q_DECL_EXPORT
int ritual_get_17QQmlJSCompilePass21InstructionAnnotation20changedRegisterIndex(
    QQmlJSCompilePass::InstructionAnnotation *self) {
  return self->changedRegisterIndex;
}

//  writes the data member int
//      QQmlJSCompilePass::InstructionAnnotation::changedRegisterIndex
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSCompilePass21InstructionAnnotation20changedRegisterIndex(
    QQmlJSCompilePass::InstructionAnnotation *self,
    int value) {
  self->changedRegisterIndex = value;
}

//  reads the data member bool
//      QQmlJSCompilePass::InstructionAnnotation::hasInternalSideEffects
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQmlJSCompilePass21InstructionAnnotation22hasInternalSideEffects(
    QQmlJSCompilePass::InstructionAnnotation *self) {
  return self->hasInternalSideEffects;
}

//  writes the data member bool
//      QQmlJSCompilePass::InstructionAnnotation::hasInternalSideEffects
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSCompilePass21InstructionAnnotation22hasInternalSideEffects(
    QQmlJSCompilePass::InstructionAnnotation *self,
    bool value) {
  self->hasInternalSideEffects = value;
}

//  reads the data member bool
//      QQmlJSCompilePass::InstructionAnnotation::hasExternalSideEffects
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQmlJSCompilePass21InstructionAnnotation22hasExternalSideEffects(
    QQmlJSCompilePass::InstructionAnnotation *self) {
  return self->hasExternalSideEffects;
}

//  writes the data member bool
//      QQmlJSCompilePass::InstructionAnnotation::hasExternalSideEffects
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSCompilePass21InstructionAnnotation22hasExternalSideEffects(
    QQmlJSCompilePass::InstructionAnnotation *self,
    bool value) {
  self->hasExternalSideEffects = value;
}

//  reads the data member bool
//      QQmlJSCompilePass::InstructionAnnotation::isRename
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQmlJSCompilePass21InstructionAnnotation8isRename(
    QQmlJSCompilePass::InstructionAnnotation *self) {
  return self->isRename;
}

//  writes the data member bool
//      QQmlJSCompilePass::InstructionAnnotation::isRename
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSCompilePass21InstructionAnnotation8isRename(
    QQmlJSCompilePass::InstructionAnnotation *self,
    bool value) {
  self->isRename = value;
}

//  reads the data member bool
//      QQmlJSCompilePass::InstructionAnnotation::isShadowable
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQmlJSCompilePass21InstructionAnnotation12isShadowable(
    QQmlJSCompilePass::InstructionAnnotation *self) {
  return self->isShadowable;
}

//  writes the data member bool
//      QQmlJSCompilePass::InstructionAnnotation::isShadowable
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSCompilePass21InstructionAnnotation12isShadowable(
    QQmlJSCompilePass::InstructionAnnotation *self,
    bool value) {
  self->isShadowable = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJSCompilePass::InstructionAnnotation, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJSCompilePass_InstructionAnnotation() {
  return new QMetaType(QMetaType::fromType<QQmlJSCompilePass::InstructionAnnotation>());
}
