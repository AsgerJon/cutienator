//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qttemporalpattern_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(datestring)
#if QT_CONFIG(datestring)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qttemporalpattern_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlocale.h>
#include <QtCore/qcalendar.h>
#include <QtCore/qstringview.h>
#include <QtCore/qstring.h>
#include <QtCore/qdatetime.h>
#include <optional>
#include <QtCore/QDate>
#include <QtCore/QStringView>

//  QDatePattern::QDatePattern(const QList<Field> &fs)
extern "C" Q_DECL_EXPORT
QDatePattern *ritual_ZN12QDatePatternC1ERK5QListIN17QtTemporalPattern13TemporalFieldEE(
    const QList<QDatePattern::Field> *fs) {
  return new QDatePattern(*fs);
}

//  QDatePattern::QDatePattern(const QList<Field> &fs, int centuryStart)
extern "C" Q_DECL_EXPORT
QDatePattern *ritual_ZN12QDatePatternC1ERK5QListIN17QtTemporalPattern13TemporalFieldEEi(
    const QList<QDatePattern::Field> *fs,
    int centuryStart) {
  return new QDatePattern(*fs, centuryStart);
}

//  QtTemporalPattern::SupportType QDatePattern::dateSupport() const
extern "C" Q_DECL_EXPORT
QtTemporalPattern::SupportType ritual_ZNK12QDatePattern11dateSupportEv(
    const QDatePattern *self) {
  return self->dateSupport();
}

//  bool QDatePattern::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QDatePattern7isValidEv(const QDatePattern *self) {
  return self->isValid();
}

//  void QDatePattern::setLocale(const QLocale &loc)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QDatePattern9setLocaleERK7QLocale(
    QDatePattern *self,
    const QLocale *loc) {
  self->setLocale(*loc);
}

//  const QLocale &QDatePattern::locale() const
extern "C" Q_DECL_EXPORT
QLocale *ritual_ZNK12QDatePattern6localeEv(const QDatePattern *self) {
  return new QLocale(self->locale());
}

//  void QDatePattern::setBaseYear(int centuryStart)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QDatePattern11setBaseYearEi(
    QDatePattern *self,
    int centuryStart) {
  self->setBaseYear(centuryStart);
}

//  void QDatePattern::clearBaseYear()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QDatePattern13clearBaseYearEv(QDatePattern *self) {
  self->clearBaseYear();
}

//  std::optional<int> QDatePattern::baseYear() const
extern "C" Q_DECL_EXPORT
long long *ritual_ZNK12QDatePattern8baseYearEv(const QDatePattern *self) {
  static thread_local long long held;
  return [](const std::optional<int> &given) -> long long * {
    if (!given) return nullptr;
    held = static_cast<long long>(*given);
    return &held;
  }(
      self->baseYear());
}

//  void QDatePattern::setCalendar(QCalendar cal)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QDatePattern11setCalendarE9QCalendar(
    QDatePattern *self,
    const QCalendar *cal) {
  self->setCalendar(*cal);
}

//  QCalendar QDatePattern::calendar() const
extern "C" Q_DECL_EXPORT
QCalendar *ritual_ZNK12QDatePattern8calendarEv(const QDatePattern *self) {
  return new QCalendar(self->calendar());
}

//  QtTemporalPattern::ParseResult<QDate> QDatePattern::parse(QStringView
//      text, QDate defaults) const
extern "C" Q_DECL_EXPORT
QtTemporalPattern::ParseResult<QDate> *ritual_ZNK12QDatePattern5parseE11QStringView5QDate(
    const QDatePattern *self,
    const QString *text,
    const QDate *defaults) {
  return new QtTemporalPattern::ParseResult<QDate>(
      self->parse(
          QStringView(*text),
          *defaults));
}

//  QString QDatePattern::serialize(const QDate &date) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK12QDatePattern9serializeERK5QDate(
    const QDatePattern *self,
    const QDate *date) {
  return new QString(self->serialize(*date));
}

//  QDatePattern QDatePattern::fromQtFormat(QStringView format)
extern "C" Q_DECL_EXPORT
QDatePattern *ritual_ZN12QDatePattern12fromQtFormatE11QStringView(
    const QString *format) {
  return new QDatePattern(QDatePattern::fromQtFormat(QStringView(*format)));
}

