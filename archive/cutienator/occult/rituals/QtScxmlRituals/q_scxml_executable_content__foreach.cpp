//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/6.12.0/QtScxml/private/qscxmlexecutablecontent_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtScxml/private/qscxmlglobals_p.h>
#include <QtScxml/QtScxml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxml/private/qscxmlexecutablecontent_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  InstructionType QScxmlExecutableContent::Foreach::kind()
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::Instruction::InstructionType ritual_ZN23QScxmlExecutableContent7Foreach4kindEv() {
  return QScxmlExecutableContent::Foreach::kind();
}

//  int QScxmlExecutableContent::Foreach::size() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK23QScxmlExecutableContent7Foreach4sizeEv(
    const QScxmlExecutableContent::Foreach *self) {
  return self->size();
}

//  const InstructionId *QScxmlExecutableContent::Foreach::blockstart() const
extern "C" Q_DECL_EXPORT
const QScxmlExecutableContent::InstructionId *ritual_ZNK23QScxmlExecutableContent7Foreach10blockstartEv(
    const QScxmlExecutableContent::Foreach *self) {
  return self->blockstart();
}

//  QScxmlExecutableContent::Foreach::~Foreach()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QScxmlExecutableContent7ForeachD1Ev(
    QScxmlExecutableContent::Foreach *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QScxmlExecutableContent::Foreach::Foreach()
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::Foreach *ritual_ZN23QScxmlExecutableContent7ForeachC1Ev() {
  return new QScxmlExecutableContent::Foreach();
}

//  QScxmlExecutableContent::Foreach::Foreach(const
//      QScxmlExecutableContent::Foreach &other)
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::Foreach *ritual_ZN23QScxmlExecutableContent7ForeachC1ERKS0_(
    const QScxmlExecutableContent::Foreach *other) {
  return new QScxmlExecutableContent::Foreach(*other);
}

//  reads the data member EvaluatorId QScxmlExecutableContent::Foreach::doIt
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::EvaluatorId ritual_get_23QScxmlExecutableContent7Foreach4doIt(
    QScxmlExecutableContent::Foreach *self) {
  return self->doIt;
}

//  writes the data member EvaluatorId QScxmlExecutableContent::Foreach::doIt
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent7Foreach4doIt(
    QScxmlExecutableContent::Foreach *self,
    QScxmlExecutableContent::EvaluatorId value) {
  self->doIt = value;
}

//  reads the data member InstructionSequence
//      QScxmlExecutableContent::Foreach::block
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::InstructionSequence *ritual_get_23QScxmlExecutableContent7Foreach5block(
    QScxmlExecutableContent::Foreach *self) {
  return &self->block;
}

//  writes the data member InstructionSequence
//      QScxmlExecutableContent::Foreach::block
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent7Foreach5block(
    QScxmlExecutableContent::Foreach *self,
    const QScxmlExecutableContent::InstructionSequence *value) {
  self->block = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QScxmlExecutableContent::Foreach, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QScxmlExecutableContent_Foreach() {
  return new QMetaType(QMetaType::fromType<QScxmlExecutableContent::Foreach>());
}
