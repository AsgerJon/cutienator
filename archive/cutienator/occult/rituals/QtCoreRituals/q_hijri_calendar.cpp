//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qhijricalendar_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(hijricalendar)
#if QT_CONFIG(hijricalendar)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qhijricalendar_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qcalendar.h>
#include <QtCore/qlocale.h>
#include <cstring>

//  Only a class built on QHijriCalendar may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQHijriCalendar : QHijriCalendar {
  using QHijriCalendar::localeMonthIndexData;
  using QHijriCalendar::localeMonthData;
};

//  A QHijriCalendar that Python can take functions over in. Every QHijriCalendar
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(hijricalendar)
typedef int (*CuteQHijriCalendarCall0)(const void *, int, int, int *);
#endif  // QT_CONFIG(hijricalendar)
#if QT_CONFIG(hijricalendar)
typedef int (*CuteQHijriCalendarCall1)(const void *, int *);
#endif  // QT_CONFIG(hijricalendar)
#if QT_CONFIG(hijricalendar)
typedef int (*CuteQHijriCalendarCall2)(const void *, int, int *);
#endif  // QT_CONFIG(hijricalendar)
#if QT_CONFIG(hijricalendar)
typedef bool (*CuteQHijriCalendarCall3)(const void *, int *);
#endif  // QT_CONFIG(hijricalendar)
#if QT_CONFIG(hijricalendar)
typedef bool (*CuteQHijriCalendarCall4)(const void *, int *);
#endif  // QT_CONFIG(hijricalendar)
#if QT_CONFIG(hijricalendar)
typedef bool (*CuteQHijriCalendarCall5)(const void *, int *);
#endif  // QT_CONFIG(hijricalendar)
#if QT_CONFIG(hijricalendar)
typedef void * (*CuteQHijriCalendarCall6)(const void *, int *);
#endif  // QT_CONFIG(hijricalendar)
#if QT_CONFIG(hijricalendar)
typedef void * (*CuteQHijriCalendarCall7)(const void *, int *);
#endif  // QT_CONFIG(hijricalendar)
typedef QString * (*CuteQHijriCalendarCall8)(const void *, int *);
typedef int (*CuteQHijriCalendarCall9)(const void *, int, int *);
typedef bool (*CuteQHijriCalendarCall10)(const void *, int, int, int, int *);
typedef bool (*CuteQHijriCalendarCall11)(const void *, int, int *);
typedef bool (*CuteQHijriCalendarCall12)(const void *, int *);
typedef bool (*CuteQHijriCalendarCall13)(const void *, int *);
typedef int (*CuteQHijriCalendarCall14)(const void *, int *);
typedef int (*CuteQHijriCalendarCall15)(const void *, int *);
typedef bool (*CuteQHijriCalendarCall16)(const void *, int, int, int, qint64 *, int *);
typedef const QCalendar::YearMonthDay * (*CuteQHijriCalendarCall17)(const void *, qint64, int *);
typedef int (*CuteQHijriCalendarCall18)(const void *, qint64, int *);
typedef qint64 (*CuteQHijriCalendarCall19)(const void *, const QCalendar::YearMonthDay *, int, int *);
typedef QString * (*CuteQHijriCalendarCall20)(const void *, const QLocale *, int, int, int, int *);
typedef QString * (*CuteQHijriCalendarCall21)(const void *, const QLocale *, int, int, int, int *);
typedef QString * (*CuteQHijriCalendarCall22)(const void *, const QLocale *, int, int, int *);
typedef QString * (*CuteQHijriCalendarCall23)(const void *, const QLocale *, int, int, int *);
class CuteQHijriCalendar : public QHijriCalendar {
public:
  using QHijriCalendar::QHijriCalendar;
  void *taken[24] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(hijricalendar)
    if (!std::strcmp(key, "_ZNK16QCalendarBackend11daysInMonthEii")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(hijricalendar)
#if QT_CONFIG(hijricalendar)
    if (!std::strcmp(key, "_ZNK16QCalendarBackend18maximumDaysInMonthEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(hijricalendar)
#if QT_CONFIG(hijricalendar)
    if (!std::strcmp(key, "_ZNK16QCalendarBackend10daysInYearEi")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(hijricalendar)
#if QT_CONFIG(hijricalendar)
    if (!std::strcmp(key, "_ZNK16QCalendarBackend7isLunarEv")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(hijricalendar)
#if QT_CONFIG(hijricalendar)
    if (!std::strcmp(key, "_ZNK16QCalendarBackend11isLuniSolarEv")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(hijricalendar)
#if QT_CONFIG(hijricalendar)
    if (!std::strcmp(key, "_ZNK16QCalendarBackend7isSolarEv")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(hijricalendar)
#if QT_CONFIG(hijricalendar)
    if (!std::strcmp(key, "_ZNK16QCalendarBackend20localeMonthIndexDataEv")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(hijricalendar)
#if QT_CONFIG(hijricalendar)
    if (!std::strcmp(key, "_ZNK16QCalendarBackend15localeMonthDataEv")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(hijricalendar)
    if (!std::strcmp(key, "_ZNK16QCalendarBackend4nameEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend12monthsInYearEi")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend11isDateValidEiii")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend10isLeapYearEi")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend11isProlepticEv")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend11hasYearZeroEv")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend18minimumDaysInMonthEv")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend19maximumMonthsInYearEv")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend15dateToJulianDayEiiiPx")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend15julianDayToDateEx")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend9dayOfWeekEx")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend21matchCenturyToWeekdayERKN9QCalendar12YearMonthDayEi")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend9monthNameERK7QLocaleiiNS0_10FormatTypeE")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend19standaloneMonthNameERK7QLocaleiiNS0_10FormatTypeE")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend11weekDayNameERK7QLocaleiNS0_10FormatTypeE")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend21standaloneWeekDayNameERK7QLocaleiNS0_10FormatTypeE")) {
      taken[23] = call;
      return true;
    }
    return false;
  }

#if QT_CONFIG(hijricalendar)
  //  int QHijriCalendar::daysInMonth(int month, int year) const
  int daysInMonth(int month, int year) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQHijriCalendarCall0 cuteCall = reinterpret_cast<CuteQHijriCalendarCall0>(taken[0]);
      int cuteGiven = cuteCall(this, month, year, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QHijriCalendar::daysInMonth(month, year);
  }
#endif  // QT_CONFIG(hijricalendar)

#if QT_CONFIG(hijricalendar)
  //  int QHijriCalendar::maximumDaysInMonth() const
  int maximumDaysInMonth() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQHijriCalendarCall1 cuteCall = reinterpret_cast<CuteQHijriCalendarCall1>(taken[1]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QHijriCalendar::maximumDaysInMonth();
  }
#endif  // QT_CONFIG(hijricalendar)

#if QT_CONFIG(hijricalendar)
  //  int QHijriCalendar::daysInYear(int year) const
  int daysInYear(int year) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQHijriCalendarCall2 cuteCall = reinterpret_cast<CuteQHijriCalendarCall2>(taken[2]);
      int cuteGiven = cuteCall(this, year, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QHijriCalendar::daysInYear(year);
  }
#endif  // QT_CONFIG(hijricalendar)

#if QT_CONFIG(hijricalendar)
  //  bool QHijriCalendar::isLunar() const
  bool isLunar() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQHijriCalendarCall3 cuteCall = reinterpret_cast<CuteQHijriCalendarCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QHijriCalendar::isLunar();
  }
#endif  // QT_CONFIG(hijricalendar)

#if QT_CONFIG(hijricalendar)
  //  bool QHijriCalendar::isLuniSolar() const
  bool isLuniSolar() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQHijriCalendarCall4 cuteCall = reinterpret_cast<CuteQHijriCalendarCall4>(taken[4]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QHijriCalendar::isLuniSolar();
  }
#endif  // QT_CONFIG(hijricalendar)

#if QT_CONFIG(hijricalendar)
  //  bool QHijriCalendar::isSolar() const
  bool isSolar() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQHijriCalendarCall5 cuteCall = reinterpret_cast<CuteQHijriCalendarCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QHijriCalendar::isSolar();
  }
