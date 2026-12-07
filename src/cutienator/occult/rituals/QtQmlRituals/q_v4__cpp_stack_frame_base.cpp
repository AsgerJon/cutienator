//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4stackframe_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4stackframe_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::CppStackFrameBase::~CppStackFrameBase()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV417CppStackFrameBaseD1Ev(QV4::CppStackFrameBase *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::CppStackFrameBase::CppStackFrameBase()
extern "C" Q_DECL_EXPORT
QV4::CppStackFrameBase *ritual_ZN3QV417CppStackFrameBaseC1Ev() {
  return new QV4::CppStackFrameBase();
}

//  QV4::CppStackFrameBase::CppStackFrameBase(const QV4::CppStackFrameBase
//      &other)
extern "C" Q_DECL_EXPORT
QV4::CppStackFrameBase *ritual_ZN3QV417CppStackFrameBaseC1ERKS0_(
    const QV4::CppStackFrameBase *other) {
  return new QV4::CppStackFrameBase(*other);
}

//  reads the data member CppStackFrame * QV4::CppStackFrameBase::parent
extern "C" Q_DECL_EXPORT
QV4::CppStackFrame *ritual_get_3QV417CppStackFrameBase6parent(
    QV4::CppStackFrameBase *self) {
  return self->parent;
}

//  writes the data member CppStackFrame * QV4::CppStackFrameBase::parent
extern "C" Q_DECL_EXPORT
void ritual_set_3QV417CppStackFrameBase6parent(
    QV4::CppStackFrameBase *self,
    QV4::CppStackFrame *value) {
  self->parent = value;
}

//  reads the data member Function * QV4::CppStackFrameBase::v4Function
extern "C" Q_DECL_EXPORT
QV4::Function *ritual_get_3QV417CppStackFrameBase10v4Function(
    QV4::CppStackFrameBase *self) {
  return self->v4Function;
}

//  writes the data member Function * QV4::CppStackFrameBase::v4Function
extern "C" Q_DECL_EXPORT
void ritual_set_3QV417CppStackFrameBase10v4Function(
    QV4::CppStackFrameBase *self,
    QV4::Function *value) {
  self->v4Function = value;
}

//  reads the data member int QV4::CppStackFrameBase::originalArgumentsCount
extern "C" Q_DECL_EXPORT
int ritual_get_3QV417CppStackFrameBase22originalArgumentsCount(
    QV4::CppStackFrameBase *self) {
  return self->originalArgumentsCount;
}

//  writes the data member int QV4::CppStackFrameBase::originalArgumentsCount
extern "C" Q_DECL_EXPORT
void ritual_set_3QV417CppStackFrameBase22originalArgumentsCount(
    QV4::CppStackFrameBase *self,
    int value) {
  self->originalArgumentsCount = value;
}

//  reads the data member int QV4::CppStackFrameBase::instructionPointer
extern "C" Q_DECL_EXPORT
int ritual_get_3QV417CppStackFrameBase18instructionPointer(
    QV4::CppStackFrameBase *self) {
  return self->instructionPointer;
}

//  writes the data member int QV4::CppStackFrameBase::instructionPointer
extern "C" Q_DECL_EXPORT
void ritual_set_3QV417CppStackFrameBase18instructionPointer(
    QV4::CppStackFrameBase *self,
    int value) {
  self->instructionPointer = value;
}

//  reads the data member Kind QV4::CppStackFrameBase::kind
extern "C" Q_DECL_EXPORT
QV4::CppStackFrameBase::Kind ritual_get_3QV417CppStackFrameBase4kind(
    QV4::CppStackFrameBase *self) {
  return self->kind;
}

//  writes the data member Kind QV4::CppStackFrameBase::kind
extern "C" Q_DECL_EXPORT
void ritual_set_3QV417CppStackFrameBase4kind(
    QV4::CppStackFrameBase *self,
    QV4::CppStackFrameBase::Kind value) {
  self->kind = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::CppStackFrameBase, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_CppStackFrameBase() {
  return new QMetaType(QMetaType::fromType<QV4::CppStackFrameBase>());
}
