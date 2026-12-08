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
#include <QtCore/QDateTime>
#include <QtCore/QStringView>

//  QDateTimePattern::QDateTimePattern(const QList<Field> &fs)
extern "C" Q_DECL_EXPORT
QDateTimePattern *ritual_ZN16QDateTimePatternC1ERK5QListIN17QtTemporalPattern13TemporalFieldEE(
    const QList<QDateTimePattern::Field> *fs) {
  return new QDateTimePattern(*fs);
}

//  QDateTimePattern::QDateTimePattern(const QList<Field> &fs, int
//      centuryStart)
extern "C" Q_DECL_EXPORT
QDateTimePattern *ritual_ZN16QDateTimePatternC1ERK5QListIN17QtTemporalPattern13TemporalFieldEEi(
    const QList<QDateTimePattern::Field> *fs,
    int centuryStart) {
  return new QDateTimePattern(*fs, centuryStart);
}

//  QtTemporalPattern::SupportType QDateTimePattern::dateTimeSupport() const
extern "C" Q_DECL_EXPORT
QtTemporalPattern::SupportType ritual_ZNK16QDateTimePattern15dateTimeSupportEv(
    const QDateTimePattern *self) {
  return self->dateTimeSupport();
}

//  bool QDateTimePattern::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QDateTimePattern7isValidEv(const QDateTimePattern *self) {
  return self->isValid();
}

//  void QDateTimePattern::setLocale(const QLocale &loc)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QDateTimePattern9setLocaleERK7QLocale(
    QDateTimePattern *self,
    const QLocale *loc) {
  self->setLocale(*loc);
}

//  const QLocale &QDateTimePattern::locale() const
extern "C" Q_DECL_EXPORT
QLocale *ritual_ZNK16QDateTimePattern6localeEv(
    const QDateTimePattern *self) {
  return new QLocale(self->locale());
}

//  void QDateTimePattern::setBaseYear(int centuryStart)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QDateTimePattern11setBaseYearEi(
    QDateTimePattern *self,
    int centuryStart) {
  self->setBaseYear(centuryStart);
}

//  void QDateTimePattern::clearBaseYear()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QDateTimePattern13clearBaseYearEv(QDateTimePattern *self) {
  self->clearBaseYear();
}

//  std::optional<int> QDateTimePattern::baseYear() const
extern "C" Q_DECL_EXPORT
long long *ritual_ZNK16QDateTimePattern8baseYearEv(
    const QDateTimePattern *self) {
  static thread_local long long held;
  return [](const std::optional<int> &given) -> long long * {
    if (!given) return nullptr;
    held = static_cast<long long>(*given);
    return &held;
  }(
      self->baseYear());
}

//  void QDateTimePattern::setCalendar(QCalendar cal)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QDateTimePattern11setCalendarE9QCalendar(
    QDateTimePattern *self,
    const QCalendar *cal) {
  self->setCalendar(*cal);
}

//  QCalendar QDateTimePattern::calendar() const
extern "C" Q_DECL_EXPORT
QCalendar *ritual_ZNK16QDateTimePattern8calendarEv(
    const QDateTimePattern *self) {
  return new QCalendar(self->calendar());
}

//  QtTemporalPattern::ParseResult<QDateTime>
//      QDateTimePattern::parse(QStringView text, const QDateTime &defaults)
//      const
extern "C" Q_DECL_EXPORT
QtTemporalPattern::ParseResult<QDateTime> *ritual_ZNK16QDateTimePattern5parseE11QStringViewRK9QDateTime(
    const QDateTimePattern *self,
    const QString *text,
    const QDateTime *defaults) {
  return new QtTemporalPattern::ParseResult<QDateTime>(
      self->parse(
          QStringView(*text),
          *defaults));
}

//  QString QDateTimePattern::serialize(const QDateTime &datetime) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK16QDateTimePattern9serializeERK9QDateTime(
    const QDateTimePattern *self,
    const QDateTime *datetime) {
  return new QString(self->serialize(*datetime));
}

