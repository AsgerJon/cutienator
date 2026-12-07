//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/6.12.0/QtScxml/private/qscxmlexecutablecontent_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtScxml/private/qscxmlglobals_p.h>
#include <QtScxml/QtScxml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxml/private/qscxmlexecutablecontent_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  InstructionType QScxmlExecutableContent::InstructionSequences::kind()
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::Instruction::InstructionType ritual_ZN23QScxmlExecutableContent20InstructionSequences4kindEv() {
  return QScxmlExecutableContent::InstructionSequences::kind();
}

//  const InstructionSequence
//      *QScxmlExecutableContent::InstructionSequences::sequences() const
extern "C" Q_DECL_EXPORT
const QScxmlExecutableContent::InstructionSequence *ritual_ZNK23QScxmlExecutableContent20InstructionSequences9sequencesEv(
    const QScxmlExecutableContent::InstructionSequences *self) {
  return self->sequences();
}

//  int QScxmlExecutableContent::InstructionSequences::size() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK23QScxmlExecutableContent20InstructionSequences4sizeEv(
    const QScxmlExecutableContent::InstructionSequences *self) {
  return self->size();
}

//  const InstructionId
//      *QScxmlExecutableContent::InstructionSequences::at(int pos) const
extern "C" Q_DECL_EXPORT
const QScxmlExecutableContent::InstructionId *ritual_ZNK23QScxmlExecutableContent20InstructionSequences2atEi(
    const QScxmlExecutableContent::InstructionSequences *self,
    int pos) {
  return self->at(pos);
}

//  QScxmlExecutableContent::InstructionSequences::~InstructionSequences()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QScxmlExecutableContent20InstructionSequencesD1Ev(
    QScxmlExecutableContent::InstructionSequences *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QScxmlExecutableContent::InstructionSequences::InstructionSequences()
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::InstructionSequences *ritual_ZN23QScxmlExecutableContent20InstructionSequencesC1Ev() {
  return new QScxmlExecutableContent::InstructionSequences();
}

//  QScxmlExecutableContent::InstructionSequences::InstructionSequences(const
//      QScxmlExecutableContent::InstructionSequences &other)
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::InstructionSequences *ritual_ZN23QScxmlExecutableContent20InstructionSequencesC1ERKS0_(
    const QScxmlExecutableContent::InstructionSequences *other) {
  return new QScxmlExecutableContent::InstructionSequences(*other);
}

//  reads the data member qint32
//      QScxmlExecutableContent::InstructionSequences::sequenceCount
extern "C" Q_DECL_EXPORT
qint32 ritual_get_23QScxmlExecutableContent20InstructionSequences13sequenceCount(
    QScxmlExecutableContent::InstructionSequences *self) {
  return self->sequenceCount;
}

//  writes the data member qint32
//      QScxmlExecutableContent::InstructionSequences::sequenceCount
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent20InstructionSequences13sequenceCount(
    QScxmlExecutableContent::InstructionSequences *self,
    qint32 value) {
  self->sequenceCount = value;
}

//  reads the data member qint32
//      QScxmlExecutableContent::InstructionSequences::entryCount
extern "C" Q_DECL_EXPORT
qint32 ritual_get_23QScxmlExecutableContent20InstructionSequences10entryCount(
    QScxmlExecutableContent::InstructionSequences *self) {
  return self->entryCount;
}

//  writes the data member qint32
//      QScxmlExecutableContent::InstructionSequences::entryCount
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent20InstructionSequences10entryCount(
    QScxmlExecutableContent::InstructionSequences *self,
    qint32 value) {
  self->entryCount = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QScxmlExecutableContent::InstructionSequences, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QScxmlExecutableContent_InstructionSequences() {
  return new QMetaType(QMetaType::fromType<QScxmlExecutableContent::InstructionSequences>());
}