#endif  // QT_CONFIG(hijricalendar)

#if QT_CONFIG(hijricalendar)
  //  const QCalendarLocale *QHijriCalendar::localeMonthIndexData() const
  const QCalendarLocale *localeMonthIndexData() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQHijriCalendarCall6 cuteCall = reinterpret_cast<CuteQHijriCalendarCall6>(taken[6]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<const QCalendarLocale *>(cuteGiven);
    }
    return QHijriCalendar::localeMonthIndexData();
  }
#endif  // QT_CONFIG(hijricalendar)

#if QT_CONFIG(hijricalendar)
  //  const char16_t *QHijriCalendar::localeMonthData() const
  const char16_t *localeMonthData() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQHijriCalendarCall7 cuteCall = reinterpret_cast<CuteQHijriCalendarCall7>(taken[7]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<const char16_t *>(cuteGiven);
    }
    return QHijriCalendar::localeMonthData();
  }
#endif  // QT_CONFIG(hijricalendar)

  //  QString QCalendarBackend::name() const
  QString name() const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQHijriCalendarCall8 cuteCall = reinterpret_cast<CuteQHijriCalendarCall8>(taken[8]);
      QString * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QString();
  }

  //  int QCalendarBackend::monthsInYear(int year) const
  int monthsInYear(int year) const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQHijriCalendarCall9 cuteCall = reinterpret_cast<CuteQHijriCalendarCall9>(taken[9]);
      int cuteGiven = cuteCall(this, year, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QCalendarBackend::monthsInYear(year);
  }

  //  bool QCalendarBackend::isDateValid(int year, int month, int day)
  //      const
  bool isDateValid(int year, int month, int day) const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQHijriCalendarCall10 cuteCall = reinterpret_cast<CuteQHijriCalendarCall10>(taken[10]);
      bool cuteGiven = cuteCall(this, year, month, day, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QCalendarBackend::isDateValid(year, month, day);
  }

  //  bool QCalendarBackend::isLeapYear(int year) const
  bool isLeapYear(int year) const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQHijriCalendarCall11 cuteCall = reinterpret_cast<CuteQHijriCalendarCall11>(taken[11]);
      bool cuteGiven = cuteCall(this, year, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  bool QCalendarBackend::isProleptic() const
  bool isProleptic() const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQHijriCalendarCall12 cuteCall = reinterpret_cast<CuteQHijriCalendarCall12>(taken[12]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QCalendarBackend::isProleptic();
  }

  //  bool QCalendarBackend::hasYearZero() const
  bool hasYearZero() const override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQHijriCalendarCall13 cuteCall = reinterpret_cast<CuteQHijriCalendarCall13>(taken[13]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QCalendarBackend::hasYearZero();
  }

  //  int QCalendarBackend::minimumDaysInMonth() const
  int minimumDaysInMonth() const override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQHijriCalendarCall14 cuteCall = reinterpret_cast<CuteQHijriCalendarCall14>(taken[14]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QCalendarBackend::minimumDaysInMonth();
  }

  //  int QCalendarBackend::maximumMonthsInYear() const
  int maximumMonthsInYear() const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQHijriCalendarCall15 cuteCall = reinterpret_cast<CuteQHijriCalendarCall15>(taken[15]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QCalendarBackend::maximumMonthsInYear();
  }

  //  bool QCalendarBackend::dateToJulianDay(int year, int month, int day,
  //      qint64 *jd) const
  bool dateToJulianDay(
      int year,
      int month,
      int day,
      qint64 *jd) const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQHijriCalendarCall16 cuteCall = reinterpret_cast<CuteQHijriCalendarCall16>(taken[16]);
      bool cuteGiven = cuteCall(this, year, month, day, jd, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  QCalendar::YearMonthDay QCalendarBackend::julianDayToDate(qint64 jd)
  //      const
  QCalendar::YearMonthDay julianDayToDate(qint64 jd) const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQHijriCalendarCall17 cuteCall = reinterpret_cast<CuteQHijriCalendarCall17>(taken[17]);
      const QCalendar::YearMonthDay * cuteGiven = cuteCall(this, jd, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QCalendar::YearMonthDay();
  }

  //  int QCalendarBackend::dayOfWeek(qint64 jd) const
  int dayOfWeek(qint64 jd) const override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQHijriCalendarCall18 cuteCall = reinterpret_cast<CuteQHijriCalendarCall18>(taken[18]);
      int cuteGiven = cuteCall(this, jd, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QCalendarBackend::dayOfWeek(jd);
  }

  //  qint64 QCalendarBackend::matchCenturyToWeekday(const
  //      QCalendar::YearMonthDay &parts, int dow) const
  qint64 matchCenturyToWeekday(
      const QCalendar::YearMonthDay &parts,
      int dow) const override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQHijriCalendarCall19 cuteCall = reinterpret_cast<CuteQHijriCalendarCall19>(taken[19]);
      qint64 cuteGiven = cuteCall(this, &parts, dow, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QCalendarBackend::matchCenturyToWeekday(parts, dow);
  }

  //  QString QCalendarBackend::monthName(const QLocale &locale, int month,
  //      int year, QLocale::FormatType format) const
  QString monthName(
      const QLocale &locale,
      int month,
      int year,
      QLocale::FormatType format) const override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQHijriCalendarCall20 cuteCall = reinterpret_cast<CuteQHijriCalendarCall20>(taken[20]);
      QString * cuteGiven = cuteCall(this, &locale, month, year, static_cast<int>(format), &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QCalendarBackend::monthName(locale, month, year, format);
  }

  //  QString QCalendarBackend::standaloneMonthName(const QLocale &locale,
  //      int month, int year, QLocale::FormatType format) const
  QString standaloneMonthName(
      const QLocale &locale,
      int month,
      int year,
      QLocale::FormatType format) const override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQHijriCalendarCall21 cuteCall = reinterpret_cast<CuteQHijriCalendarCall21>(taken[21]);
      QString * cuteGiven = cuteCall(this, &locale, month, year, static_cast<int>(format), &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QCalendarBackend::standaloneMonthName(locale, month, year, format);
  }

  //  QString QCalendarBackend::weekDayName(const QLocale &locale, int day,
  //      QLocale::FormatType format) const
  QString weekDayName(
      const QLocale &locale,
      int day,
      QLocale::FormatType format) const override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQHijriCalendarCall22 cuteCall = reinterpret_cast<CuteQHijriCalendarCall22>(taken[22]);
      QString * cuteGiven = cuteCall(this, &locale, day, static_cast<int>(format), &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QCalendarBackend::weekDayName(locale, day, format);
  }

  //  QString QCalendarBackend::standaloneWeekDayName(const QLocale
  //      &locale, int day, QLocale::FormatType format) const
  QString standaloneWeekDayName(
      const QLocale &locale,
      int day,
      QLocale::FormatType format) const override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQHijriCalendarCall23 cuteCall = reinterpret_cast<CuteQHijriCalendarCall23>(taken[23]);
      QString * cuteGiven = cuteCall(this, &locale, day, static_cast<int>(format), &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QCalendarBackend::standaloneWeekDayName(locale, day, format);
  }
};

//  int QHijriCalendar::daysInMonth(int month, int year) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QHijriCalendar11daysInMonthEii(
    const QHijriCalendar *self,
    int month,
    int year) {
  return self->daysInMonth(month, year);
}

