//  Written by hand on 2026-11-25 from
//  QtScxml/6.12.0/QtScxml/private/qscxmlexecutablecontent_p.h,
//  Qt 6.12.0, from Qt's source. Kept as it is when the generator runs
//  again.
//  The two 'params' functions are written, with the Array named in full
//  (QScxmlExecutableContent::Array), as the generator wrote it without
//  its namespace. Array itself is a template and gets none.
#include <QtScxml/private/qscxmlglobals_p.h>
#include <QtScxml/private/qscxmlexecutablecontent_p.h>

//  InstructionType QScxmlExecutableContent::Send::kind()
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::Instruction::InstructionType ritual_ZN23QScxmlExecutableContent4Send4kindEv() {
  return QScxmlExecutableContent::Send::kind();
}

//  int QScxmlExecutableContent::Send::paramsOffset() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK23QScxmlExecutableContent4Send12paramsOffsetEv(
    const QScxmlExecutableContent::Send *self) {
  return self->paramsOffset();
}

//  int QScxmlExecutableContent::Send::size() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK23QScxmlExecutableContent4Send4sizeEv(
    const QScxmlExecutableContent::Send *self) {
  return self->size();
}

//  const Array<ParameterInfo> *QScxmlExecutableContent::Send::params() const
extern "C" Q_DECL_EXPORT
const QScxmlExecutableContent::Array<QScxmlExecutableContent::ParameterInfo> *ritual_ZNK23QScxmlExecutableContent4Send6paramsEv(
    const QScxmlExecutableContent::Send *self) {
  return self->params();
}

//  Array<ParameterInfo> *QScxmlExecutableContent::Send::params()
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::Array<QScxmlExecutableContent::ParameterInfo> *ritual_ZN23QScxmlExecutableContent4Send6paramsEv(
    QScxmlExecutableContent::Send *self) {
  return self->params();
}

//  int QScxmlExecutableContent::Send::calculateExtraSize(int paramCount, int
//      nameCount)
extern "C" Q_DECL_EXPORT
int ritual_ZN23QScxmlExecutableContent4Send18calculateExtraSizeEii(
    int paramCount,
    int nameCount) {
  return QScxmlExecutableContent::Send::calculateExtraSize(
      paramCount,
      nameCount);
}

//  QScxmlExecutableContent::Send::~Send()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QScxmlExecutableContent4SendD1Ev(
    QScxmlExecutableContent::Send *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtScxml/QtScxml>

//  QScxmlExecutableContent::Send::Send()
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::Send *ritual_ZN23QScxmlExecutableContent4SendC1Ev() {
  return new QScxmlExecutableContent::Send();
}

//  QScxmlExecutableContent::Send::Send(const QScxmlExecutableContent::Send
//      &other)
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::Send *ritual_ZN23QScxmlExecutableContent4SendC1ERKS0_(
    const QScxmlExecutableContent::Send *other) {
  return new QScxmlExecutableContent::Send(*other);
}

//  reads the data member StringId
//      QScxmlExecutableContent::Send::instructionLocation
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::StringId ritual_get_23QScxmlExecutableContent4Send19instructionLocation(
    QScxmlExecutableContent::Send *self) {
  return self->instructionLocation;
}

//  writes the data member StringId
//      QScxmlExecutableContent::Send::instructionLocation
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent4Send19instructionLocation(
    QScxmlExecutableContent::Send *self,
    QScxmlExecutableContent::StringId value) {
  self->instructionLocation = value;
}

//  reads the data member StringId QScxmlExecutableContent::Send::event
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::StringId ritual_get_23QScxmlExecutableContent4Send5event(
    QScxmlExecutableContent::Send *self) {
  return self->event;
}

//  writes the data member StringId QScxmlExecutableContent::Send::event
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent4Send5event(
    QScxmlExecutableContent::Send *self,
    QScxmlExecutableContent::StringId value) {
  self->event = value;
}

//  reads the data member EvaluatorId
//      QScxmlExecutableContent::Send::eventexpr
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::EvaluatorId ritual_get_23QScxmlExecutableContent4Send9eventexpr(
    QScxmlExecutableContent::Send *self) {
  return self->eventexpr;
}

//  writes the data member EvaluatorId
//      QScxmlExecutableContent::Send::eventexpr
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent4Send9eventexpr(
    QScxmlExecutableContent::Send *self,
    QScxmlExecutableContent::EvaluatorId value) {
  self->eventexpr = value;
}

//  reads the data member StringId QScxmlExecutableContent::Send::type
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::StringId ritual_get_23QScxmlExecutableContent4Send4type(
    QScxmlExecutableContent::Send *self) {
  return self->type;
}

