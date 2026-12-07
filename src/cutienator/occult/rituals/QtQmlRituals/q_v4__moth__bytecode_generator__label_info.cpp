//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4bytecodegenerator_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4bytecodegenerator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Moth::BytecodeGenerator::LabelInfo::LabelInfo()
extern "C" Q_DECL_EXPORT
QV4::Moth::BytecodeGenerator::LabelInfo *ritual_ZN3QV44Moth17BytecodeGenerator9LabelInfoC1Ev() {
  return new QV4::Moth::BytecodeGenerator::LabelInfo();
}

//  reads the data member int
//      QV4::Moth::BytecodeGenerator::LabelInfo::labelIndex
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth17BytecodeGenerator9LabelInfo10labelIndex(
    QV4::Moth::BytecodeGenerator::LabelInfo *self) {
  return self->labelIndex;
}

//  writes the data member int
//      QV4::Moth::BytecodeGenerator::LabelInfo::labelIndex
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth17BytecodeGenerator9LabelInfo10labelIndex(
    QV4::Moth::BytecodeGenerator::LabelInfo *self,
    int value) {
  self->labelIndex = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QV4::Moth::BytecodeGenerator::LabelInfo::~LabelInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth17BytecodeGenerator9LabelInfoD1Ev(
    QV4::Moth::BytecodeGenerator::LabelInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Moth::BytecodeGenerator::LabelInfo, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Moth_BytecodeGenerator_LabelInfo() {
  return new QMetaType(QMetaType::fromType<QV4::Moth::BytecodeGenerator::LabelInfo>());
}
