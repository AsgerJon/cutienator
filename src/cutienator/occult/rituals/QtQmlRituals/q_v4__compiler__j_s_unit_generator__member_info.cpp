//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4compiler_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4compiler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Compiler::JSUnitGenerator::MemberInfo::~MemberInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV48Compiler15JSUnitGenerator10MemberInfoD1Ev(
    QV4::Compiler::JSUnitGenerator::MemberInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  QV4::Compiler::JSUnitGenerator::MemberInfo::MemberInfo()
extern "C" Q_DECL_EXPORT
QV4::Compiler::JSUnitGenerator::MemberInfo *ritual_ZN3QV48Compiler15JSUnitGenerator10MemberInfoC1Ev() {
  return new QV4::Compiler::JSUnitGenerator::MemberInfo();
}

//  QV4::Compiler::JSUnitGenerator::MemberInfo::MemberInfo(const
//      QV4::Compiler::JSUnitGenerator::MemberInfo &other)
extern "C" Q_DECL_EXPORT
QV4::Compiler::JSUnitGenerator::MemberInfo *ritual_ZN3QV48Compiler15JSUnitGenerator10MemberInfoC1ERKS2_(
    const QV4::Compiler::JSUnitGenerator::MemberInfo *other) {
  return new QV4::Compiler::JSUnitGenerator::MemberInfo(*other);
}

//  reads the data member QString
//      QV4::Compiler::JSUnitGenerator::MemberInfo::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_3QV48Compiler15JSUnitGenerator10MemberInfo4name(
    QV4::Compiler::JSUnitGenerator::MemberInfo *self) {
  return new QString(self->name);
}

//  writes the data member QString
//      QV4::Compiler::JSUnitGenerator::MemberInfo::name
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler15JSUnitGenerator10MemberInfo4name(
    QV4::Compiler::JSUnitGenerator::MemberInfo *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member bool
//      QV4::Compiler::JSUnitGenerator::MemberInfo::isAccessor
extern "C" Q_DECL_EXPORT
bool ritual_get_3QV48Compiler15JSUnitGenerator10MemberInfo10isAccessor(
    QV4::Compiler::JSUnitGenerator::MemberInfo *self) {
  return self->isAccessor;
}

//  writes the data member bool
//      QV4::Compiler::JSUnitGenerator::MemberInfo::isAccessor
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler15JSUnitGenerator10MemberInfo10isAccessor(
    QV4::Compiler::JSUnitGenerator::MemberInfo *self,
    bool value) {
  self->isAccessor = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Compiler::JSUnitGenerator::MemberInfo, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Compiler_JSUnitGenerator_MemberInfo() {
  return new QMetaType(QMetaType::fromType<QV4::Compiler::JSUnitGenerator::MemberInfo>());
}
