//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/6.12.0/QtScxml/private/qscxmlexecutablecontent_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtScxml/private/qscxmlglobals_p.h>
#include <QtScxml/QtScxml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxml/private/qscxmlexecutablecontent_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  InstructionType QScxmlExecutableContent::Initialize::kind()
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::Instruction::InstructionType ritual_ZN23QScxmlExecutableContent10Initialize4kindEv() {
  return QScxmlExecutableContent::Initialize::kind();
}

//  int QScxmlExecutableContent::Initialize::size() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK23QScxmlExecutableContent10Initialize4sizeEv(
    const QScxmlExecutableContent::Initialize *self) {
  return self->size();
}

//  QScxmlExecutableContent::Initialize::~Initialize()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QScxmlExecutableContent10InitializeD1Ev(
    QScxmlExecutableContent::Initialize *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QScxmlExecutableContent::Initialize::Initialize()
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::Initialize *ritual_ZN23QScxmlExecutableContent10InitializeC1Ev() {
  return new QScxmlExecutableContent::Initialize();
}

//  QScxmlExecutableContent::Initialize::Initialize(const
//      QScxmlExecutableContent::Initialize &other)
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::Initialize *ritual_ZN23QScxmlExecutableContent10InitializeC1ERKS0_(
    const QScxmlExecutableContent::Initialize *other) {
  return new QScxmlExecutableContent::Initialize(*other);
}

//  reads the data member EvaluatorId
//      QScxmlExecutableContent::Initialize::expression
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::EvaluatorId ritual_get_23QScxmlExecutableContent10Initialize10expression(
    QScxmlExecutableContent::Initialize *self) {
  return self->expression;
}

//  writes the data member EvaluatorId
//      QScxmlExecutableContent::Initialize::expression
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent10Initialize10expression(
    QScxmlExecutableContent::Initialize *self,
    QScxmlExecutableContent::EvaluatorId value) {
  self->expression = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QScxmlExecutableContent::Initialize, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QScxmlExecutableContent_Initialize() {
  return new QMetaType(QMetaType::fromType<QScxmlExecutableContent::Initialize>());
}
