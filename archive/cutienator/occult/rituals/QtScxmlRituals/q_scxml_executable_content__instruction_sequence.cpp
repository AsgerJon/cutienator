//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/6.12.0/QtScxml/private/qscxmlexecutablecontent_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtScxml/private/qscxmlglobals_p.h>
#include <QtScxml/QtScxml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxml/private/qscxmlexecutablecontent_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  InstructionType QScxmlExecutableContent::InstructionSequence::kind()
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::Instruction::InstructionType ritual_ZN23QScxmlExecutableContent19InstructionSequence4kindEv() {
  return QScxmlExecutableContent::InstructionSequence::kind();
}

//  const InstructionId
//      *QScxmlExecutableContent::InstructionSequence::instructions() const
extern "C" Q_DECL_EXPORT
const QScxmlExecutableContent::InstructionId *ritual_ZNK23QScxmlExecutableContent19InstructionSequence12instructionsEv(
    const QScxmlExecutableContent::InstructionSequence *self) {
  return self->instructions();
}

//  int QScxmlExecutableContent::InstructionSequence::size() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK23QScxmlExecutableContent19InstructionSequence4sizeEv(
    const QScxmlExecutableContent::InstructionSequence *self) {
  return self->size();
}

//  QScxmlExecutableContent::InstructionSequence::~InstructionSequence()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QScxmlExecutableContent19InstructionSequenceD1Ev(
    QScxmlExecutableContent::InstructionSequence *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QScxmlExecutableContent::InstructionSequence::InstructionSequence()
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::InstructionSequence *ritual_ZN23QScxmlExecutableContent19InstructionSequenceC1Ev() {
  return new QScxmlExecutableContent::InstructionSequence();
}

//  QScxmlExecutableContent::InstructionSequence::InstructionSequence(const
//      QScxmlExecutableContent::InstructionSequence &other)
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::InstructionSequence *ritual_ZN23QScxmlExecutableContent19InstructionSequenceC1ERKS0_(
    const QScxmlExecutableContent::InstructionSequence *other) {
  return new QScxmlExecutableContent::InstructionSequence(*other);
}

//  reads the data member qint32
//      QScxmlExecutableContent::InstructionSequence::entryCount
extern "C" Q_DECL_EXPORT
qint32 ritual_get_23QScxmlExecutableContent19InstructionSequence10entryCount(
    QScxmlExecutableContent::InstructionSequence *self) {
  return self->entryCount;
}

//  writes the data member qint32
//      QScxmlExecutableContent::InstructionSequence::entryCount
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent19InstructionSequence10entryCount(
    QScxmlExecutableContent::InstructionSequence *self,
    qint32 value) {
  self->entryCount = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QScxmlExecutableContent::InstructionSequence, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QScxmlExecutableContent_InstructionSequence() {
  return new QMetaType(QMetaType::fromType<QScxmlExecutableContent::InstructionSequence>());
}
