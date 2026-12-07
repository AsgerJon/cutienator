//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4bytecodegenerator_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4bytecodegenerator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Moth::BytecodeGenerator::Label::Label()
extern "C" Q_DECL_EXPORT
QV4::Moth::BytecodeGenerator::Label *ritual_ZN3QV44Moth17BytecodeGenerator5LabelC1Ev() {
  return new QV4::Moth::BytecodeGenerator::Label();
}

//  QV4::Moth::BytecodeGenerator::Label::Label(BytecodeGenerator *generator,
//      LinkMode mode)
extern "C" Q_DECL_EXPORT
QV4::Moth::BytecodeGenerator::Label *ritual_ZN3QV44Moth17BytecodeGenerator5LabelC1EPS1_NS2_8LinkModeE(
    QV4::Moth::BytecodeGenerator *generator,
    QV4::Moth::BytecodeGenerator::Label::LinkMode mode) {
  return new QV4::Moth::BytecodeGenerator::Label(generator, mode);
}

//  void QV4::Moth::BytecodeGenerator::Label::link() const
extern "C" Q_DECL_EXPORT
void ritual_ZNK3QV44Moth17BytecodeGenerator5Label4linkEv(
    const QV4::Moth::BytecodeGenerator::Label *self) {
  self->link();
}

//  bool QV4::Moth::BytecodeGenerator::Label::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV44Moth17BytecodeGenerator5Label7isValidEv(
    const QV4::Moth::BytecodeGenerator::Label *self) {
  return self->isValid();
}

//  QV4::Moth::BytecodeGenerator::Label::~Label()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth17BytecodeGenerator5LabelD1Ev(
    QV4::Moth::BytecodeGenerator::Label *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Moth::BytecodeGenerator::Label::Label(const
//      QV4::Moth::BytecodeGenerator::Label &other)
extern "C" Q_DECL_EXPORT
QV4::Moth::BytecodeGenerator::Label *ritual_ZN3QV44Moth17BytecodeGenerator5LabelC1ERKS2_(
    const QV4::Moth::BytecodeGenerator::Label *other) {
  return new QV4::Moth::BytecodeGenerator::Label(*other);
}

//  reads the data member BytecodeGenerator *
//      QV4::Moth::BytecodeGenerator::Label::generator
extern "C" Q_DECL_EXPORT
QV4::Moth::BytecodeGenerator *ritual_get_3QV44Moth17BytecodeGenerator5Label9generator(
    QV4::Moth::BytecodeGenerator::Label *self) {
  return self->generator;
}

//  writes the data member BytecodeGenerator *
//      QV4::Moth::BytecodeGenerator::Label::generator
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth17BytecodeGenerator5Label9generator(
    QV4::Moth::BytecodeGenerator::Label *self,
    QV4::Moth::BytecodeGenerator *value) {
  self->generator = value;
}

//  reads the data member int QV4::Moth::BytecodeGenerator::Label::index
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth17BytecodeGenerator5Label5index(
    QV4::Moth::BytecodeGenerator::Label *self) {
  return self->index;
}

//  writes the data member int QV4::Moth::BytecodeGenerator::Label::index
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth17BytecodeGenerator5Label5index(
    QV4::Moth::BytecodeGenerator::Label *self,
    int value) {
  self->index = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Moth::BytecodeGenerator::Label, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Moth_BytecodeGenerator_Label() {
  return new QMetaType(QMetaType::fromType<QV4::Moth::BytecodeGenerator::Label>());
}
