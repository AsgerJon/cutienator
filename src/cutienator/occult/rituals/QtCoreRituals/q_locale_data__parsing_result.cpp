//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qlocale_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qlocale_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QLocaleData::ParsingResult::~ParsingResult()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QLocaleData13ParsingResultD1Ev(
    QLocaleData::ParsingResult *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QLocaleData::ParsingResult::ParsingResult()
extern "C" Q_DECL_EXPORT
QLocaleData::ParsingResult *ritual_ZN11QLocaleData13ParsingResultC1Ev() {
  return new QLocaleData::ParsingResult();
}

//  QLocaleData::ParsingResult::ParsingResult(const
//      QLocaleData::ParsingResult &other)
extern "C" Q_DECL_EXPORT
QLocaleData::ParsingResult *ritual_ZN11QLocaleData13ParsingResultC1ERKS0_(
    const QLocaleData::ParsingResult *other) {
  return new QLocaleData::ParsingResult(*other);
}

//  reads the data member State QLocaleData::ParsingResult::state
extern "C" Q_DECL_EXPORT
QLocaleData::ParsingResult::State ritual_get_11QLocaleData13ParsingResult5state(
    QLocaleData::ParsingResult *self) {
  return self->state;
}

//  writes the data member State QLocaleData::ParsingResult::state
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData13ParsingResult5state(
    QLocaleData::ParsingResult *self,
    QLocaleData::ParsingResult::State value) {
  self->state = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QLocaleData::ParsingResult, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLocaleData_ParsingResult() {
  return new QMetaType(QMetaType::fromType<QLocaleData::ParsingResult>());
}