//  QDateTimePattern QDateTimePattern::fromQtFormat(QStringView format)
extern "C" Q_DECL_EXPORT
QDateTimePattern *ritual_ZN16QDateTimePattern12fromQtFormatE11QStringView(
    const QString *format) {
  return new QDateTimePattern(
      QDateTimePattern::fromQtFormat(
          QStringView(*format)));
}

//  QDateTimePattern QDateTimePattern::forLocale(const QLocale &locale,
//      QLocale::FormatType format)
extern "C" Q_DECL_EXPORT
QDateTimePattern *ritual_ZN16QDateTimePattern9forLocaleERK7QLocaleNS0_10FormatTypeE(
    const QLocale *locale,
    QLocale::FormatType format) {
  return new QDateTimePattern(QDateTimePattern::forLocale(*locale, format));
}

//  QDateTimePattern::~QDateTimePattern()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QDateTimePatternD1Ev(QDateTimePattern *self) {
  delete self;
}

//  a std::optional<int> a ritual of QDateTimePattern gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QDateTimePattern__std_optional_int(
    std::optional<int> *self) {
  delete self;
}

//  a QtTemporalPattern::ParseResult<QDateTime> a ritual of QDateTimePattern
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QDateTimePattern__QtTemporalPattern_ParseResult_QDateTime(
    QtTemporalPattern::ParseResult<QDateTime> *self) {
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

//  QDateTimePattern::QDateTimePattern(const QDateTimePattern &other)
extern "C" Q_DECL_EXPORT
QDateTimePattern *ritual_ZN16QDateTimePatternC1ERKS_(
    const QDateTimePattern *other) {
  return new QDateTimePattern(*other);
}

//  reads the data member QList<Field> QDateTimePattern::m_fields
extern "C" Q_DECL_EXPORT
QList<QtTemporalPattern::TemporalField> *ritual_get_16QDateTimePattern8m_fields(
    QDateTimePattern *self) {
  return &self->m_fields;
}

//  writes the data member QList<Field> QDateTimePattern::m_fields
extern "C" Q_DECL_EXPORT
void ritual_set_16QDateTimePattern8m_fields(
    QDateTimePattern *self,
    const QList<QtTemporalPattern::TemporalField> *value) {
  self->m_fields = *value;
}

//  reads the data member QLocale QDateTimePattern::m_locale
extern "C" Q_DECL_EXPORT
QLocale *ritual_get_16QDateTimePattern8m_locale(QDateTimePattern *self) {
  return &self->m_locale;
}

//  writes the data member QLocale QDateTimePattern::m_locale
extern "C" Q_DECL_EXPORT
void ritual_set_16QDateTimePattern8m_locale(
    QDateTimePattern *self,
    const QLocale *value) {
  self->m_locale = *value;
}

//  reads the data member QCalendar QDateTimePattern::m_calendar
extern "C" Q_DECL_EXPORT
QCalendar *ritual_get_16QDateTimePattern10m_calendar(
    QDateTimePattern *self) {
  return &self->m_calendar;
}

//  writes the data member QCalendar QDateTimePattern::m_calendar
extern "C" Q_DECL_EXPORT
void ritual_set_16QDateTimePattern10m_calendar(
    QDateTimePattern *self,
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

//  reads the data member std::optional<int> QDateTimePattern::m_baseYear
extern "C" Q_DECL_EXPORT
long long *ritual_get_16QDateTimePattern10m_baseYear(
    QDateTimePattern *self) {
  static thread_local long long held;
  return [](const std::optional<int> &given) -> long long * {
    if (!given) return nullptr;
    held = static_cast<long long>(*given);
    return &held;
  }(self->m_baseYear);
}

//  writes the data member std::optional<int> QDateTimePattern::m_baseYear
extern "C" Q_DECL_EXPORT
void ritual_set_16QDateTimePattern10m_baseYear(
    QDateTimePattern *self,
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

//  the QMetaType of QDateTimePattern, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDateTimePattern() {
  return new QMetaType(QMetaType::fromType<QDateTimePattern>());
}

#endif  // QT_CONFIG(datestring)
#endif  // QT_CONFIG(datestring)
