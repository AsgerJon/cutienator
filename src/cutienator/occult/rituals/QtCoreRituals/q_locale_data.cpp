//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qlocale_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qlocale_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearrayview.h>
#include <QtCore/qstringview.h>
#include <QtCore/qstring.h>
#include <QtCore/QByteArrayView>

//  float QLocaleData::convertDoubleToFloat(double d, bool *ok)
extern "C" Q_DECL_EXPORT
float ritual_ZN11QLocaleData20convertDoubleToFloatEdPb(double d, bool *ok) {
  return QLocaleData::convertDoubleToFloat(d, ok);
}

//  QSimpleParsedNumber<qint64>
//      QLocaleData::bytearrayToLongLong(QByteArrayView num, int base)
extern "C" Q_DECL_EXPORT
QSimpleParsedNumber<qint64> *ritual_ZN11QLocaleData19bytearrayToLongLongE14QByteArrayViewi(
    const QByteArrayView *num,
    int base) {
  return new QSimpleParsedNumber<qint64>(
      QLocaleData::bytearrayToLongLong(
          *num,
          base));
}

//  ParsingResult QLocaleData::validateChars(QStringView str, NumberMode
//      numMode, int decDigits, QLocale::NumberOptions number_options) const
extern "C" Q_DECL_EXPORT
QLocaleData::ParsingResult *ritual_ZNK11QLocaleData13validateCharsE11QStringViewNS_10NumberModeEi6QFlagsIN7QLocale12NumberOptionEE(
    const QLocaleData *self,
    const QString *str,
    QLocaleData::NumberMode numMode,
    int decDigits,
    int number_options) {
  return new QLocaleData::ParsingResult(
      self->validateChars(
          QStringView(*str),
          numMode,
          decDigits,
          QFlags<QLocale::NumberOption>::fromInt(number_options)));
}

//  QLocaleId QLocaleData::id() const
extern "C" Q_DECL_EXPORT
QLocaleId *ritual_ZNK11QLocaleData2idEv(const QLocaleData *self) {
  return new QLocaleId(self->id());
}

//  GroupSizes QLocaleData::groupSizes() const
extern "C" Q_DECL_EXPORT
QLocaleData::GroupSizes *ritual_ZNK11QLocaleData10groupSizesEv(
    const QLocaleData *self) {
  return new QLocaleData::GroupSizes(self->groupSizes());
}

//  DataRange QLocaleData::startListPattern() const
extern "C" Q_DECL_EXPORT
QLocaleData::DataRange *ritual_ZNK11QLocaleData16startListPatternEv(
    const QLocaleData *self) {
  return new QLocaleData::DataRange(self->startListPattern());
}

//  DataRange QLocaleData::midListPattern() const
extern "C" Q_DECL_EXPORT
QLocaleData::DataRange *ritual_ZNK11QLocaleData14midListPatternEv(
    const QLocaleData *self) {
  return new QLocaleData::DataRange(self->midListPattern());
}

//  DataRange QLocaleData::endListPattern() const
extern "C" Q_DECL_EXPORT
QLocaleData::DataRange *ritual_ZNK11QLocaleData14endListPatternEv(
    const QLocaleData *self) {
  return new QLocaleData::DataRange(self->endListPattern());
}

//  DataRange QLocaleData::pairListPattern() const
extern "C" Q_DECL_EXPORT
QLocaleData::DataRange *ritual_ZNK11QLocaleData15pairListPatternEv(
    const QLocaleData *self) {
  return new QLocaleData::DataRange(self->pairListPattern());
}

//  DataRange QLocaleData::listDelimit() const
extern "C" Q_DECL_EXPORT
QLocaleData::DataRange *ritual_ZNK11QLocaleData11listDelimitEv(
    const QLocaleData *self) {
  return new QLocaleData::DataRange(self->listDelimit());
}

//  DataRange QLocaleData::decimalSeparator() const
extern "C" Q_DECL_EXPORT
QLocaleData::DataRange *ritual_ZNK11QLocaleData16decimalSeparatorEv(
    const QLocaleData *self) {
  return new QLocaleData::DataRange(self->decimalSeparator());
}

//  DataRange QLocaleData::groupDelim() const
extern "C" Q_DECL_EXPORT
QLocaleData::DataRange *ritual_ZNK11QLocaleData10groupDelimEv(
    const QLocaleData *self) {
  return new QLocaleData::DataRange(self->groupDelim());
}

//  DataRange QLocaleData::percent() const
extern "C" Q_DECL_EXPORT
QLocaleData::DataRange *ritual_ZNK11QLocaleData7percentEv(
    const QLocaleData *self) {
  return new QLocaleData::DataRange(self->percent());
}

//  DataRange QLocaleData::zero() const
extern "C" Q_DECL_EXPORT
QLocaleData::DataRange *ritual_ZNK11QLocaleData4zeroEv(
    const QLocaleData *self) {
  return new QLocaleData::DataRange(self->zero());
}

//  DataRange QLocaleData::minus() const
extern "C" Q_DECL_EXPORT
QLocaleData::DataRange *ritual_ZNK11QLocaleData5minusEv(
    const QLocaleData *self) {
  return new QLocaleData::DataRange(self->minus());
}

//  DataRange QLocaleData::plus() const
extern "C" Q_DECL_EXPORT
QLocaleData::DataRange *ritual_ZNK11QLocaleData4plusEv(
    const QLocaleData *self) {
  return new QLocaleData::DataRange(self->plus());
}

//  DataRange QLocaleData::exponential() const
extern "C" Q_DECL_EXPORT
QLocaleData::DataRange *ritual_ZNK11QLocaleData11exponentialEv(
    const QLocaleData *self) {
  return new QLocaleData::DataRange(self->exponential());
}

//  DataRange QLocaleData::quoteStart() const
extern "C" Q_DECL_EXPORT
QLocaleData::DataRange *ritual_ZNK11QLocaleData10quoteStartEv(
    const QLocaleData *self) {
  return new QLocaleData::DataRange(self->quoteStart());
}

//  DataRange QLocaleData::quoteEnd() const
extern "C" Q_DECL_EXPORT
QLocaleData::DataRange *ritual_ZNK11QLocaleData8quoteEndEv(
    const QLocaleData *self) {
  return new QLocaleData::DataRange(self->quoteEnd());
}

//  DataRange QLocaleData::quoteStartAlternate() const
extern "C" Q_DECL_EXPORT
QLocaleData::DataRange *ritual_ZNK11QLocaleData19quoteStartAlternateEv(
    const QLocaleData *self) {
  return new QLocaleData::DataRange(self->quoteStartAlternate());
}

//  DataRange QLocaleData::quoteEndAlternate() const
extern "C" Q_DECL_EXPORT
QLocaleData::DataRange *ritual_ZNK11QLocaleData17quoteEndAlternateEv(
    const QLocaleData *self) {
  return new QLocaleData::DataRange(self->quoteEndAlternate());
}