//  writes the data member StringId QScxmlExecutableContent::Send::type
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent4Send4type(
    QScxmlExecutableContent::Send *self,
    QScxmlExecutableContent::StringId value) {
  self->type = value;
}

//  reads the data member EvaluatorId QScxmlExecutableContent::Send::typeexpr
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::EvaluatorId ritual_get_23QScxmlExecutableContent4Send8typeexpr(
    QScxmlExecutableContent::Send *self) {
  return self->typeexpr;
}

//  writes the data member EvaluatorId
//      QScxmlExecutableContent::Send::typeexpr
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent4Send8typeexpr(
    QScxmlExecutableContent::Send *self,
    QScxmlExecutableContent::EvaluatorId value) {
  self->typeexpr = value;
}

//  reads the data member StringId QScxmlExecutableContent::Send::target
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::StringId ritual_get_23QScxmlExecutableContent4Send6target(
    QScxmlExecutableContent::Send *self) {
  return self->target;
}

//  writes the data member StringId QScxmlExecutableContent::Send::target
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent4Send6target(
    QScxmlExecutableContent::Send *self,
    QScxmlExecutableContent::StringId value) {
  self->target = value;
}

//  reads the data member EvaluatorId
//      QScxmlExecutableContent::Send::targetexpr
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::EvaluatorId ritual_get_23QScxmlExecutableContent4Send10targetexpr(
    QScxmlExecutableContent::Send *self) {
  return self->targetexpr;
}

//  writes the data member EvaluatorId
//      QScxmlExecutableContent::Send::targetexpr
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent4Send10targetexpr(
    QScxmlExecutableContent::Send *self,
    QScxmlExecutableContent::EvaluatorId value) {
  self->targetexpr = value;
}

//  reads the data member StringId QScxmlExecutableContent::Send::id
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::StringId ritual_get_23QScxmlExecutableContent4Send2id(
    QScxmlExecutableContent::Send *self) {
  return self->id;
}

//  writes the data member StringId QScxmlExecutableContent::Send::id
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent4Send2id(
    QScxmlExecutableContent::Send *self,
    QScxmlExecutableContent::StringId value) {
  self->id = value;
}

//  reads the data member StringId QScxmlExecutableContent::Send::idLocation
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::StringId ritual_get_23QScxmlExecutableContent4Send10idLocation(
    QScxmlExecutableContent::Send *self) {
  return self->idLocation;
}

//  writes the data member StringId QScxmlExecutableContent::Send::idLocation
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent4Send10idLocation(
    QScxmlExecutableContent::Send *self,
    QScxmlExecutableContent::StringId value) {
  self->idLocation = value;
}

//  reads the data member StringId QScxmlExecutableContent::Send::delay
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::StringId ritual_get_23QScxmlExecutableContent4Send5delay(
    QScxmlExecutableContent::Send *self) {
  return self->delay;
}

//  writes the data member StringId QScxmlExecutableContent::Send::delay
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent4Send5delay(
    QScxmlExecutableContent::Send *self,
    QScxmlExecutableContent::StringId value) {
  self->delay = value;
}

//  reads the data member EvaluatorId
//      QScxmlExecutableContent::Send::delayexpr
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::EvaluatorId ritual_get_23QScxmlExecutableContent4Send9delayexpr(
    QScxmlExecutableContent::Send *self) {
  return self->delayexpr;
}

//  writes the data member EvaluatorId
//      QScxmlExecutableContent::Send::delayexpr
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent4Send9delayexpr(
    QScxmlExecutableContent::Send *self,
    QScxmlExecutableContent::EvaluatorId value) {
  self->delayexpr = value;
}

//  reads the data member StringId QScxmlExecutableContent::Send::content
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::StringId ritual_get_23QScxmlExecutableContent4Send7content(
    QScxmlExecutableContent::Send *self) {
  return self->content;
}

//  writes the data member StringId QScxmlExecutableContent::Send::content
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent4Send7content(
    QScxmlExecutableContent::Send *self,
    QScxmlExecutableContent::StringId value) {
  self->content = value;
}

//  reads the data member EvaluatorId
//      QScxmlExecutableContent::Send::contentexpr
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::EvaluatorId ritual_get_23QScxmlExecutableContent4Send11contentexpr(
    QScxmlExecutableContent::Send *self) {
  return self->contentexpr;
}

//  writes the data member EvaluatorId
//      QScxmlExecutableContent::Send::contentexpr
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent4Send11contentexpr(
    QScxmlExecutableContent::Send *self,
    QScxmlExecutableContent::EvaluatorId value) {
  self->contentexpr = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QScxmlExecutableContent::Send, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QScxmlExecutableContent_Send() {
  return new QMetaType(QMetaType::fromType<QScxmlExecutableContent::Send>());
}
