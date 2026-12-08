//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljscompilepass_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljscompilepass_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool operator==(const VirtualRegister &a, const VirtualRegister &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKN17QQmlJSCompilePass15VirtualRegisterES2_(
    const QQmlJSCompilePass::VirtualRegister *a,
    const QQmlJSCompilePass::VirtualRegister *b) {
  return operator==(*a, *b);
}

//  QQmlJSCompilePass::VirtualRegister::~VirtualRegister()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlJSCompilePass15VirtualRegisterD1Ev(
    QQmlJSCompilePass::VirtualRegister *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQmlCompiler/private/qqmljsregistercontent_p.h>

//  QQmlJSCompilePass::VirtualRegister::VirtualRegister()
extern "C" Q_DECL_EXPORT
QQmlJSCompilePass::VirtualRegister *ritual_ZN17QQmlJSCompilePass15VirtualRegisterC1Ev() {
  return new QQmlJSCompilePass::VirtualRegister();
}

//  QQmlJSCompilePass::VirtualRegister::VirtualRegister(const
//      QQmlJSCompilePass::VirtualRegister &other)
extern "C" Q_DECL_EXPORT
QQmlJSCompilePass::VirtualRegister *ritual_ZN17QQmlJSCompilePass15VirtualRegisterC1ERKS0_(
    const QQmlJSCompilePass::VirtualRegister *other) {
  return new QQmlJSCompilePass::VirtualRegister(*other);
}

//  reads the data member QQmlJSRegisterContent
//      QQmlJSCompilePass::VirtualRegister::content
extern "C" Q_DECL_EXPORT
QQmlJSRegisterContent *ritual_get_17QQmlJSCompilePass15VirtualRegister7content(
    QQmlJSCompilePass::VirtualRegister *self) {
  return &self->content;
}

//  writes the data member QQmlJSRegisterContent
//      QQmlJSCompilePass::VirtualRegister::content
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSCompilePass15VirtualRegister7content(
    QQmlJSCompilePass::VirtualRegister *self,
    const QQmlJSRegisterContent *value) {
  self->content = *value;
}

//  reads the data member bool QQmlJSCompilePass::VirtualRegister::canMove
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQmlJSCompilePass15VirtualRegister7canMove(
    QQmlJSCompilePass::VirtualRegister *self) {
  return self->canMove;
}

//  writes the data member bool QQmlJSCompilePass::VirtualRegister::canMove
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSCompilePass15VirtualRegister7canMove(
    QQmlJSCompilePass::VirtualRegister *self,
    bool value) {
  self->canMove = value;
}

//  reads the data member bool
//      QQmlJSCompilePass::VirtualRegister::affectedBySideEffects
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQmlJSCompilePass15VirtualRegister21affectedBySideEffects(
    QQmlJSCompilePass::VirtualRegister *self) {
  return self->affectedBySideEffects;
}

//  writes the data member bool
//      QQmlJSCompilePass::VirtualRegister::affectedBySideEffects
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSCompilePass15VirtualRegister21affectedBySideEffects(
    QQmlJSCompilePass::VirtualRegister *self,
    bool value) {
  self->affectedBySideEffects = value;
}

//  reads the data member bool
//      QQmlJSCompilePass::VirtualRegister::isShadowable
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQmlJSCompilePass15VirtualRegister12isShadowable(
    QQmlJSCompilePass::VirtualRegister *self) {
  return self->isShadowable;
}

//  writes the data member bool
//      QQmlJSCompilePass::VirtualRegister::isShadowable
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlJSCompilePass15VirtualRegister12isShadowable(
    QQmlJSCompilePass::VirtualRegister *self,
    bool value) {
  self->isShadowable = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJSCompilePass::VirtualRegister, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJSCompilePass_VirtualRegister() {
  return new QMetaType(QMetaType::fromType<QQmlJSCompilePass::VirtualRegister>());
}
