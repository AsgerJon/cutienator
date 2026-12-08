//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/6.12.0/QtScxml/private/qscxmlexecutablecontent_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtScxml/private/qscxmlglobals_p.h>
#include <QtScxml/QtScxml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxml/private/qscxmlexecutablecontent_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  InstructionType QScxmlExecutableContent::Log::kind()
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::Instruction::InstructionType ritual_ZN23QScxmlExecutableContent3Log4kindEv() {
  return QScxmlExecutableContent::Log::kind();
}

//  int QScxmlExecutableContent::Log::size() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK23QScxmlExecutableContent3Log4sizeEv(
    const QScxmlExecutableContent::Log *self) {
  return self->size();
}

//  QScxmlExecutableContent::Log::~Log()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QScxmlExecutableContent3LogD1Ev(
    QScxmlExecutableContent::Log *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QScxmlExecutableContent::Log::Log()
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::Log *ritual_ZN23QScxmlExecutableContent3LogC1Ev() {
  return new QScxmlExecutableContent::Log();
}

//  QScxmlExecutableContent::Log::Log(const QScxmlExecutableContent::Log
//      &other)
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::Log *ritual_ZN23QScxmlExecutableContent3LogC1ERKS0_(
    const QScxmlExecutableContent::Log *other) {
  return new QScxmlExecutableContent::Log(*other);
}

//  reads the data member StringId QScxmlExecutableContent::Log::label
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::StringId ritual_get_23QScxmlExecutableContent3Log5label(
    QScxmlExecutableContent::Log *self) {
  return self->label;
}

//  writes the data member StringId QScxmlExecutableContent::Log::label
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent3Log5label(
    QScxmlExecutableContent::Log *self,
    QScxmlExecutableContent::StringId value) {
  self->label = value;
}

//  reads the data member EvaluatorId QScxmlExecutableContent::Log::expr
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::EvaluatorId ritual_get_23QScxmlExecutableContent3Log4expr(
    QScxmlExecutableContent::Log *self) {
  return self->expr;
}

//  writes the data member EvaluatorId QScxmlExecutableContent::Log::expr
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent3Log4expr(
    QScxmlExecutableContent::Log *self,
    QScxmlExecutableContent::EvaluatorId value) {
  self->expr = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QScxmlExecutableContent::Log, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QScxmlExecutableContent_Log() {
  return new QMetaType(QMetaType::fromType<QScxmlExecutableContent::Log>());
}