//  DataRange QLocaleData::longDateFormat() const
extern "C" Q_DECL_EXPORT
QLocaleData::DataRange *ritual_ZNK11QLocaleData14longDateFormatEv(
    const QLocaleData *self) {
  return new QLocaleData::DataRange(self->longDateFormat());
}

//  DataRange QLocaleData::shortDateFormat() const
extern "C" Q_DECL_EXPORT
QLocaleData::DataRange *ritual_ZNK11QLocaleData15shortDateFormatEv(
    const QLocaleData *self) {
  return new QLocaleData::DataRange(self->shortDateFormat());
}

//  DataRange QLocaleData::longTimeFormat() const
extern "C" Q_DECL_EXPORT
QLocaleData::DataRange *ritual_ZNK11QLocaleData14longTimeFormatEv(
    const QLocaleData *self) {
  return new QLocaleData::DataRange(self->longTimeFormat());
}

//  DataRange QLocaleData::shortTimeFormat() const
extern "C" Q_DECL_EXPORT
QLocaleData::DataRange *ritual_ZNK11QLocaleData15shortTimeFormatEv(
    const QLocaleData *self) {
  return new QLocaleData::DataRange(self->shortTimeFormat());
}

//  DataRange QLocaleData::longDayNamesStandalone() const
extern "C" Q_DECL_EXPORT
QLocaleData::DataRange *ritual_ZNK11QLocaleData22longDayNamesStandaloneEv(
    const QLocaleData *self) {
  return new QLocaleData::DataRange(self->longDayNamesStandalone());
}

//  DataRange QLocaleData::longDayNames() const
extern "C" Q_DECL_EXPORT
QLocaleData::DataRange *ritual_ZNK11QLocaleData12longDayNamesEv(
    const QLocaleData *self) {
  return new QLocaleData::DataRange(self->longDayNames());
}

//  DataRange QLocaleData::shortDayNamesStandalone() const
extern "C" Q_DECL_EXPORT
QLocaleData::DataRange *ritual_ZNK11QLocaleData23shortDayNamesStandaloneEv(
    const QLocaleData *self) {
  return new QLocaleData::DataRange(self->shortDayNamesStandalone());
}

//  DataRange QLocaleData::shortDayNames() const
extern "C" Q_DECL_EXPORT
QLocaleData::DataRange *ritual_ZNK11QLocaleData13shortDayNamesEv(
    const QLocaleData *self) {
  return new QLocaleData::DataRange(self->shortDayNames());
}

//  DataRange QLocaleData::narrowDayNamesStandalone() const
extern "C" Q_DECL_EXPORT
QLocaleData::DataRange *ritual_ZNK11QLocaleData24narrowDayNamesStandaloneEv(
    const QLocaleData *self) {
  return new QLocaleData::DataRange(self->narrowDayNamesStandalone());
}

//  DataRange QLocaleData::narrowDayNames() const
extern "C" Q_DECL_EXPORT
QLocaleData::DataRange *ritual_ZNK11QLocaleData14narrowDayNamesEv(
    const QLocaleData *self) {
  return new QLocaleData::DataRange(self->narrowDayNames());
}

//  DataRange QLocaleData::anteMeridiem() const
extern "C" Q_DECL_EXPORT
QLocaleData::DataRange *ritual_ZNK11QLocaleData12anteMeridiemEv(
    const QLocaleData *self) {
  return new QLocaleData::DataRange(self->anteMeridiem());
}

//  DataRange QLocaleData::postMeridiem() const
extern "C" Q_DECL_EXPORT
QLocaleData::DataRange *ritual_ZNK11QLocaleData12postMeridiemEv(
    const QLocaleData *self) {
  return new QLocaleData::DataRange(self->postMeridiem());
}

//  DataRange QLocaleData::byteCount() const
extern "C" Q_DECL_EXPORT
QLocaleData::DataRange *ritual_ZNK11QLocaleData9byteCountEv(
    const QLocaleData *self) {
  return new QLocaleData::DataRange(self->byteCount());
}

//  DataRange QLocaleData::byteAmountSI() const
extern "C" Q_DECL_EXPORT
QLocaleData::DataRange *ritual_ZNK11QLocaleData12byteAmountSIEv(
    const QLocaleData *self) {
  return new QLocaleData::DataRange(self->byteAmountSI());
}

//  DataRange QLocaleData::byteAmountIEC() const
extern "C" Q_DECL_EXPORT
QLocaleData::DataRange *ritual_ZNK11QLocaleData13byteAmountIECEv(
    const QLocaleData *self) {
  return new QLocaleData::DataRange(self->byteAmountIEC());
}

//  DataRange QLocaleData::currencySymbol() const
extern "C" Q_DECL_EXPORT
QLocaleData::DataRange *ritual_ZNK11QLocaleData14currencySymbolEv(
    const QLocaleData *self) {
  return new QLocaleData::DataRange(self->currencySymbol());
}

//  DataRange QLocaleData::currencyDisplayName() const
extern "C" Q_DECL_EXPORT
QLocaleData::DataRange *ritual_ZNK11QLocaleData19currencyDisplayNameEv(
    const QLocaleData *self) {
  return new QLocaleData::DataRange(self->currencyDisplayName());
}

//  DataRange QLocaleData::currencyFormat() const
extern "C" Q_DECL_EXPORT
QLocaleData::DataRange *ritual_ZNK11QLocaleData14currencyFormatEv(
    const QLocaleData *self) {
  return new QLocaleData::DataRange(self->currencyFormat());
}

//  DataRange QLocaleData::currencyFormatNegative() const
extern "C" Q_DECL_EXPORT
QLocaleData::DataRange *ritual_ZNK11QLocaleData22currencyFormatNegativeEv(
    const QLocaleData *self) {
  return new QLocaleData::DataRange(self->currencyFormatNegative());
}

//  DataRange QLocaleData::endonymLanguage() const
extern "C" Q_DECL_EXPORT
QLocaleData::DataRange *ritual_ZNK11QLocaleData15endonymLanguageEv(
    const QLocaleData *self) {
  return new QLocaleData::DataRange(self->endonymLanguage());
}

//  DataRange QLocaleData::endonymTerritory() const
extern "C" Q_DECL_EXPORT
QLocaleData::DataRange *ritual_ZNK11QLocaleData16endonymTerritoryEv(
    const QLocaleData *self) {
  return new QLocaleData::DataRange(self->endonymTerritory());
}

//  QLocaleData::~QLocaleData()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QLocaleDataD1Ev(QLocaleData *self) {
  delete self;
}

//  a QSimpleParsedNumber<qint64> a ritual of QLocaleData gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QLocaleData__QSimpleParsedNumber_qint64(
    QSimpleParsedNumber<qint64> *self) {
  delete self;
}

