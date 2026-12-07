//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4bytecodegenerator_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4bytecodegenerator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Moth::BytecodeGenerator::I::I()
extern "C" Q_DECL_EXPORT
QV4::Moth::BytecodeGenerator::I *ritual_ZN3QV44Moth17BytecodeGenerator1IC1Ev() {
  return new QV4::Moth::BytecodeGenerator::I();
}

//  reads the data member Moth::Instr::Type
//      QV4::Moth::BytecodeGenerator::I::type
extern "C" Q_DECL_EXPORT
QV4::Moth::Instr::Type ritual_get_3QV44Moth17BytecodeGenerator1I4type(
    QV4::Moth::BytecodeGenerator::I *self) {
  return self->type;
}

//  writes the data member Moth::Instr::Type
//      QV4::Moth::BytecodeGenerator::I::type
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth17BytecodeGenerator1I4type(
    QV4::Moth::BytecodeGenerator::I *self,
    QV4::Moth::Instr::Type value) {
  self->type = value;
}

//  reads the data member short QV4::Moth::BytecodeGenerator::I::size
extern "C" Q_DECL_EXPORT
short ritual_get_3QV44Moth17BytecodeGenerator1I4size(
    QV4::Moth::BytecodeGenerator::I *self) {
  return self->size;
}

//  writes the data member short QV4::Moth::BytecodeGenerator::I::size
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth17BytecodeGenerator1I4size(
    QV4::Moth::BytecodeGenerator::I *self,
    short value) {
  self->size = value;
}

//  reads the data member uint QV4::Moth::BytecodeGenerator::I::position
extern "C" Q_DECL_EXPORT
uint ritual_get_3QV44Moth17BytecodeGenerator1I8position(
    QV4::Moth::BytecodeGenerator::I *self) {
  return self->position;
}

//  writes the data member uint QV4::Moth::BytecodeGenerator::I::position
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth17BytecodeGenerator1I8position(
    QV4::Moth::BytecodeGenerator::I *self,
    uint value) {
  self->position = value;
}

//  reads the data member int QV4::Moth::BytecodeGenerator::I::line
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth17BytecodeGenerator1I4line(
    QV4::Moth::BytecodeGenerator::I *self) {
  return self->line;
}

//  writes the data member int QV4::Moth::BytecodeGenerator::I::line
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth17BytecodeGenerator1I4line(
    QV4::Moth::BytecodeGenerator::I *self,
    int value) {
  self->line = value;
}

//  reads the data member int QV4::Moth::BytecodeGenerator::I::statement
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth17BytecodeGenerator1I9statement(
    QV4::Moth::BytecodeGenerator::I *self) {
  return self->statement;
}

//  writes the data member int QV4::Moth::BytecodeGenerator::I::statement
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth17BytecodeGenerator1I9statement(
    QV4::Moth::BytecodeGenerator::I *self,
    int value) {
  self->statement = value;
}

//  reads the data member int QV4::Moth::BytecodeGenerator::I::offsetForJump
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth17BytecodeGenerator1I13offsetForJump(
    QV4::Moth::BytecodeGenerator::I *self) {
  return self->offsetForJump;
}

//  writes the data member int QV4::Moth::BytecodeGenerator::I::offsetForJump
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth17BytecodeGenerator1I13offsetForJump(
    QV4::Moth::BytecodeGenerator::I *self,
    int value) {
  self->offsetForJump = value;
}

//  reads the data member int QV4::Moth::BytecodeGenerator::I::linkedLabel
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth17BytecodeGenerator1I11linkedLabel(
    QV4::Moth::BytecodeGenerator::I *self) {
  return self->linkedLabel;
}

//  writes the data member int QV4::Moth::BytecodeGenerator::I::linkedLabel
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth17BytecodeGenerator1I11linkedLabel(
    QV4::Moth::BytecodeGenerator::I *self,
    int value) {
  self->linkedLabel = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<QV4::Moth::BytecodeGenerator::I>::QList()
extern "C" Q_DECL_EXPORT
QList<QV4::Moth::BytecodeGenerator::I> *ritual_list_make_QV4__Moth__BytecodeGenerator__I() {
  return new QList<QV4::Moth::BytecodeGenerator::I>();
}

//  void QList<QV4::Moth::BytecodeGenerator::I>::append(const
//      QV4::Moth::BytecodeGenerator::I &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QV4__Moth__BytecodeGenerator__I(
    QList<QV4::Moth::BytecodeGenerator::I> *self,
    const QV4::Moth::BytecodeGenerator::I *element) {
  self->append(*element);
}

//  qsizetype QList<QV4::Moth::BytecodeGenerator::I>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QV4__Moth__BytecodeGenerator__I(
    const QList<QV4::Moth::BytecodeGenerator::I> *self) {
  return self->size();
}

//  const QV4::Moth::BytecodeGenerator::I
//      &QList<QV4::Moth::BytecodeGenerator::I>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QV4::Moth::BytecodeGenerator::I *ritual_list_at_QV4__Moth__BytecodeGenerator__I(
    const QList<QV4::Moth::BytecodeGenerator::I> *self,
    long long index) {
  return new QV4::Moth::BytecodeGenerator::I(self->at(index));
}

//  QList<QV4::Moth::BytecodeGenerator::I>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QV4__Moth__BytecodeGenerator__I(
    QList<QV4::Moth::BytecodeGenerator::I> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QV4::Moth::BytecodeGenerator::I::~I()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth17BytecodeGenerator1ID1Ev(
    QV4::Moth::BytecodeGenerator::I *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Moth::BytecodeGenerator::I, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Moth_BytecodeGenerator_I() {
  return new QMetaType(QMetaType::fromType<QV4::Moth::BytecodeGenerator::I>());
}

//  the QMetaType of QList<QV4::Moth::BytecodeGenerator::I>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QV4__Moth__BytecodeGenerator__I() {
  return new QMetaType(QMetaType::fromType<QList<QV4::Moth::BytecodeGenerator::I>>());
}

//  the QMetaSequence of QList<QV4::Moth::BytecodeGenerator::I>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QV4__Moth__BytecodeGenerator__I() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QV4::Moth::BytecodeGenerator::I>>());
}
