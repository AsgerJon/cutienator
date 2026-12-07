//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/6.12.0/QtScxml/private/qscxmlexecutablecontent_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtScxml/private/qscxmlglobals_p.h>
#include <QtScxml/QtScxml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxml/private/qscxmlexecutablecontent_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  InstructionType QScxmlExecutableContent::JavaScript::kind()
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::Instruction::InstructionType ritual_ZN23QScxmlExecutableContent10JavaScript4kindEv() {
  return QScxmlExecutableContent::JavaScript::kind();
}

//  int QScxmlExecutableContent::JavaScript::size() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK23QScxmlExecutableContent10JavaScript4sizeEv(
    const QScxmlExecutableContent::JavaScript *self) {
  return self->size();
}

//  QScxmlExecutableContent::JavaScript::~JavaScript()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QScxmlExecutableContent10JavaScriptD1Ev(
    QScxmlExecutableContent::JavaScript *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QScxmlExecutableContent::JavaScript::JavaScript()
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::JavaScript *ritual_ZN23QScxmlExecutableContent10JavaScriptC1Ev() {
  return new QScxmlExecutableContent::JavaScript();
}

//  QScxmlExecutableContent::JavaScript::JavaScript(const
//      QScxmlExecutableContent::JavaScript &other)
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::JavaScript *ritual_ZN23QScxmlExecutableContent10JavaScriptC1ERKS0_(
    const QScxmlExecutableContent::JavaScript *other) {
  return new QScxmlExecutableContent::JavaScript(*other);
}

//  reads the data member EvaluatorId QScxmlExecutableContent::JavaScript::go
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::EvaluatorId ritual_get_23QScxmlExecutableContent10JavaScript2go(
    QScxmlExecutableContent::JavaScript *self) {
  return self->go;
}

//  writes the data member EvaluatorId
//      QScxmlExecutableContent::JavaScript::go
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent10JavaScript2go(
    QScxmlExecutableContent::JavaScript *self,
    QScxmlExecutableContent::EvaluatorId value) {
  self->go = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QScxmlExecutableContent::JavaScript, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QScxmlExecutableContent_JavaScript() {
  return new QMetaType(QMetaType::fromType<QScxmlExecutableContent::JavaScript>());
}