//  a QSimpleParsedNumber<quint64> a ritual of QLocaleData gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QLocaleData__QSimpleParsedNumber_quint64(
    QSimpleParsedNumber<quint64> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QLocaleData::QLocaleData()
extern "C" Q_DECL_EXPORT
QLocaleData *ritual_ZN11QLocaleDataC1Ev() {
  return new QLocaleData();
}

//  QLocaleData::QLocaleData(const QLocaleData &other)
extern "C" Q_DECL_EXPORT
QLocaleData *ritual_ZN11QLocaleDataC1ERKS_(const QLocaleData *other) {
  return new QLocaleData(*other);
}

//  reads the data member quint16 QLocaleData::m_language_id
extern "C" Q_DECL_EXPORT
quint16 ritual_get_11QLocaleData13m_language_id(QLocaleData *self) {
  return self->m_language_id;
}

//  writes the data member quint16 QLocaleData::m_language_id
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData13m_language_id(
    QLocaleData *self,
    quint16 value) {
  self->m_language_id = value;
}

//  reads the data member quint16 QLocaleData::m_script_id
extern "C" Q_DECL_EXPORT
quint16 ritual_get_11QLocaleData11m_script_id(QLocaleData *self) {
  return self->m_script_id;
}

//  writes the data member quint16 QLocaleData::m_script_id
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData11m_script_id(
    QLocaleData *self,
    quint16 value) {
  self->m_script_id = value;
}

//  reads the data member quint16 QLocaleData::m_territory_id
extern "C" Q_DECL_EXPORT
quint16 ritual_get_11QLocaleData14m_territory_id(QLocaleData *self) {
  return self->m_territory_id;
}

//  writes the data member quint16 QLocaleData::m_territory_id
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData14m_territory_id(
    QLocaleData *self,
    quint16 value) {
  self->m_territory_id = value;
}

//  reads the data member quint16 QLocaleData::m_startListPattern_idx
extern "C" Q_DECL_EXPORT
quint16 ritual_get_11QLocaleData22m_startListPattern_idx(QLocaleData *self) {
  return self->m_startListPattern_idx;
}

//  writes the data member quint16 QLocaleData::m_startListPattern_idx
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData22m_startListPattern_idx(
    QLocaleData *self,
    quint16 value) {
  self->m_startListPattern_idx = value;
}

//  reads the data member quint16 QLocaleData::m_midListPattern_idx
extern "C" Q_DECL_EXPORT
quint16 ritual_get_11QLocaleData20m_midListPattern_idx(QLocaleData *self) {
  return self->m_midListPattern_idx;
}

//  writes the data member quint16 QLocaleData::m_midListPattern_idx
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData20m_midListPattern_idx(
    QLocaleData *self,
    quint16 value) {
  self->m_midListPattern_idx = value;
}

//  reads the data member quint16 QLocaleData::m_endListPattern_idx
extern "C" Q_DECL_EXPORT
quint16 ritual_get_11QLocaleData20m_endListPattern_idx(QLocaleData *self) {
  return self->m_endListPattern_idx;
}

//  writes the data member quint16 QLocaleData::m_endListPattern_idx
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData20m_endListPattern_idx(
    QLocaleData *self,
    quint16 value) {
  self->m_endListPattern_idx = value;
}

//  reads the data member quint16 QLocaleData::m_pairListPattern_idx
extern "C" Q_DECL_EXPORT
quint16 ritual_get_11QLocaleData21m_pairListPattern_idx(QLocaleData *self) {
  return self->m_pairListPattern_idx;
}

//  writes the data member quint16 QLocaleData::m_pairListPattern_idx
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData21m_pairListPattern_idx(
    QLocaleData *self,
    quint16 value) {
  self->m_pairListPattern_idx = value;
}

//  reads the data member quint16 QLocaleData::m_listDelimit_idx
extern "C" Q_DECL_EXPORT
quint16 ritual_get_11QLocaleData17m_listDelimit_idx(QLocaleData *self) {
  return self->m_listDelimit_idx;
}

//  writes the data member quint16 QLocaleData::m_listDelimit_idx
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData17m_listDelimit_idx(
    QLocaleData *self,
    quint16 value) {
  self->m_listDelimit_idx = value;
}

//  reads the data member quint16 QLocaleData::m_decimalSeparator_idx
extern "C" Q_DECL_EXPORT
quint16 ritual_get_11QLocaleData22m_decimalSeparator_idx(QLocaleData *self) {
  return self->m_decimalSeparator_idx;
}

//  writes the data member quint16 QLocaleData::m_decimalSeparator_idx
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData22m_decimalSeparator_idx(
    QLocaleData *self,
    quint16 value) {
  self->m_decimalSeparator_idx = value;
}

//  reads the data member quint16 QLocaleData::m_groupDelim_idx
extern "C" Q_DECL_EXPORT
quint16 ritual_get_11QLocaleData16m_groupDelim_idx(QLocaleData *self) {
  return self->m_groupDelim_idx;
}

//  writes the data member quint16 QLocaleData::m_groupDelim_idx
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData16m_groupDelim_idx(
    QLocaleData *self,
    quint16 value) {
  self->m_groupDelim_idx = value;
}

//  reads the data member quint16 QLocaleData::m_percent_idx
extern "C" Q_DECL_EXPORT
quint16 ritual_get_11QLocaleData13m_percent_idx(QLocaleData *self) {
  return self->m_percent_idx;
}

//  writes the data member quint16 QLocaleData::m_percent_idx
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData13m_percent_idx(
    QLocaleData *self,
    quint16 value) {
  self->m_percent_idx = value;
}

//  reads the data member quint16 QLocaleData::m_zero_idx
extern "C" Q_DECL_EXPORT
quint16 ritual_get_11QLocaleData10m_zero_idx(QLocaleData *self) {
  return self->m_zero_idx;
}

//  writes the data member quint16 QLocaleData::m_zero_idx
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData10m_zero_idx(QLocaleData *self, quint16 value) {
  self->m_zero_idx = value;
}

//  reads the data member quint16 QLocaleData::m_minus_idx
extern "C" Q_DECL_EXPORT
quint16 ritual_get_11QLocaleData11m_minus_idx(QLocaleData *self) {
  return self->m_minus_idx;
}

//  writes the data member quint16 QLocaleData::m_minus_idx
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData11m_minus_idx(
    QLocaleData *self,
    quint16 value) {
  self->m_minus_idx = value;
}

//  reads the data member quint16 QLocaleData::m_plus_idx
extern "C" Q_DECL_EXPORT
quint16 ritual_get_11QLocaleData10m_plus_idx(QLocaleData *self) {
  return self->m_plus_idx;
}

//  writes the data member quint16 QLocaleData::m_plus_idx
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData10m_plus_idx(QLocaleData *self, quint16 value) {
  self->m_plus_idx = value;
}

