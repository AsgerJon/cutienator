//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/6.12.0/QtScxml/private/qscxmlexecutablecontent_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtScxml/private/qscxmlglobals_p.h>
#include <QtScxml/QtScxml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxml/private/qscxmlexecutablecontent_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  InstructionType QScxmlExecutableContent::Cancel::kind()
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::Instruction::InstructionType ritual_ZN23QScxmlExecutableContent6Cancel4kindEv() {
  return QScxmlExecutableContent::Cancel::kind();
}

//  int QScxmlExecutableContent::Cancel::size() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK23QScxmlExecutableContent6Cancel4sizeEv(
    const QScxmlExecutableContent::Cancel *self) {
  return self->size();
}

//  QScxmlExecutableContent::Cancel::~Cancel()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QScxmlExecutableContent6CancelD1Ev(
    QScxmlExecutableContent::Cancel *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QScxmlExecutableContent::Cancel::Cancel()
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::Cancel *ritual_ZN23QScxmlExecutableContent6CancelC1Ev() {
  return new QScxmlExecutableContent::Cancel();
}

//  QScxmlExecutableContent::Cancel::Cancel(const
//      QScxmlExecutableContent::Cancel &other)
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::Cancel *ritual_ZN23QScxmlExecutableContent6CancelC1ERKS0_(
    const QScxmlExecutableContent::Cancel *other) {
  return new QScxmlExecutableContent::Cancel(*other);
}

//  reads the data member StringId QScxmlExecutableContent::Cancel::sendid
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::StringId ritual_get_23QScxmlExecutableContent6Cancel6sendid(
    QScxmlExecutableContent::Cancel *self) {
  return self->sendid;
}

//  writes the data member StringId QScxmlExecutableContent::Cancel::sendid
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent6Cancel6sendid(
    QScxmlExecutableContent::Cancel *self,
    QScxmlExecutableContent::StringId value) {
  self->sendid = value;
}

//  reads the data member EvaluatorId
//      QScxmlExecutableContent::Cancel::sendidexpr
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::EvaluatorId ritual_get_23QScxmlExecutableContent6Cancel10sendidexpr(
    QScxmlExecutableContent::Cancel *self) {
  return self->sendidexpr;
}

//  writes the data member EvaluatorId
//      QScxmlExecutableContent::Cancel::sendidexpr
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent6Cancel10sendidexpr(
    QScxmlExecutableContent::Cancel *self,
    QScxmlExecutableContent::EvaluatorId value) {
  self->sendidexpr = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QScxmlExecutableContent::Cancel, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QScxmlExecutableContent_Cancel() {
  return new QMetaType(QMetaType::fromType<QScxmlExecutableContent::Cancel>());
}
