//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qtparseqttemporalformat_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if QT_CONFIG(datestring)
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/6.12.0/QtCore/private/qtparseqttemporalformat_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QtParseQtTemporalFormat::ParsedDateTimeFormat::~ParsedDateTimeFormat()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QtParseQtTemporalFormat20ParsedDateTimeFormatD1Ev(
    QtParseQtTemporalFormat::ParsedDateTimeFormat *self) {
  delete self;
}

#endif  // QT_CONFIG(datestring)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(datestring)
#include <QtCore/6.12.0/QtCore/private/qttemporalpattern_p.h>
#include <QtCore/qlist.h>

//  QtParseQtTemporalFormat::ParsedDateTimeFormat::ParsedDateTimeFormat()
extern "C" Q_DECL_EXPORT
QtParseQtTemporalFormat::ParsedDateTimeFormat *ritual_ZN23QtParseQtTemporalFormat20ParsedDateTimeFormatC1Ev() {
  return new QtParseQtTemporalFormat::ParsedDateTimeFormat();
}

//  QtParseQtTemporalFormat::ParsedDateTimeFormat::ParsedDateTimeFormat(const
//      QtParseQtTemporalFormat::ParsedDateTimeFormat &other)
extern "C" Q_DECL_EXPORT
QtParseQtTemporalFormat::ParsedDateTimeFormat *ritual_ZN23QtParseQtTemporalFormat20ParsedDateTimeFormatC1ERKS0_(
    const QtParseQtTemporalFormat::ParsedDateTimeFormat *other) {
  return new QtParseQtTemporalFormat::ParsedDateTimeFormat(*other);
}

//  reads the data member QList<QtTemporalPattern::TemporalField>
//      QtParseQtTemporalFormat::ParsedDateTimeFormat::fields
extern "C" Q_DECL_EXPORT
QList<QtTemporalPattern::TemporalField> *ritual_get_23QtParseQtTemporalFormat20ParsedDateTimeFormat6fields(
    QtParseQtTemporalFormat::ParsedDateTimeFormat *self) {
  return &self->fields;
}

//  writes the data member QList<QtTemporalPattern::TemporalField>
//      QtParseQtTemporalFormat::ParsedDateTimeFormat::fields
extern "C" Q_DECL_EXPORT
void ritual_set_23QtParseQtTemporalFormat20ParsedDateTimeFormat6fields(
    QtParseQtTemporalFormat::ParsedDateTimeFormat *self,
    const QList<QtTemporalPattern::TemporalField> *value) {
  self->fields = *value;
}

#endif  // QT_CONFIG(datestring)
