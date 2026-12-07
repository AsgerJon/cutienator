//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qdatetimeparser_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(datetimeparser)
#if QT_CONFIG(datetimeparser)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qdatetimeparser_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QDateTimeParser::ParsedSection::ParsedSection(State ok, int val, int
//      read, int zs)
extern "C" Q_DECL_EXPORT
QDateTimeParser::ParsedSection *ritual_ZN15QDateTimeParser13ParsedSectionC1ENS_5StateEiii(
    QDateTimeParser::State ok,
    int val,
    int read,
    int zs) {
  return new QDateTimeParser::ParsedSection(ok, val, read, zs);
}

//  reads the data member int QDateTimeParser::ParsedSection::value
extern "C" Q_DECL_EXPORT
int ritual_get_15QDateTimeParser13ParsedSection5value(
    QDateTimeParser::ParsedSection *self) {
  return self->value;
}

//  writes the data member int QDateTimeParser::ParsedSection::value
extern "C" Q_DECL_EXPORT
void ritual_set_15QDateTimeParser13ParsedSection5value(
    QDateTimeParser::ParsedSection *self,
    int value) {
  self->value = value;
}

//  reads the data member int QDateTimeParser::ParsedSection::used
extern "C" Q_DECL_EXPORT
int ritual_get_15QDateTimeParser13ParsedSection4used(
    QDateTimeParser::ParsedSection *self) {
  return self->used;
}

//  writes the data member int QDateTimeParser::ParsedSection::used
extern "C" Q_DECL_EXPORT
void ritual_set_15QDateTimeParser13ParsedSection4used(
    QDateTimeParser::ParsedSection *self,
    int value) {
  self->used = value;
}

//  reads the data member int QDateTimeParser::ParsedSection::zeroes
extern "C" Q_DECL_EXPORT
int ritual_get_15QDateTimeParser13ParsedSection6zeroes(
    QDateTimeParser::ParsedSection *self) {
  return self->zeroes;
}

//  writes the data member int QDateTimeParser::ParsedSection::zeroes
extern "C" Q_DECL_EXPORT
void ritual_set_15QDateTimeParser13ParsedSection6zeroes(
    QDateTimeParser::ParsedSection *self,
    int value) {
  self->zeroes = value;
}

//  reads the data member State QDateTimeParser::ParsedSection::state
extern "C" Q_DECL_EXPORT
QDateTimeParser::State ritual_get_15QDateTimeParser13ParsedSection5state(
    QDateTimeParser::ParsedSection *self) {
  return self->state;
}

//  writes the data member State QDateTimeParser::ParsedSection::state
extern "C" Q_DECL_EXPORT
void ritual_set_15QDateTimeParser13ParsedSection5state(
    QDateTimeParser::ParsedSection *self,
    QDateTimeParser::State value) {
  self->state = value;
}

#endif  // QT_CONFIG(datetimeparser)
#endif  // QT_CONFIG(datetimeparser)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(datetimeparser)
#if QT_CONFIG(datetimeparser)

//  QDateTimeParser::ParsedSection::~ParsedSection()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QDateTimeParser13ParsedSectionD1Ev(
    QDateTimeParser::ParsedSection *self) {
  delete self;
}

#endif  // QT_CONFIG(datetimeparser)
#endif  // QT_CONFIG(datetimeparser)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(datetimeparser)
#if QT_CONFIG(datetimeparser)

//  the QMetaType of QDateTimeParser::ParsedSection, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDateTimeParser_ParsedSection() {
  return new QMetaType(QMetaType::fromType<QDateTimeParser::ParsedSection>());
}

#endif  // QT_CONFIG(datetimeparser)
#endif  // QT_CONFIG(datetimeparser)
