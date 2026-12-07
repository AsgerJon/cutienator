//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/6.12.0/QtScxml/private/qscxmlexecutablecontent_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtScxml/private/qscxmlglobals_p.h>
#include <QtScxml/QtScxml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxml/private/qscxmlexecutablecontent_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  InstructionType QScxmlExecutableContent::DoneData::kind()
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::Instruction::InstructionType ritual_ZN23QScxmlExecutableContent8DoneData4kindEv() {
  return QScxmlExecutableContent::DoneData::kind();
}

//  QScxmlExecutableContent::DoneData::~DoneData()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QScxmlExecutableContent8DoneDataD1Ev(
    QScxmlExecutableContent::DoneData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QScxmlExecutableContent::DoneData::DoneData()
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::DoneData *ritual_ZN23QScxmlExecutableContent8DoneDataC1Ev() {
  return new QScxmlExecutableContent::DoneData();
}

//  QScxmlExecutableContent::DoneData::DoneData(const
//      QScxmlExecutableContent::DoneData &other)
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::DoneData *ritual_ZN23QScxmlExecutableContent8DoneDataC1ERKS0_(
    const QScxmlExecutableContent::DoneData *other) {
  return new QScxmlExecutableContent::DoneData(*other);
}

//  reads the data member StringId
//      QScxmlExecutableContent::DoneData::location
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::StringId ritual_get_23QScxmlExecutableContent8DoneData8location(
    QScxmlExecutableContent::DoneData *self) {
  return self->location;
}

//  writes the data member StringId
//      QScxmlExecutableContent::DoneData::location
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent8DoneData8location(
    QScxmlExecutableContent::DoneData *self,
    QScxmlExecutableContent::StringId value) {
  self->location = value;
}

//  reads the data member StringId
//      QScxmlExecutableContent::DoneData::contents
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::StringId ritual_get_23QScxmlExecutableContent8DoneData8contents(
    QScxmlExecutableContent::DoneData *self) {
  return self->contents;
}

//  writes the data member StringId
//      QScxmlExecutableContent::DoneData::contents
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent8DoneData8contents(
    QScxmlExecutableContent::DoneData *self,
    QScxmlExecutableContent::StringId value) {
  self->contents = value;
}

//  reads the data member EvaluatorId QScxmlExecutableContent::DoneData::expr
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::EvaluatorId ritual_get_23QScxmlExecutableContent8DoneData4expr(
    QScxmlExecutableContent::DoneData *self) {
  return self->expr;
}

//  writes the data member EvaluatorId
//      QScxmlExecutableContent::DoneData::expr
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent8DoneData4expr(
    QScxmlExecutableContent::DoneData *self,
    QScxmlExecutableContent::EvaluatorId value) {
  self->expr = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QScxmlExecutableContent::DoneData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QScxmlExecutableContent_DoneData() {
  return new QMetaType(QMetaType::fromType<QScxmlExecutableContent::DoneData>());
}
