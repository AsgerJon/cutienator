//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qunicodetables_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qunicodetables_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QUnicodeTables::CaseConversion::~CaseConversion()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QUnicodeTables14CaseConversionD1Ev(
    QUnicodeTables::CaseConversion *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QUnicodeTables::CaseConversion::CaseConversion()
extern "C" Q_DECL_EXPORT
QUnicodeTables::CaseConversion *ritual_ZN14QUnicodeTables14CaseConversionC1Ev() {
  return new QUnicodeTables::CaseConversion();
}

//  QUnicodeTables::CaseConversion::CaseConversion(const
//      QUnicodeTables::CaseConversion &other)
extern "C" Q_DECL_EXPORT
QUnicodeTables::CaseConversion *ritual_ZN14QUnicodeTables14CaseConversionC1ERKS0_(
    const QUnicodeTables::CaseConversion *other) {
  return new QUnicodeTables::CaseConversion(*other);
}

//  reads the data member ushort QUnicodeTables::CaseConversion::special
extern "C" Q_DECL_EXPORT
ushort ritual_get_14QUnicodeTables14CaseConversion7special(
    QUnicodeTables::CaseConversion *self) {
  return self->special;
}

//  writes the data member ushort QUnicodeTables::CaseConversion::special
extern "C" Q_DECL_EXPORT
void ritual_set_14QUnicodeTables14CaseConversion7special(
    QUnicodeTables::CaseConversion *self,
    ushort value) {
  self->special = value;
}

//  reads the data member short QUnicodeTables::CaseConversion::diff
extern "C" Q_DECL_EXPORT
short ritual_get_14QUnicodeTables14CaseConversion4diff(
    QUnicodeTables::CaseConversion *self) {
  return self->diff;
}

//  writes the data member short QUnicodeTables::CaseConversion::diff
extern "C" Q_DECL_EXPORT
void ritual_set_14QUnicodeTables14CaseConversion4diff(
    QUnicodeTables::CaseConversion *self,
    short value) {
  self->diff = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QUnicodeTables::CaseConversion, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QUnicodeTables_CaseConversion() {
  return new QMetaType(QMetaType::fromType<QUnicodeTables::CaseConversion>());
}
