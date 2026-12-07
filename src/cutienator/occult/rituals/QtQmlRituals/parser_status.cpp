//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlobjectcreator_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlobjectcreator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  ParserStatus::~ParserStatus()
extern "C" Q_DECL_EXPORT
void ritual_ZN12ParserStatusD1Ev(ParserStatus *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  ParserStatus::ParserStatus()
extern "C" Q_DECL_EXPORT
ParserStatus *ritual_ZN12ParserStatusC1Ev() {
  return new ParserStatus();
}

//  ParserStatus::ParserStatus(const ParserStatus &other)
extern "C" Q_DECL_EXPORT
ParserStatus *ritual_ZN12ParserStatusC1ERKS_(const ParserStatus *other) {
  return new ParserStatus(*other);
}

//  reads the data member size_t ParserStatus::objectIndex
extern "C" Q_DECL_EXPORT
size_t ritual_get_12ParserStatus11objectIndex(ParserStatus *self) {
  return self->objectIndex;
}

//  writes the data member size_t ParserStatus::objectIndex
extern "C" Q_DECL_EXPORT
void ritual_set_12ParserStatus11objectIndex(
    ParserStatus *self,
    size_t value) {
  self->objectIndex = value;
}

//  reads the data member int ParserStatus::parserStatusCast
extern "C" Q_DECL_EXPORT
int ritual_get_12ParserStatus16parserStatusCast(ParserStatus *self) {
  return self->parserStatusCast;
}

//  writes the data member int ParserStatus::parserStatusCast
extern "C" Q_DECL_EXPORT
void ritual_set_12ParserStatus16parserStatusCast(
    ParserStatus *self,
    int value) {
  self->parserStatusCast = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of ParserStatus, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_ParserStatus() {
  return new QMetaType(QMetaType::fromType<ParserStatus>());
}