//  int QHijriCalendar::maximumDaysInMonth() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QHijriCalendar18maximumDaysInMonthEv(
    const QHijriCalendar *self) {
  return self->maximumDaysInMonth();
}

//  int QHijriCalendar::daysInYear(int year) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QHijriCalendar10daysInYearEi(
    const QHijriCalendar *self,
    int year) {
  return self->daysInYear(year);
}

//  bool QHijriCalendar::isLunar() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QHijriCalendar7isLunarEv(const QHijriCalendar *self) {
  return self->isLunar();
}

//  bool QHijriCalendar::isLuniSolar() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QHijriCalendar11isLuniSolarEv(const QHijriCalendar *self) {
  return self->isLuniSolar();
}

//  bool QHijriCalendar::isSolar() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QHijriCalendar7isSolarEv(const QHijriCalendar *self) {
  return self->isSolar();
}

//  const QCalendarLocale *QHijriCalendar::localeMonthIndexData() const
extern "C" Q_DECL_EXPORT
const QCalendarLocale *ritual_ZNK14QHijriCalendar20localeMonthIndexDataEv(
    const QHijriCalendar *self) {
  return self->localeMonthIndexData();
}

//  const char16_t *QHijriCalendar::localeMonthData() const
extern "C" Q_DECL_EXPORT
const char16_t *ritual_ZNK14QHijriCalendar15localeMonthDataEv(
    const QHijriCalendar *self) {
  return self->localeMonthData();
}