//  QDatePattern QDatePattern::forLocale(const QLocale &locale,
//      QLocale::FormatType format)
extern "C" Q_DECL_EXPORT
QDatePattern *ritual_ZN12QDatePattern9forLocaleERK7QLocaleNS0_10FormatTypeE(
    const QLocale *locale,
    QLocale::FormatType format) {
  return new QDatePattern(QDatePattern::forLocale(*locale, format));
}

//  QDatePattern::~QDatePattern()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QDatePatternD1Ev(QDatePattern *self) {
  delete self;
}

//  a std::optional<int> a ritual of QDatePattern gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QDatePattern__std_optional_int(std::optional<int> *self) {
  delete self;
}

//  a QtTemporalPattern::ParseResult<QDate> a ritual of QDatePattern gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QDatePattern__QtTemporalPattern_ParseResult_QDate(
    QtTemporalPattern::ParseResult<QDate> *self) {
  delete self;
}

#endif  // QT_CONFIG(datestring)
#endif  // QT_CONFIG(datestring)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(datestring)
#if QT_CONFIG(datestring)
#include <QtCore/qlist.h>

//  QDatePattern::QDatePattern(const QDatePattern &other)
extern "C" Q_DECL_EXPORT
QDatePattern *ritual_ZN12QDatePatternC1ERKS_(const QDatePattern *other) {
  return new QDatePattern(*other);
}

//  reads the data member QList<Field> QDatePattern::m_fields
extern "C" Q_DECL_EXPORT
QList<QtTemporalPattern::TemporalField> *ritual_get_12QDatePattern8m_fields(
    QDatePattern *self) {
  return &self->m_fields;
}

//  writes the data member QList<Field> QDatePattern::m_fields
extern "C" Q_DECL_EXPORT
void ritual_set_12QDatePattern8m_fields(
    QDatePattern *self,
    const QList<QtTemporalPattern::TemporalField> *value) {
  self->m_fields = *value;
}

//  reads the data member QLocale QDatePattern::m_locale
extern "C" Q_DECL_EXPORT
QLocale *ritual_get_12QDatePattern8m_locale(QDatePattern *self) {
  return &self->m_locale;
}

//  writes the data member QLocale QDatePattern::m_locale
extern "C" Q_DECL_EXPORT
void ritual_set_12QDatePattern8m_locale(
    QDatePattern *self,
    const QLocale *value) {
  self->m_locale = *value;
}

//  reads the data member QCalendar QDatePattern::m_calendar
extern "C" Q_DECL_EXPORT
QCalendar *ritual_get_12QDatePattern10m_calendar(QDatePattern *self) {
  return &self->m_calendar;
}

//  writes the data member QCalendar QDatePattern::m_calendar
extern "C" Q_DECL_EXPORT
void ritual_set_12QDatePattern10m_calendar(
    QDatePattern *self,
    const QCalendar *value) {
  self->m_calendar = *value;
}

#endif  // QT_CONFIG(datestring)
#endif  // QT_CONFIG(datestring)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(datestring)
#if QT_CONFIG(datestring)

//  reads the data member std::optional<int> QDatePattern::m_baseYear
extern "C" Q_DECL_EXPORT
long long *ritual_get_12QDatePattern10m_baseYear(QDatePattern *self) {
  static thread_local long long held;
  return [](const std::optional<int> &given) -> long long * {
    if (!given) return nullptr;
    held = static_cast<long long>(*given);
    return &held;
  }(self->m_baseYear);
}

//  writes the data member std::optional<int> QDatePattern::m_baseYear
extern "C" Q_DECL_EXPORT
void ritual_set_12QDatePattern10m_baseYear(
    QDatePattern *self,
    const long long *value) {
  self->m_baseYear = value ? std::optional<int>(static_cast<int>(*value)) : std::optional<int>();
}

#endif  // QT_CONFIG(datestring)
#endif  // QT_CONFIG(datestring)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(datestring)
#if QT_CONFIG(datestring)

//  the QMetaType of QDatePattern, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDatePattern() {
  return new QMetaType(QMetaType::fromType<QDatePattern>());
}

#endif  // QT_CONFIG(datestring)
#endif  // QT_CONFIG(datestring)