//  reads the data member quint16 QLocaleData::m_exponential_idx
extern "C" Q_DECL_EXPORT
quint16 ritual_get_11QLocaleData17m_exponential_idx(QLocaleData *self) {
  return self->m_exponential_idx;
}

//  writes the data member quint16 QLocaleData::m_exponential_idx
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData17m_exponential_idx(
    QLocaleData *self,
    quint16 value) {
  self->m_exponential_idx = value;
}

//  reads the data member quint16 QLocaleData::m_quoteStart_idx
extern "C" Q_DECL_EXPORT
quint16 ritual_get_11QLocaleData16m_quoteStart_idx(QLocaleData *self) {
  return self->m_quoteStart_idx;
}

//  writes the data member quint16 QLocaleData::m_quoteStart_idx
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData16m_quoteStart_idx(
    QLocaleData *self,
    quint16 value) {
  self->m_quoteStart_idx = value;
}

//  reads the data member quint16 QLocaleData::m_quoteEnd_idx
extern "C" Q_DECL_EXPORT
quint16 ritual_get_11QLocaleData14m_quoteEnd_idx(QLocaleData *self) {
  return self->m_quoteEnd_idx;
}

//  writes the data member quint16 QLocaleData::m_quoteEnd_idx
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData14m_quoteEnd_idx(
    QLocaleData *self,
    quint16 value) {
  self->m_quoteEnd_idx = value;
}

//  reads the data member quint16 QLocaleData::m_quoteStartAlternate_idx
extern "C" Q_DECL_EXPORT
quint16 ritual_get_11QLocaleData25m_quoteStartAlternate_idx(
    QLocaleData *self) {
  return self->m_quoteStartAlternate_idx;
}

//  writes the data member quint16 QLocaleData::m_quoteStartAlternate_idx
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData25m_quoteStartAlternate_idx(
    QLocaleData *self,
    quint16 value) {
  self->m_quoteStartAlternate_idx = value;
}

//  reads the data member quint16 QLocaleData::m_quoteEndAlternate_idx
extern "C" Q_DECL_EXPORT
quint16 ritual_get_11QLocaleData23m_quoteEndAlternate_idx(
    QLocaleData *self) {
  return self->m_quoteEndAlternate_idx;
}

//  writes the data member quint16 QLocaleData::m_quoteEndAlternate_idx
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData23m_quoteEndAlternate_idx(
    QLocaleData *self,
    quint16 value) {
  self->m_quoteEndAlternate_idx = value;
}

//  reads the data member quint16 QLocaleData::m_longDateFormat_idx
extern "C" Q_DECL_EXPORT
quint16 ritual_get_11QLocaleData20m_longDateFormat_idx(QLocaleData *self) {
  return self->m_longDateFormat_idx;
}

//  writes the data member quint16 QLocaleData::m_longDateFormat_idx
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData20m_longDateFormat_idx(
    QLocaleData *self,
    quint16 value) {
  self->m_longDateFormat_idx = value;
}

//  reads the data member quint16 QLocaleData::m_shortDateFormat_idx
extern "C" Q_DECL_EXPORT
quint16 ritual_get_11QLocaleData21m_shortDateFormat_idx(QLocaleData *self) {
  return self->m_shortDateFormat_idx;
}

//  writes the data member quint16 QLocaleData::m_shortDateFormat_idx
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData21m_shortDateFormat_idx(
    QLocaleData *self,
    quint16 value) {
  self->m_shortDateFormat_idx = value;
}

//  reads the data member quint16 QLocaleData::m_longTimeFormat_idx
extern "C" Q_DECL_EXPORT
quint16 ritual_get_11QLocaleData20m_longTimeFormat_idx(QLocaleData *self) {
  return self->m_longTimeFormat_idx;
}

//  writes the data member quint16 QLocaleData::m_longTimeFormat_idx
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData20m_longTimeFormat_idx(
    QLocaleData *self,
    quint16 value) {
  self->m_longTimeFormat_idx = value;
}

//  reads the data member quint16 QLocaleData::m_shortTimeFormat_idx
extern "C" Q_DECL_EXPORT
quint16 ritual_get_11QLocaleData21m_shortTimeFormat_idx(QLocaleData *self) {
  return self->m_shortTimeFormat_idx;
}

//  writes the data member quint16 QLocaleData::m_shortTimeFormat_idx
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData21m_shortTimeFormat_idx(
    QLocaleData *self,
    quint16 value) {
  self->m_shortTimeFormat_idx = value;
}

//  reads the data member quint16 QLocaleData::m_longDayNamesStandalone_idx
extern "C" Q_DECL_EXPORT
quint16 ritual_get_11QLocaleData28m_longDayNamesStandalone_idx(
    QLocaleData *self) {
  return self->m_longDayNamesStandalone_idx;
}

//  writes the data member quint16 QLocaleData::m_longDayNamesStandalone_idx
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData28m_longDayNamesStandalone_idx(
    QLocaleData *self,
    quint16 value) {
  self->m_longDayNamesStandalone_idx = value;
}

//  reads the data member quint16 QLocaleData::m_longDayNames_idx
extern "C" Q_DECL_EXPORT
quint16 ritual_get_11QLocaleData18m_longDayNames_idx(QLocaleData *self) {
  return self->m_longDayNames_idx;
}

//  writes the data member quint16 QLocaleData::m_longDayNames_idx
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData18m_longDayNames_idx(
    QLocaleData *self,
    quint16 value) {
  self->m_longDayNames_idx = value;
}

//  reads the data member quint16 QLocaleData::m_shortDayNamesStandalone_idx
extern "C" Q_DECL_EXPORT
quint16 ritual_get_11QLocaleData29m_shortDayNamesStandalone_idx(
    QLocaleData *self) {
  return self->m_shortDayNamesStandalone_idx;
}

//  writes the data member quint16 QLocaleData::m_shortDayNamesStandalone_idx
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData29m_shortDayNamesStandalone_idx(
    QLocaleData *self,
    quint16 value) {
  self->m_shortDayNamesStandalone_idx = value;
}

//  reads the data member quint16 QLocaleData::m_shortDayNames_idx
extern "C" Q_DECL_EXPORT
quint16 ritual_get_11QLocaleData19m_shortDayNames_idx(QLocaleData *self) {
  return self->m_shortDayNames_idx;
}

//  writes the data member quint16 QLocaleData::m_shortDayNames_idx
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData19m_shortDayNames_idx(
    QLocaleData *self,
    quint16 value) {
  self->m_shortDayNames_idx = value;
}

//  reads the data member quint16 QLocaleData::m_narrowDayNamesStandalone_idx
extern "C" Q_DECL_EXPORT
quint16 ritual_get_11QLocaleData30m_narrowDayNamesStandalone_idx(
    QLocaleData *self) {
  return self->m_narrowDayNamesStandalone_idx;
}

