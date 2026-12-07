//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qcalendarbackend_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qcalendarbackend_p.h>
#include <QtCore/private/qlocale_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QLocaleData::DataRange QCalendarLocale::monthName(QLocale::FormatType
//      type) const
extern "C" Q_DECL_EXPORT
QLocaleData::DataRange *ritual_ZNK15QCalendarLocale9monthNameEN7QLocale10FormatTypeE(
    const QCalendarLocale *self,
    QLocale::FormatType type) {
  return new QLocaleData::DataRange(self->monthName(type));
}

//  QLocaleData::DataRange
//      QCalendarLocale::standaloneMonthName(QLocale::FormatType type) const
extern "C" Q_DECL_EXPORT
QLocaleData::DataRange *ritual_ZNK15QCalendarLocale19standaloneMonthNameEN7QLocale10FormatTypeE(
    const QCalendarLocale *self,
    QLocale::FormatType type) {
  return new QLocaleData::DataRange(self->standaloneMonthName(type));
}

//  QCalendarLocale::~QCalendarLocale()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QCalendarLocaleD1Ev(QCalendarLocale *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QCalendarLocale::QCalendarLocale()
extern "C" Q_DECL_EXPORT
QCalendarLocale *ritual_ZN15QCalendarLocaleC1Ev() {
  return new QCalendarLocale();
}

//  QCalendarLocale::QCalendarLocale(const QCalendarLocale &other)
extern "C" Q_DECL_EXPORT
QCalendarLocale *ritual_ZN15QCalendarLocaleC1ERKS_(
    const QCalendarLocale *other) {
  return new QCalendarLocale(*other);
}

//  reads the data member quint16 QCalendarLocale::m_language_id
extern "C" Q_DECL_EXPORT
quint16 ritual_get_15QCalendarLocale13m_language_id(QCalendarLocale *self) {
  return self->m_language_id;
}

//  writes the data member quint16 QCalendarLocale::m_language_id
extern "C" Q_DECL_EXPORT
void ritual_set_15QCalendarLocale13m_language_id(
    QCalendarLocale *self,
    quint16 value) {
  self->m_language_id = value;
}

//  reads the data member quint16 QCalendarLocale::m_script_id
extern "C" Q_DECL_EXPORT
quint16 ritual_get_15QCalendarLocale11m_script_id(QCalendarLocale *self) {
  return self->m_script_id;
}

//  writes the data member quint16 QCalendarLocale::m_script_id
extern "C" Q_DECL_EXPORT
void ritual_set_15QCalendarLocale11m_script_id(
    QCalendarLocale *self,
    quint16 value) {
  self->m_script_id = value;
}

//  reads the data member quint16 QCalendarLocale::m_territory_id
extern "C" Q_DECL_EXPORT
quint16 ritual_get_15QCalendarLocale14m_territory_id(QCalendarLocale *self) {
  return self->m_territory_id;
}

//  writes the data member quint16 QCalendarLocale::m_territory_id
extern "C" Q_DECL_EXPORT
void ritual_set_15QCalendarLocale14m_territory_id(
    QCalendarLocale *self,
    quint16 value) {
  self->m_territory_id = value;
}

//  reads the data member quint16 QCalendarLocale::m_longMonthStandalone_idx
extern "C" Q_DECL_EXPORT
quint16 ritual_get_15QCalendarLocale25m_longMonthStandalone_idx(
    QCalendarLocale *self) {
  return self->m_longMonthStandalone_idx;
}

//  writes the data member quint16 QCalendarLocale::m_longMonthStandalone_idx
extern "C" Q_DECL_EXPORT
void ritual_set_15QCalendarLocale25m_longMonthStandalone_idx(
    QCalendarLocale *self,
    quint16 value) {
  self->m_longMonthStandalone_idx = value;
}

//  reads the data member quint16 QCalendarLocale::m_longMonth_idx
extern "C" Q_DECL_EXPORT
quint16 ritual_get_15QCalendarLocale15m_longMonth_idx(
    QCalendarLocale *self) {
  return self->m_longMonth_idx;
}

//  writes the data member quint16 QCalendarLocale::m_longMonth_idx
extern "C" Q_DECL_EXPORT
void ritual_set_15QCalendarLocale15m_longMonth_idx(
    QCalendarLocale *self,
    quint16 value) {
  self->m_longMonth_idx = value;
}

//  reads the data member quint16 QCalendarLocale::m_shortMonthStandalone_idx
extern "C" Q_DECL_EXPORT
quint16 ritual_get_15QCalendarLocale26m_shortMonthStandalone_idx(
    QCalendarLocale *self) {
  return self->m_shortMonthStandalone_idx;
}

//  writes the data member quint16
//      QCalendarLocale::m_shortMonthStandalone_idx
extern "C" Q_DECL_EXPORT
void ritual_set_15QCalendarLocale26m_shortMonthStandalone_idx(
    QCalendarLocale *self,
    quint16 value) {
  self->m_shortMonthStandalone_idx = value;
}

//  reads the data member quint16 QCalendarLocale::m_shortMonth_idx
extern "C" Q_DECL_EXPORT
quint16 ritual_get_15QCalendarLocale16m_shortMonth_idx(
    QCalendarLocale *self) {
  return self->m_shortMonth_idx;
}

