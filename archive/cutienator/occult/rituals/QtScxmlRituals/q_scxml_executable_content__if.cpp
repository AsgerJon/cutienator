//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/6.12.0/QtScxml/private/qscxmlexecutablecontent_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtScxml/private/qscxmlglobals_p.h>
#include <QtScxml/QtScxml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxml/private/qscxmlexecutablecontent_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  const InstructionSequences *QScxmlExecutableContent::If::blocks() const
extern "C" Q_DECL_EXPORT
const QScxmlExecutableContent::InstructionSequences *ritual_ZNK23QScxmlExecutableContent2If6blocksEv(
    const QScxmlExecutableContent::If *self) {
  return self->blocks();
}

//  InstructionType QScxmlExecutableContent::If::kind()
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::Instruction::InstructionType ritual_ZN23QScxmlExecutableContent2If4kindEv() {
  return QScxmlExecutableContent::If::kind();
}

//  int QScxmlExecutableContent::If::size() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK23QScxmlExecutableContent2If4sizeEv(
    const QScxmlExecutableContent::If *self) {
  return self->size();
}

//  QScxmlExecutableContent::If::~If()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QScxmlExecutableContent2IfD1Ev(
    QScxmlExecutableContent::If *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QScxmlExecutableContent::If::If()
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::If *ritual_ZN23QScxmlExecutableContent2IfC1Ev() {
  return new QScxmlExecutableContent::If();
}

//  QScxmlExecutableContent::If::If(const QScxmlExecutableContent::If &other)
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::If *ritual_ZN23QScxmlExecutableContent2IfC1ERKS0_(
    const QScxmlExecutableContent::If *other) {
  return new QScxmlExecutableContent::If(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QScxmlExecutableContent::If, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QScxmlExecutableContent_If() {
  return new QMetaType(QMetaType::fromType<QScxmlExecutableContent::If>());
}