//  writes the data member quint16
//      QLocaleData::m_narrowDayNamesStandalone_idx
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData30m_narrowDayNamesStandalone_idx(
    QLocaleData *self,
    quint16 value) {
  self->m_narrowDayNamesStandalone_idx = value;
}

//  reads the data member quint16 QLocaleData::m_narrowDayNames_idx
extern "C" Q_DECL_EXPORT
quint16 ritual_get_11QLocaleData20m_narrowDayNames_idx(QLocaleData *self) {
  return self->m_narrowDayNames_idx;
}

//  writes the data member quint16 QLocaleData::m_narrowDayNames_idx
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData20m_narrowDayNames_idx(
    QLocaleData *self,
    quint16 value) {
  self->m_narrowDayNames_idx = value;
}

//  reads the data member quint16 QLocaleData::m_anteMeridiem_idx
extern "C" Q_DECL_EXPORT
quint16 ritual_get_11QLocaleData18m_anteMeridiem_idx(QLocaleData *self) {
  return self->m_anteMeridiem_idx;
}

//  writes the data member quint16 QLocaleData::m_anteMeridiem_idx
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData18m_anteMeridiem_idx(
    QLocaleData *self,
    quint16 value) {
  self->m_anteMeridiem_idx = value;
}

//  reads the data member quint16 QLocaleData::m_postMeridiem_idx
extern "C" Q_DECL_EXPORT
quint16 ritual_get_11QLocaleData18m_postMeridiem_idx(QLocaleData *self) {
  return self->m_postMeridiem_idx;
}

//  writes the data member quint16 QLocaleData::m_postMeridiem_idx
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData18m_postMeridiem_idx(
    QLocaleData *self,
    quint16 value) {
  self->m_postMeridiem_idx = value;
}

//  reads the data member quint16 QLocaleData::m_byteCount_idx
extern "C" Q_DECL_EXPORT
quint16 ritual_get_11QLocaleData15m_byteCount_idx(QLocaleData *self) {
  return self->m_byteCount_idx;
}

//  writes the data member quint16 QLocaleData::m_byteCount_idx
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData15m_byteCount_idx(
    QLocaleData *self,
    quint16 value) {
  self->m_byteCount_idx = value;
}

//  reads the data member quint16 QLocaleData::m_byteAmountSI_idx
extern "C" Q_DECL_EXPORT
quint16 ritual_get_11QLocaleData18m_byteAmountSI_idx(QLocaleData *self) {
  return self->m_byteAmountSI_idx;
}

//  writes the data member quint16 QLocaleData::m_byteAmountSI_idx
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData18m_byteAmountSI_idx(
    QLocaleData *self,
    quint16 value) {
  self->m_byteAmountSI_idx = value;
}

//  reads the data member quint16 QLocaleData::m_byteAmountIEC_idx
extern "C" Q_DECL_EXPORT
quint16 ritual_get_11QLocaleData19m_byteAmountIEC_idx(QLocaleData *self) {
  return self->m_byteAmountIEC_idx;
}

//  writes the data member quint16 QLocaleData::m_byteAmountIEC_idx
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData19m_byteAmountIEC_idx(
    QLocaleData *self,
    quint16 value) {
  self->m_byteAmountIEC_idx = value;
}

//  reads the data member quint16 QLocaleData::m_currencySymbol_idx
extern "C" Q_DECL_EXPORT
quint16 ritual_get_11QLocaleData20m_currencySymbol_idx(QLocaleData *self) {
  return self->m_currencySymbol_idx;
}

//  writes the data member quint16 QLocaleData::m_currencySymbol_idx
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData20m_currencySymbol_idx(
    QLocaleData *self,
    quint16 value) {
  self->m_currencySymbol_idx = value;
}

//  reads the data member quint16 QLocaleData::m_currencyDisplayName_idx
extern "C" Q_DECL_EXPORT
quint16 ritual_get_11QLocaleData25m_currencyDisplayName_idx(
    QLocaleData *self) {
  return self->m_currencyDisplayName_idx;
}

//  writes the data member quint16 QLocaleData::m_currencyDisplayName_idx
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData25m_currencyDisplayName_idx(
    QLocaleData *self,
    quint16 value) {
  self->m_currencyDisplayName_idx = value;
}

//  reads the data member quint16 QLocaleData::m_currencyFormat_idx
extern "C" Q_DECL_EXPORT
quint16 ritual_get_11QLocaleData20m_currencyFormat_idx(QLocaleData *self) {
  return self->m_currencyFormat_idx;
}

//  writes the data member quint16 QLocaleData::m_currencyFormat_idx
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData20m_currencyFormat_idx(
    QLocaleData *self,
    quint16 value) {
  self->m_currencyFormat_idx = value;
}

//  reads the data member quint16 QLocaleData::m_currencyFormatNegative_idx
extern "C" Q_DECL_EXPORT
quint16 ritual_get_11QLocaleData28m_currencyFormatNegative_idx(
    QLocaleData *self) {
  return self->m_currencyFormatNegative_idx;
}

//  writes the data member quint16 QLocaleData::m_currencyFormatNegative_idx
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData28m_currencyFormatNegative_idx(
    QLocaleData *self,
    quint16 value) {
  self->m_currencyFormatNegative_idx = value;
}

//  reads the data member quint16 QLocaleData::m_endonymLanguage_idx
extern "C" Q_DECL_EXPORT
quint16 ritual_get_11QLocaleData21m_endonymLanguage_idx(QLocaleData *self) {
  return self->m_endonymLanguage_idx;
}

//  writes the data member quint16 QLocaleData::m_endonymLanguage_idx
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData21m_endonymLanguage_idx(
    QLocaleData *self,
    quint16 value) {
  self->m_endonymLanguage_idx = value;
}

//  reads the data member quint16 QLocaleData::m_endonymTerritory_idx
extern "C" Q_DECL_EXPORT
quint16 ritual_get_11QLocaleData22m_endonymTerritory_idx(QLocaleData *self) {
  return self->m_endonymTerritory_idx;
}

//  writes the data member quint16 QLocaleData::m_endonymTerritory_idx
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData22m_endonymTerritory_idx(
    QLocaleData *self,
    quint16 value) {
  self->m_endonymTerritory_idx = value;
}

//  reads the data member quint8 QLocaleData::m_startListPattern_size
extern "C" Q_DECL_EXPORT
quint8 ritual_get_11QLocaleData23m_startListPattern_size(QLocaleData *self) {
  return self->m_startListPattern_size;
}

//  writes the data member quint8 QLocaleData::m_startListPattern_size
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData23m_startListPattern_size(
    QLocaleData *self,
    quint8 value) {
  self->m_startListPattern_size = value;
}

//  reads the data member quint8 QLocaleData::m_midListPattern_size
extern "C" Q_DECL_EXPORT
quint8 ritual_get_11QLocaleData21m_midListPattern_size(QLocaleData *self) {
  return self->m_midListPattern_size;
}