//  a Python function taken by a CuteQHijriCalendar, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QHijriCalendar(
    QHijriCalendar *self,
    const char *key,
    void *call) {
  return static_cast<CuteQHijriCalendar *>(self)->take(key, call);
}

//  int QHijriCalendar::daysInMonth(int month, int year) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK14QHijriCalendar11daysInMonthEii(
    const QHijriCalendar *self,
    int month,
    int year) {
  return self->QHijriCalendar::daysInMonth(month, year);
}

//  int QHijriCalendar::maximumDaysInMonth() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK14QHijriCalendar18maximumDaysInMonthEv(
    const QHijriCalendar *self) {
  return self->QHijriCalendar::maximumDaysInMonth();
}

//  int QHijriCalendar::daysInYear(int year) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK14QHijriCalendar10daysInYearEi(
    const QHijriCalendar *self,
    int year) {
  return self->QHijriCalendar::daysInYear(year);
}

//  bool QHijriCalendar::isLunar() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK14QHijriCalendar7isLunarEv(const QHijriCalendar *self) {
  return self->QHijriCalendar::isLunar();
}

//  bool QHijriCalendar::isLuniSolar() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK14QHijriCalendar11isLuniSolarEv(
    const QHijriCalendar *self) {
  return self->QHijriCalendar::isLuniSolar();
}