//  writes the data member quint16 QCalendarLocale::m_shortMonth_idx
extern "C" Q_DECL_EXPORT
void ritual_set_15QCalendarLocale16m_shortMonth_idx(
    QCalendarLocale *self,
    quint16 value) {
  self->m_shortMonth_idx = value;
}

//  reads the data member quint16
//      QCalendarLocale::m_narrowMonthStandalone_idx
extern "C" Q_DECL_EXPORT
quint16 ritual_get_15QCalendarLocale27m_narrowMonthStandalone_idx(
    QCalendarLocale *self) {
  return self->m_narrowMonthStandalone_idx;
}

//  writes the data member quint16
//      QCalendarLocale::m_narrowMonthStandalone_idx
extern "C" Q_DECL_EXPORT
void ritual_set_15QCalendarLocale27m_narrowMonthStandalone_idx(
    QCalendarLocale *self,
    quint16 value) {
  self->m_narrowMonthStandalone_idx = value;
}

//  reads the data member quint16 QCalendarLocale::m_narrowMonth_idx
extern "C" Q_DECL_EXPORT
quint16 ritual_get_15QCalendarLocale17m_narrowMonth_idx(
    QCalendarLocale *self) {
  return self->m_narrowMonth_idx;
}

//  writes the data member quint16 QCalendarLocale::m_narrowMonth_idx
extern "C" Q_DECL_EXPORT
void ritual_set_15QCalendarLocale17m_narrowMonth_idx(
    QCalendarLocale *self,
    quint16 value) {
  self->m_narrowMonth_idx = value;
}

//  reads the data member quint16 QCalendarLocale::m_longMonthStandalone_size
extern "C" Q_DECL_EXPORT
quint16 ritual_get_15QCalendarLocale26m_longMonthStandalone_size(
    QCalendarLocale *self) {
  return self->m_longMonthStandalone_size;
}

//  writes the data member quint16
//      QCalendarLocale::m_longMonthStandalone_size
extern "C" Q_DECL_EXPORT
void ritual_set_15QCalendarLocale26m_longMonthStandalone_size(
    QCalendarLocale *self,
    quint16 value) {
  self->m_longMonthStandalone_size = value;
}

//  reads the data member quint16 QCalendarLocale::m_longMonth_size
extern "C" Q_DECL_EXPORT
quint16 ritual_get_15QCalendarLocale16m_longMonth_size(
    QCalendarLocale *self) {
  return self->m_longMonth_size;
}

//  writes the data member quint16 QCalendarLocale::m_longMonth_size
extern "C" Q_DECL_EXPORT
void ritual_set_15QCalendarLocale16m_longMonth_size(
    QCalendarLocale *self,
    quint16 value) {
  self->m_longMonth_size = value;
}

//  reads the data member quint8 QCalendarLocale::m_shortMonthStandalone_size
extern "C" Q_DECL_EXPORT
quint8 ritual_get_15QCalendarLocale27m_shortMonthStandalone_size(
    QCalendarLocale *self) {
  return self->m_shortMonthStandalone_size;
}

//  writes the data member quint8
//      QCalendarLocale::m_shortMonthStandalone_size
extern "C" Q_DECL_EXPORT
void ritual_set_15QCalendarLocale27m_shortMonthStandalone_size(
    QCalendarLocale *self,
    quint8 value) {
  self->m_shortMonthStandalone_size = value;
}

//  reads the data member quint8 QCalendarLocale::m_shortMonth_size
extern "C" Q_DECL_EXPORT
quint8 ritual_get_15QCalendarLocale17m_shortMonth_size(
    QCalendarLocale *self) {
  return self->m_shortMonth_size;
}

//  writes the data member quint8 QCalendarLocale::m_shortMonth_size
extern "C" Q_DECL_EXPORT
void ritual_set_15QCalendarLocale17m_shortMonth_size(
    QCalendarLocale *self,
    quint8 value) {
  self->m_shortMonth_size = value;
}

//  reads the data member quint8
//      QCalendarLocale::m_narrowMonthStandalone_size
extern "C" Q_DECL_EXPORT
quint8 ritual_get_15QCalendarLocale28m_narrowMonthStandalone_size(
    QCalendarLocale *self) {
  return self->m_narrowMonthStandalone_size;
}

//  writes the data member quint8
//      QCalendarLocale::m_narrowMonthStandalone_size
extern "C" Q_DECL_EXPORT
void ritual_set_15QCalendarLocale28m_narrowMonthStandalone_size(
    QCalendarLocale *self,
    quint8 value) {
  self->m_narrowMonthStandalone_size = value;
}

//  reads the data member quint8 QCalendarLocale::m_narrowMonth_size
extern "C" Q_DECL_EXPORT
quint8 ritual_get_15QCalendarLocale18m_narrowMonth_size(
    QCalendarLocale *self) {
  return self->m_narrowMonth_size;
}

//  writes the data member quint8 QCalendarLocale::m_narrowMonth_size
extern "C" Q_DECL_EXPORT
void ritual_set_15QCalendarLocale18m_narrowMonth_size(
    QCalendarLocale *self,
    quint8 value) {
  self->m_narrowMonth_size = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCalendarLocale, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCalendarLocale() {
  return new QMetaType(QMetaType::fromType<QCalendarLocale>());
}