//  writes the data member quint8 QLocaleData::m_midListPattern_size
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData21m_midListPattern_size(
    QLocaleData *self,
    quint8 value) {
  self->m_midListPattern_size = value;
}

//  reads the data member quint8 QLocaleData::m_endListPattern_size
extern "C" Q_DECL_EXPORT
quint8 ritual_get_11QLocaleData21m_endListPattern_size(QLocaleData *self) {
  return self->m_endListPattern_size;
}

//  writes the data member quint8 QLocaleData::m_endListPattern_size
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData21m_endListPattern_size(
    QLocaleData *self,
    quint8 value) {
  self->m_endListPattern_size = value;
}

//  reads the data member quint8 QLocaleData::m_pairListPattern_size
extern "C" Q_DECL_EXPORT
quint8 ritual_get_11QLocaleData22m_pairListPattern_size(QLocaleData *self) {
  return self->m_pairListPattern_size;
}

//  writes the data member quint8 QLocaleData::m_pairListPattern_size
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData22m_pairListPattern_size(
    QLocaleData *self,
    quint8 value) {
  self->m_pairListPattern_size = value;
}

//  reads the data member quint8 QLocaleData::m_listDelimit_size
extern "C" Q_DECL_EXPORT
quint8 ritual_get_11QLocaleData18m_listDelimit_size(QLocaleData *self) {
  return self->m_listDelimit_size;
}

//  writes the data member quint8 QLocaleData::m_listDelimit_size
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData18m_listDelimit_size(
    QLocaleData *self,
    quint8 value) {
  self->m_listDelimit_size = value;
}

//  reads the data member quint8 QLocaleData::m_decimalSeparator_size
extern "C" Q_DECL_EXPORT
quint8 ritual_get_11QLocaleData23m_decimalSeparator_size(QLocaleData *self) {
  return self->m_decimalSeparator_size;
}

//  writes the data member quint8 QLocaleData::m_decimalSeparator_size
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData23m_decimalSeparator_size(
    QLocaleData *self,
    quint8 value) {
  self->m_decimalSeparator_size = value;
}

//  reads the data member quint8 QLocaleData::m_groupDelim_size
extern "C" Q_DECL_EXPORT
quint8 ritual_get_11QLocaleData17m_groupDelim_size(QLocaleData *self) {
  return self->m_groupDelim_size;
}

//  writes the data member quint8 QLocaleData::m_groupDelim_size
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData17m_groupDelim_size(
    QLocaleData *self,
    quint8 value) {
  self->m_groupDelim_size = value;
}

//  reads the data member quint8 QLocaleData::m_percent_size
extern "C" Q_DECL_EXPORT
quint8 ritual_get_11QLocaleData14m_percent_size(QLocaleData *self) {
  return self->m_percent_size;
}

//  writes the data member quint8 QLocaleData::m_percent_size
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData14m_percent_size(
    QLocaleData *self,
    quint8 value) {
  self->m_percent_size = value;
}

//  reads the data member quint8 QLocaleData::m_zero_size
extern "C" Q_DECL_EXPORT
quint8 ritual_get_11QLocaleData11m_zero_size(QLocaleData *self) {
  return self->m_zero_size;
}

//  writes the data member quint8 QLocaleData::m_zero_size
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData11m_zero_size(QLocaleData *self, quint8 value) {
  self->m_zero_size = value;
}

//  reads the data member quint8 QLocaleData::m_minus_size
extern "C" Q_DECL_EXPORT
quint8 ritual_get_11QLocaleData12m_minus_size(QLocaleData *self) {
  return self->m_minus_size;
}

//  writes the data member quint8 QLocaleData::m_minus_size
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData12m_minus_size(
    QLocaleData *self,
    quint8 value) {
  self->m_minus_size = value;
}

//  reads the data member quint8 QLocaleData::m_plus_size
extern "C" Q_DECL_EXPORT
quint8 ritual_get_11QLocaleData11m_plus_size(QLocaleData *self) {
  return self->m_plus_size;
}

//  writes the data member quint8 QLocaleData::m_plus_size
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData11m_plus_size(QLocaleData *self, quint8 value) {
  self->m_plus_size = value;
}

//  reads the data member quint8 QLocaleData::m_exponential_size
extern "C" Q_DECL_EXPORT
quint8 ritual_get_11QLocaleData18m_exponential_size(QLocaleData *self) {
  return self->m_exponential_size;
}

//  writes the data member quint8 QLocaleData::m_exponential_size
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData18m_exponential_size(
    QLocaleData *self,
    quint8 value) {
  self->m_exponential_size = value;
}

//  reads the data member quint8 QLocaleData::m_quoteStart_size
extern "C" Q_DECL_EXPORT
quint8 ritual_get_11QLocaleData17m_quoteStart_size(QLocaleData *self) {
  return self->m_quoteStart_size;
}

//  writes the data member quint8 QLocaleData::m_quoteStart_size
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData17m_quoteStart_size(
    QLocaleData *self,
    quint8 value) {
  self->m_quoteStart_size = value;
}

//  reads the data member quint8 QLocaleData::m_quoteEnd_size
extern "C" Q_DECL_EXPORT
quint8 ritual_get_11QLocaleData15m_quoteEnd_size(QLocaleData *self) {
  return self->m_quoteEnd_size;
}

//  writes the data member quint8 QLocaleData::m_quoteEnd_size
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData15m_quoteEnd_size(
    QLocaleData *self,
    quint8 value) {
  self->m_quoteEnd_size = value;
}

//  reads the data member quint8 QLocaleData::m_quoteStartAlternate_size
extern "C" Q_DECL_EXPORT
quint8 ritual_get_11QLocaleData26m_quoteStartAlternate_size(
    QLocaleData *self) {
  return self->m_quoteStartAlternate_size;
}

//  writes the data member quint8 QLocaleData::m_quoteStartAlternate_size
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData26m_quoteStartAlternate_size(
    QLocaleData *self,
    quint8 value) {
  self->m_quoteStartAlternate_size = value;
}

//  reads the data member quint8 QLocaleData::m_quoteEndAlternate_size
extern "C" Q_DECL_EXPORT
quint8 ritual_get_11QLocaleData24m_quoteEndAlternate_size(
    QLocaleData *self) {
  return self->m_quoteEndAlternate_size;
}

//  writes the data member quint8 QLocaleData::m_quoteEndAlternate_size
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData24m_quoteEndAlternate_size(
    QLocaleData *self,
    quint8 value) {
  self->m_quoteEndAlternate_size = value;
}

//  reads the data member quint8 QLocaleData::m_longDateFormat_size
extern "C" Q_DECL_EXPORT
quint8 ritual_get_11QLocaleData21m_longDateFormat_size(QLocaleData *self) {
  return self->m_longDateFormat_size;
}