//  bool QHijriCalendar::isSolar() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK14QHijriCalendar7isSolarEv(const QHijriCalendar *self) {
  return self->QHijriCalendar::isSolar();
}

//  const QCalendarLocale *QHijriCalendar::localeMonthIndexData() const
extern "C" Q_DECL_EXPORT
const QCalendarLocale *ritual_own_ZNK14QHijriCalendar20localeMonthIndexDataEv(
    const QHijriCalendar *self) {
  return static_cast<const OwnQHijriCalendar *>(self)->OwnQHijriCalendar::localeMonthIndexData();
}

//  const char16_t *QHijriCalendar::localeMonthData() const
extern "C" Q_DECL_EXPORT
const char16_t *ritual_own_ZNK14QHijriCalendar15localeMonthDataEv(
    const QHijriCalendar *self) {
  return static_cast<const OwnQHijriCalendar *>(self)->OwnQHijriCalendar::localeMonthData();
}

#endif  // QT_CONFIG(hijricalendar)
#endif  // QT_CONFIG(hijricalendar)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(hijricalendar)
#if QT_CONFIG(hijricalendar)

//  QHijriCalendar::QHijriCalendar()
extern "C" Q_DECL_EXPORT
QHijriCalendar *ritual_ZN14QHijriCalendarC1Ev() {
  return new CuteQHijriCalendar();
}

//  the QMetaType of QHijriCalendar, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHijriCalendar() {
  return new QMetaType(QMetaType::fromType<QHijriCalendar>());
}

#endif  // QT_CONFIG(hijricalendar)
#endif  // QT_CONFIG(hijricalendar)
