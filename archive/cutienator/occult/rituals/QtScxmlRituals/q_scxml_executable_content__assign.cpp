//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/6.12.0/QtScxml/private/qscxmlexecutablecontent_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtScxml/private/qscxmlglobals_p.h>
#include <QtScxml/QtScxml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxml/private/qscxmlexecutablecontent_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  InstructionType QScxmlExecutableContent::Assign::kind()
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::Instruction::InstructionType ritual_ZN23QScxmlExecutableContent6Assign4kindEv() {
  return QScxmlExecutableContent::Assign::kind();
}

//  int QScxmlExecutableContent::Assign::size() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK23QScxmlExecutableContent6Assign4sizeEv(
    const QScxmlExecutableContent::Assign *self) {
  return self->size();
}

//  QScxmlExecutableContent::Assign::~Assign()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QScxmlExecutableContent6AssignD1Ev(
    QScxmlExecutableContent::Assign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QScxmlExecutableContent::Assign::Assign()
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::Assign *ritual_ZN23QScxmlExecutableContent6AssignC1Ev() {
  return new QScxmlExecutableContent::Assign();
}

//  QScxmlExecutableContent::Assign::Assign(const
//      QScxmlExecutableContent::Assign &other)
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::Assign *ritual_ZN23QScxmlExecutableContent6AssignC1ERKS0_(
    const QScxmlExecutableContent::Assign *other) {
  return new QScxmlExecutableContent::Assign(*other);
}

//  reads the data member EvaluatorId
//      QScxmlExecutableContent::Assign::expression
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::EvaluatorId ritual_get_23QScxmlExecutableContent6Assign10expression(
    QScxmlExecutableContent::Assign *self) {
  return self->expression;
}

//  writes the data member EvaluatorId
//      QScxmlExecutableContent::Assign::expression
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent6Assign10expression(
    QScxmlExecutableContent::Assign *self,
    QScxmlExecutableContent::EvaluatorId value) {
  self->expression = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QScxmlExecutableContent::Assign, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QScxmlExecutableContent_Assign() {
  return new QMetaType(QMetaType::fromType<QScxmlExecutableContent::Assign>());
}