//  writes the data member quint8 QLocaleData::m_longDateFormat_size
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData21m_longDateFormat_size(
    QLocaleData *self,
    quint8 value) {
  self->m_longDateFormat_size = value;
}

//  reads the data member quint8 QLocaleData::m_shortDateFormat_size
extern "C" Q_DECL_EXPORT
quint8 ritual_get_11QLocaleData22m_shortDateFormat_size(QLocaleData *self) {
  return self->m_shortDateFormat_size;
}

//  writes the data member quint8 QLocaleData::m_shortDateFormat_size
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData22m_shortDateFormat_size(
    QLocaleData *self,
    quint8 value) {
  self->m_shortDateFormat_size = value;
}

//  reads the data member quint8 QLocaleData::m_longTimeFormat_size
extern "C" Q_DECL_EXPORT
quint8 ritual_get_11QLocaleData21m_longTimeFormat_size(QLocaleData *self) {
  return self->m_longTimeFormat_size;
}

//  writes the data member quint8 QLocaleData::m_longTimeFormat_size
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData21m_longTimeFormat_size(
    QLocaleData *self,
    quint8 value) {
  self->m_longTimeFormat_size = value;
}

//  reads the data member quint8 QLocaleData::m_shortTimeFormat_size
extern "C" Q_DECL_EXPORT
quint8 ritual_get_11QLocaleData22m_shortTimeFormat_size(QLocaleData *self) {
  return self->m_shortTimeFormat_size;
}

//  writes the data member quint8 QLocaleData::m_shortTimeFormat_size
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData22m_shortTimeFormat_size(
    QLocaleData *self,
    quint8 value) {
  self->m_shortTimeFormat_size = value;
}

//  reads the data member quint8 QLocaleData::m_longDayNamesStandalone_size
extern "C" Q_DECL_EXPORT
quint8 ritual_get_11QLocaleData29m_longDayNamesStandalone_size(
    QLocaleData *self) {
  return self->m_longDayNamesStandalone_size;
}

//  writes the data member quint8 QLocaleData::m_longDayNamesStandalone_size
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData29m_longDayNamesStandalone_size(
    QLocaleData *self,
    quint8 value) {
  self->m_longDayNamesStandalone_size = value;
}

//  reads the data member quint8 QLocaleData::m_longDayNames_size
extern "C" Q_DECL_EXPORT
quint8 ritual_get_11QLocaleData19m_longDayNames_size(QLocaleData *self) {
  return self->m_longDayNames_size;
}

//  writes the data member quint8 QLocaleData::m_longDayNames_size
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData19m_longDayNames_size(
    QLocaleData *self,
    quint8 value) {
  self->m_longDayNames_size = value;
}

//  reads the data member quint8 QLocaleData::m_shortDayNamesStandalone_size
extern "C" Q_DECL_EXPORT
quint8 ritual_get_11QLocaleData30m_shortDayNamesStandalone_size(
    QLocaleData *self) {
  return self->m_shortDayNamesStandalone_size;
}

//  writes the data member quint8 QLocaleData::m_shortDayNamesStandalone_size
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData30m_shortDayNamesStandalone_size(
    QLocaleData *self,
    quint8 value) {
  self->m_shortDayNamesStandalone_size = value;
}

//  reads the data member quint8 QLocaleData::m_shortDayNames_size
extern "C" Q_DECL_EXPORT
quint8 ritual_get_11QLocaleData20m_shortDayNames_size(QLocaleData *self) {
  return self->m_shortDayNames_size;
}

//  writes the data member quint8 QLocaleData::m_shortDayNames_size
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData20m_shortDayNames_size(
    QLocaleData *self,
    quint8 value) {
  self->m_shortDayNames_size = value;
}

//  reads the data member quint8 QLocaleData::m_narrowDayNamesStandalone_size
extern "C" Q_DECL_EXPORT
quint8 ritual_get_11QLocaleData31m_narrowDayNamesStandalone_size(
    QLocaleData *self) {
  return self->m_narrowDayNamesStandalone_size;
}

//  writes the data member quint8
//      QLocaleData::m_narrowDayNamesStandalone_size
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData31m_narrowDayNamesStandalone_size(
    QLocaleData *self,
    quint8 value) {
  self->m_narrowDayNamesStandalone_size = value;
}

//  reads the data member quint8 QLocaleData::m_narrowDayNames_size
extern "C" Q_DECL_EXPORT
quint8 ritual_get_11QLocaleData21m_narrowDayNames_size(QLocaleData *self) {
  return self->m_narrowDayNames_size;
}

//  writes the data member quint8 QLocaleData::m_narrowDayNames_size
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData21m_narrowDayNames_size(
    QLocaleData *self,
    quint8 value) {
  self->m_narrowDayNames_size = value;
}

//  reads the data member quint8 QLocaleData::m_anteMeridiem_size
extern "C" Q_DECL_EXPORT
quint8 ritual_get_11QLocaleData19m_anteMeridiem_size(QLocaleData *self) {
  return self->m_anteMeridiem_size;
}

//  writes the data member quint8 QLocaleData::m_anteMeridiem_size
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData19m_anteMeridiem_size(
    QLocaleData *self,
    quint8 value) {
  self->m_anteMeridiem_size = value;
}

//  reads the data member quint8 QLocaleData::m_postMeridiem_size
extern "C" Q_DECL_EXPORT
quint8 ritual_get_11QLocaleData19m_postMeridiem_size(QLocaleData *self) {
  return self->m_postMeridiem_size;
}

//  writes the data member quint8 QLocaleData::m_postMeridiem_size
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData19m_postMeridiem_size(
    QLocaleData *self,
    quint8 value) {
  self->m_postMeridiem_size = value;
}

//  reads the data member quint8 QLocaleData::m_byteCount_size
extern "C" Q_DECL_EXPORT
quint8 ritual_get_11QLocaleData16m_byteCount_size(QLocaleData *self) {
  return self->m_byteCount_size;
}

//  writes the data member quint8 QLocaleData::m_byteCount_size
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData16m_byteCount_size(
    QLocaleData *self,
    quint8 value) {
  self->m_byteCount_size = value;
}

//  reads the data member quint8 QLocaleData::m_byteAmountSI_size
extern "C" Q_DECL_EXPORT
quint8 ritual_get_11QLocaleData19m_byteAmountSI_size(QLocaleData *self) {
  return self->m_byteAmountSI_size;
}

//  writes the data member quint8 QLocaleData::m_byteAmountSI_size
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData19m_byteAmountSI_size(
    QLocaleData *self,
    quint8 value) {
  self->m_byteAmountSI_size = value;
}

//  reads the data member quint8 QLocaleData::m_byteAmountIEC_size
extern "C" Q_DECL_EXPORT
quint8 ritual_get_11QLocaleData20m_byteAmountIEC_size(QLocaleData *self) {
  return self->m_byteAmountIEC_size;
}

