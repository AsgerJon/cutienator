//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4bytecodegenerator_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4bytecodegenerator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Moth::BytecodeGenerator::Jump::Jump(BytecodeGenerator *generator,
//      int instruction)
extern "C" Q_DECL_EXPORT
QV4::Moth::BytecodeGenerator::Jump *ritual_ZN3QV44Moth17BytecodeGenerator4JumpC1EPS1_i(
    QV4::Moth::BytecodeGenerator *generator,
    int instruction) {
  return new QV4::Moth::BytecodeGenerator::Jump(generator, instruction);
}

//  QV4::Moth::BytecodeGenerator::Jump::~Jump()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth17BytecodeGenerator4JumpD1Ev(
    QV4::Moth::BytecodeGenerator::Jump *self) {
  delete self;
}

//  QV4::Moth::BytecodeGenerator::Jump::Jump(Jump &&j)
extern "C" Q_DECL_EXPORT
QV4::Moth::BytecodeGenerator::Jump *ritual_ZN3QV44Moth17BytecodeGenerator4JumpC1EOS2_(
    QV4::Moth::BytecodeGenerator::Jump *j) {
  return new QV4::Moth::BytecodeGenerator::Jump(std::move(*j));
}

//  void QV4::Moth::BytecodeGenerator::Jump::link()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth17BytecodeGenerator4Jump4linkEv(
    QV4::Moth::BytecodeGenerator::Jump *self) {
  self->link();
}

//  void QV4::Moth::BytecodeGenerator::Jump::link(Label l)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth17BytecodeGenerator4Jump4linkENS1_5LabelE(
    QV4::Moth::BytecodeGenerator::Jump *self,
    const QV4::Moth::BytecodeGenerator::Label *l) {
  self->link(*l);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member BytecodeGenerator *
//      QV4::Moth::BytecodeGenerator::Jump::generator
extern "C" Q_DECL_EXPORT
QV4::Moth::BytecodeGenerator *ritual_get_3QV44Moth17BytecodeGenerator4Jump9generator(
    QV4::Moth::BytecodeGenerator::Jump *self) {
  return self->generator;
}

//  writes the data member BytecodeGenerator *
//      QV4::Moth::BytecodeGenerator::Jump::generator
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth17BytecodeGenerator4Jump9generator(
    QV4::Moth::BytecodeGenerator::Jump *self,
    QV4::Moth::BytecodeGenerator *value) {
  self->generator = value;
}

//  reads the data member int QV4::Moth::BytecodeGenerator::Jump::index
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth17BytecodeGenerator4Jump5index(
    QV4::Moth::BytecodeGenerator::Jump *self) {
  return self->index;
}

//  writes the data member int QV4::Moth::BytecodeGenerator::Jump::index
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth17BytecodeGenerator4Jump5index(
    QV4::Moth::BytecodeGenerator::Jump *self,
    int value) {
  self->index = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Moth::BytecodeGenerator::Jump, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Moth_BytecodeGenerator_Jump() {
  return new QMetaType(QMetaType::fromType<QV4::Moth::BytecodeGenerator::Jump>());
}