//  writes the data member quint8 QLocaleData::m_byteAmountIEC_size
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData20m_byteAmountIEC_size(
    QLocaleData *self,
    quint8 value) {
  self->m_byteAmountIEC_size = value;
}

//  reads the data member quint8 QLocaleData::m_currencySymbol_size
extern "C" Q_DECL_EXPORT
quint8 ritual_get_11QLocaleData21m_currencySymbol_size(QLocaleData *self) {
  return self->m_currencySymbol_size;
}

//  writes the data member quint8 QLocaleData::m_currencySymbol_size
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData21m_currencySymbol_size(
    QLocaleData *self,
    quint8 value) {
  self->m_currencySymbol_size = value;
}

//  reads the data member quint8 QLocaleData::m_currencyDisplayName_size
extern "C" Q_DECL_EXPORT
quint8 ritual_get_11QLocaleData26m_currencyDisplayName_size(
    QLocaleData *self) {
  return self->m_currencyDisplayName_size;
}

//  writes the data member quint8 QLocaleData::m_currencyDisplayName_size
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData26m_currencyDisplayName_size(
    QLocaleData *self,
    quint8 value) {
  self->m_currencyDisplayName_size = value;
}

//  reads the data member quint8 QLocaleData::m_currencyFormat_size
extern "C" Q_DECL_EXPORT
quint8 ritual_get_11QLocaleData21m_currencyFormat_size(QLocaleData *self) {
  return self->m_currencyFormat_size;
}

//  writes the data member quint8 QLocaleData::m_currencyFormat_size
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData21m_currencyFormat_size(
    QLocaleData *self,
    quint8 value) {
  self->m_currencyFormat_size = value;
}

//  reads the data member quint8 QLocaleData::m_currencyFormatNegative_size
extern "C" Q_DECL_EXPORT
quint8 ritual_get_11QLocaleData29m_currencyFormatNegative_size(
    QLocaleData *self) {
  return self->m_currencyFormatNegative_size;
}

//  writes the data member quint8 QLocaleData::m_currencyFormatNegative_size
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData29m_currencyFormatNegative_size(
    QLocaleData *self,
    quint8 value) {
  self->m_currencyFormatNegative_size = value;
}

//  reads the data member quint8 QLocaleData::m_endonymLanguage_size
extern "C" Q_DECL_EXPORT
quint8 ritual_get_11QLocaleData22m_endonymLanguage_size(QLocaleData *self) {
  return self->m_endonymLanguage_size;
}

//  writes the data member quint8 QLocaleData::m_endonymLanguage_size
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData22m_endonymLanguage_size(
    QLocaleData *self,
    quint8 value) {
  self->m_endonymLanguage_size = value;
}

//  reads the data member quint8 QLocaleData::m_endonymTerritory_size
extern "C" Q_DECL_EXPORT
quint8 ritual_get_11QLocaleData23m_endonymTerritory_size(QLocaleData *self) {
  return self->m_endonymTerritory_size;
}

//  writes the data member quint8 QLocaleData::m_endonymTerritory_size
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData23m_endonymTerritory_size(
    QLocaleData *self,
    quint8 value) {
  self->m_endonymTerritory_size = value;
}

//  reads the data member quint8 QLocaleData::m_currency_digits
extern "C" Q_DECL_EXPORT
quint8 ritual_get_11QLocaleData17m_currency_digits(QLocaleData *self) {
  return self->m_currency_digits;
}

//  writes the data member quint8 QLocaleData::m_currency_digits
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData17m_currency_digits(
    QLocaleData *self,
    quint8 value) {
  self->m_currency_digits = value;
}

//  reads the data member quint8 QLocaleData::m_currency_rounding
extern "C" Q_DECL_EXPORT
quint8 ritual_get_11QLocaleData19m_currency_rounding(QLocaleData *self) {
  return self->m_currency_rounding;
}

//  writes the data member quint8 QLocaleData::m_currency_rounding
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData19m_currency_rounding(
    QLocaleData *self,
    quint8 value) {
  self->m_currency_rounding = value;
}

//  reads the data member quint8 QLocaleData::m_first_day_of_week
extern "C" Q_DECL_EXPORT
quint8 ritual_get_11QLocaleData19m_first_day_of_week(QLocaleData *self) {
  return self->m_first_day_of_week;
}

//  writes the data member quint8 QLocaleData::m_first_day_of_week
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData19m_first_day_of_week(
    QLocaleData *self,
    quint8 value) {
  self->m_first_day_of_week = value;
}

//  reads the data member quint8 QLocaleData::m_weekend_start
extern "C" Q_DECL_EXPORT
quint8 ritual_get_11QLocaleData15m_weekend_start(QLocaleData *self) {
  return self->m_weekend_start;
}

//  writes the data member quint8 QLocaleData::m_weekend_start
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData15m_weekend_start(
    QLocaleData *self,
    quint8 value) {
  self->m_weekend_start = value;
}

//  reads the data member quint8 QLocaleData::m_weekend_end
extern "C" Q_DECL_EXPORT
quint8 ritual_get_11QLocaleData13m_weekend_end(QLocaleData *self) {
  return self->m_weekend_end;
}

//  writes the data member quint8 QLocaleData::m_weekend_end
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData13m_weekend_end(
    QLocaleData *self,
    quint8 value) {
  self->m_weekend_end = value;
}

//  reads the data member quint8 QLocaleData::m_grouping_first
extern "C" Q_DECL_EXPORT
quint8 ritual_get_11QLocaleData16m_grouping_first(QLocaleData *self) {
  return self->m_grouping_first;
}

//  writes the data member quint8 QLocaleData::m_grouping_first
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData16m_grouping_first(
    QLocaleData *self,
    quint8 value) {
  self->m_grouping_first = value;
}

//  reads the data member quint8 QLocaleData::m_grouping_higher
extern "C" Q_DECL_EXPORT
quint8 ritual_get_11QLocaleData17m_grouping_higher(QLocaleData *self) {
  return self->m_grouping_higher;
}

//  writes the data member quint8 QLocaleData::m_grouping_higher
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData17m_grouping_higher(
    QLocaleData *self,
    quint8 value) {
  self->m_grouping_higher = value;
}

//  reads the data member quint8 QLocaleData::m_grouping_least
extern "C" Q_DECL_EXPORT
quint8 ritual_get_11QLocaleData16m_grouping_least(QLocaleData *self) {
  return self->m_grouping_least;
}

//  writes the data member quint8 QLocaleData::m_grouping_least
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData16m_grouping_least(
    QLocaleData *self,
    quint8 value) {
  self->m_grouping_least = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QLocaleData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLocaleData() {
  return new QMetaType(QMetaType::fromType<QLocaleData>());
}
