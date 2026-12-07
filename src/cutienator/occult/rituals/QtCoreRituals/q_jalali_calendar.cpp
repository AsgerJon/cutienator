//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qjalalicalendar_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(jalalicalendar)
#if QT_CONFIG(jalalicalendar)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qjalalicalendar_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qcalendar.h>
#include <QtCore/qlocale.h>
#include <QtCore/qlist.h>
#include <cstring>

//  Only a class built on QJalaliCalendar may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQJalaliCalendar : QJalaliCalendar {
  using QJalaliCalendar::localeMonthIndexData;
  using QJalaliCalendar::localeMonthData;
};

//  A QJalaliCalendar that Python can take functions over in. Every QJalaliCalendar
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(jalalicalendar)
typedef QString * (*CuteQJalaliCalendarCall0)(const void *, int *);
#endif  // QT_CONFIG(jalalicalendar)
#if QT_CONFIG(jalalicalendar)
typedef int (*CuteQJalaliCalendarCall1)(const void *, int, int, int *);
#endif  // QT_CONFIG(jalalicalendar)
#if QT_CONFIG(jalalicalendar)
typedef bool (*CuteQJalaliCalendarCall2)(const void *, int, int *);
#endif  // QT_CONFIG(jalalicalendar)
#if QT_CONFIG(jalalicalendar)
typedef bool (*CuteQJalaliCalendarCall3)(const void *, int *);
#endif  // QT_CONFIG(jalalicalendar)
#if QT_CONFIG(jalalicalendar)
typedef bool (*CuteQJalaliCalendarCall4)(const void *, int *);
#endif  // QT_CONFIG(jalalicalendar)
#if QT_CONFIG(jalalicalendar)
typedef bool (*CuteQJalaliCalendarCall5)(const void *, int *);
#endif  // QT_CONFIG(jalalicalendar)
#if QT_CONFIG(jalalicalendar)
typedef bool (*CuteQJalaliCalendarCall6)(const void *, int, int, int, qint64 *, int *);
#endif  // QT_CONFIG(jalalicalendar)
#if QT_CONFIG(jalalicalendar)
typedef const QCalendar::YearMonthDay * (*CuteQJalaliCalendarCall7)(const void *, qint64, int *);
#endif  // QT_CONFIG(jalalicalendar)
#if QT_CONFIG(jalalicalendar)
typedef void * (*CuteQJalaliCalendarCall8)(const void *, int *);
#endif  // QT_CONFIG(jalalicalendar)
#if QT_CONFIG(jalalicalendar)
typedef void * (*CuteQJalaliCalendarCall9)(const void *, int *);
#endif  // QT_CONFIG(jalalicalendar)
typedef int (*CuteQJalaliCalendarCall10)(const void *, int, int *);
typedef int (*CuteQJalaliCalendarCall11)(const void *, int, int *);
typedef bool (*CuteQJalaliCalendarCall12)(const void *, int, int, int, int *);
typedef bool (*CuteQJalaliCalendarCall13)(const void *, int *);
typedef bool (*CuteQJalaliCalendarCall14)(const void *, int *);
typedef int (*CuteQJalaliCalendarCall15)(const void *, int *);
typedef int (*CuteQJalaliCalendarCall16)(const void *, int *);
typedef int (*CuteQJalaliCalendarCall17)(const void *, int *);
typedef int (*CuteQJalaliCalendarCall18)(const void *, qint64, int *);
typedef qint64 (*CuteQJalaliCalendarCall19)(const void *, const QCalendar::YearMonthDay *, int, int *);
typedef QString * (*CuteQJalaliCalendarCall20)(const void *, const QLocale *, int, int, int, int *);
typedef QString * (*CuteQJalaliCalendarCall21)(const void *, const QLocale *, int, int, int, int *);
typedef QString * (*CuteQJalaliCalendarCall22)(const void *, const QLocale *, int, int, int *);
typedef QString * (*CuteQJalaliCalendarCall23)(const void *, const QLocale *, int, int, int *);
class CuteQJalaliCalendar : public QJalaliCalendar {
public:
  using QJalaliCalendar::QJalaliCalendar;
  void *taken[24] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(jalalicalendar)
    if (!std::strcmp(key, "_ZNK16QCalendarBackend4nameEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(jalalicalendar)
#if QT_CONFIG(jalalicalendar)
    if (!std::strcmp(key, "_ZNK16QCalendarBackend11daysInMonthEii")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(jalalicalendar)
#if QT_CONFIG(jalalicalendar)
    if (!std::strcmp(key, "_ZNK16QCalendarBackend10isLeapYearEi")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(jalalicalendar)
#if QT_CONFIG(jalalicalendar)
    if (!std::strcmp(key, "_ZNK16QCalendarBackend7isLunarEv")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(jalalicalendar)
#if QT_CONFIG(jalalicalendar)
    if (!std::strcmp(key, "_ZNK16QCalendarBackend11isLuniSolarEv")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(jalalicalendar)
#if QT_CONFIG(jalalicalendar)
    if (!std::strcmp(key, "_ZNK16QCalendarBackend7isSolarEv")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(jalalicalendar)
#if QT_CONFIG(jalalicalendar)
    if (!std::strcmp(key, "_ZNK16QCalendarBackend15dateToJulianDayEiiiPx")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(jalalicalendar)
#if QT_CONFIG(jalalicalendar)
    if (!std::strcmp(key, "_ZNK16QCalendarBackend15julianDayToDateEx")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(jalalicalendar)
#if QT_CONFIG(jalalicalendar)
    if (!std::strcmp(key, "_ZNK16QCalendarBackend20localeMonthIndexDataEv")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(jalalicalendar)
#if QT_CONFIG(jalalicalendar)
    if (!std::strcmp(key, "_ZNK16QCalendarBackend15localeMonthDataEv")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(jalalicalendar)
    if (!std::strcmp(key, "_ZNK16QCalendarBackend10daysInYearEi")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend12monthsInYearEi")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend11isDateValidEiii")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend11isProlepticEv")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend11hasYearZeroEv")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend18maximumDaysInMonthEv")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend18minimumDaysInMonthEv")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend19maximumMonthsInYearEv")) {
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

#if QT_CONFIG(jalalicalendar)
  //  QString QJalaliCalendar::name() const
  QString name() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQJalaliCalendarCall0 cuteCall = reinterpret_cast<CuteQJalaliCalendarCall0>(taken[0]);
      QString * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QJalaliCalendar::name();
  }
#endif  // QT_CONFIG(jalalicalendar)

#if QT_CONFIG(jalalicalendar)
  //  int QJalaliCalendar::daysInMonth(int month, int year) const
  int daysInMonth(int month, int year) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQJalaliCalendarCall1 cuteCall = reinterpret_cast<CuteQJalaliCalendarCall1>(taken[1]);
      int cuteGiven = cuteCall(this, month, year, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QJalaliCalendar::daysInMonth(month, year);
  }
#endif  // QT_CONFIG(jalalicalendar)

#if QT_CONFIG(jalalicalendar)
  //  bool QJalaliCalendar::isLeapYear(int year) const
  bool isLeapYear(int year) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQJalaliCalendarCall2 cuteCall = reinterpret_cast<CuteQJalaliCalendarCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, year, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QJalaliCalendar::isLeapYear(year);
  }
#endif  // QT_CONFIG(jalalicalendar)

#if QT_CONFIG(jalalicalendar)
  //  bool QJalaliCalendar::isLunar() const
  bool isLunar() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQJalaliCalendarCall3 cuteCall = reinterpret_cast<CuteQJalaliCalendarCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QJalaliCalendar::isLunar();
  }
#endif  // QT_CONFIG(jalalicalendar)

#if QT_CONFIG(jalalicalendar)
  //  bool QJalaliCalendar::isLuniSolar() const
  bool isLuniSolar() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQJalaliCalendarCall4 cuteCall = reinterpret_cast<CuteQJalaliCalendarCall4>(taken[4]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QJalaliCalendar::isLuniSolar();
  }
#endif  // QT_CONFIG(jalalicalendar)

#if QT_CONFIG(jalalicalendar)
  //  bool QJalaliCalendar::isSolar() const
  bool isSolar() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQJalaliCalendarCall5 cuteCall = reinterpret_cast<CuteQJalaliCalendarCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QJalaliCalendar::isSolar();
  }
#endif  // QT_CONFIG(jalalicalendar)

#if QT_CONFIG(jalalicalendar)
  //  bool QJalaliCalendar::dateToJulianDay(int year, int month, int day,
  //      qint64 *jd) const
  bool dateToJulianDay(
      int year,
      int month,
      int day,
      qint64 *jd) const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQJalaliCalendarCall6 cuteCall = reinterpret_cast<CuteQJalaliCalendarCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, year, month, day, jd, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QJalaliCalendar::dateToJulianDay(year, month, day, jd);
  }
#endif  // QT_CONFIG(jalalicalendar)

#if QT_CONFIG(jalalicalendar)
  //  QCalendar::YearMonthDay QJalaliCalendar::julianDayToDate(qint64 jd)
  //      const
  QCalendar::YearMonthDay julianDayToDate(qint64 jd) const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQJalaliCalendarCall7 cuteCall = reinterpret_cast<CuteQJalaliCalendarCall7>(taken[7]);
      const QCalendar::YearMonthDay * cuteGiven = cuteCall(this, jd, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QJalaliCalendar::julianDayToDate(jd);
  }
#endif  // QT_CONFIG(jalalicalendar)

#if QT_CONFIG(jalalicalendar)
  //  const QCalendarLocale *QJalaliCalendar::localeMonthIndexData() const
  const QCalendarLocale *localeMonthIndexData() const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQJalaliCalendarCall8 cuteCall = reinterpret_cast<CuteQJalaliCalendarCall8>(taken[8]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<const QCalendarLocale *>(cuteGiven);
    }
    return QJalaliCalendar::localeMonthIndexData();
  }
#endif  // QT_CONFIG(jalalicalendar)

#if QT_CONFIG(jalalicalendar)
  //  const char16_t *QJalaliCalendar::localeMonthData() const
  const char16_t *localeMonthData() const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQJalaliCalendarCall9 cuteCall = reinterpret_cast<CuteQJalaliCalendarCall9>(taken[9]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<const char16_t *>(cuteGiven);
    }
    return QJalaliCalendar::localeMonthData();
  }
#endif  // QT_CONFIG(jalalicalendar)

  //  int QCalendarBackend::daysInYear(int year) const
  int daysInYear(int year) const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQJalaliCalendarCall10 cuteCall = reinterpret_cast<CuteQJalaliCalendarCall10>(taken[10]);
      int cuteGiven = cuteCall(this, year, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QCalendarBackend::daysInYear(year);
  }

  //  int QCalendarBackend::monthsInYear(int year) const
  int monthsInYear(int year) const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQJalaliCalendarCall11 cuteCall = reinterpret_cast<CuteQJalaliCalendarCall11>(taken[11]);
      int cuteGiven = cuteCall(this, year, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QCalendarBackend::monthsInYear(year);
  }

  //  bool QCalendarBackend::isDateValid(int year, int month, int day)
  //      const
  bool isDateValid(int year, int month, int day) const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQJalaliCalendarCall12 cuteCall = reinterpret_cast<CuteQJalaliCalendarCall12>(taken[12]);
      bool cuteGiven = cuteCall(this, year, month, day, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QCalendarBackend::isDateValid(year, month, day);
  }

  //  bool QCalendarBackend::isProleptic() const
  bool isProleptic() const override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQJalaliCalendarCall13 cuteCall = reinterpret_cast<CuteQJalaliCalendarCall13>(taken[13]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QCalendarBackend::isProleptic();
  }

  //  bool QCalendarBackend::hasYearZero() const
  bool hasYearZero() const override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQJalaliCalendarCall14 cuteCall = reinterpret_cast<CuteQJalaliCalendarCall14>(taken[14]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QCalendarBackend::hasYearZero();
  }

  //  int QCalendarBackend::maximumDaysInMonth() const
  int maximumDaysInMonth() const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQJalaliCalendarCall15 cuteCall = reinterpret_cast<CuteQJalaliCalendarCall15>(taken[15]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QCalendarBackend::maximumDaysInMonth();
  }

  //  int QCalendarBackend::minimumDaysInMonth() const
  int minimumDaysInMonth() const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQJalaliCalendarCall16 cuteCall = reinterpret_cast<CuteQJalaliCalendarCall16>(taken[16]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QCalendarBackend::minimumDaysInMonth();
  }

  //  int QCalendarBackend::maximumMonthsInYear() const
  int maximumMonthsInYear() const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQJalaliCalendarCall17 cuteCall = reinterpret_cast<CuteQJalaliCalendarCall17>(taken[17]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QCalendarBackend::maximumMonthsInYear();
  }

  //  int QCalendarBackend::dayOfWeek(qint64 jd) const
  int dayOfWeek(qint64 jd) const override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQJalaliCalendarCall18 cuteCall = reinterpret_cast<CuteQJalaliCalendarCall18>(taken[18]);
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
      CuteQJalaliCalendarCall19 cuteCall = reinterpret_cast<CuteQJalaliCalendarCall19>(taken[19]);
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
      CuteQJalaliCalendarCall20 cuteCall = reinterpret_cast<CuteQJalaliCalendarCall20>(taken[20]);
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
      CuteQJalaliCalendarCall21 cuteCall = reinterpret_cast<CuteQJalaliCalendarCall21>(taken[21]);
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
      CuteQJalaliCalendarCall22 cuteCall = reinterpret_cast<CuteQJalaliCalendarCall22>(taken[22]);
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
      CuteQJalaliCalendarCall23 cuteCall = reinterpret_cast<CuteQJalaliCalendarCall23>(taken[23]);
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

//  QString QJalaliCalendar::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QJalaliCalendar4nameEv(const QJalaliCalendar *self) {
  return new QString(self->name());
}

//  QStringList QJalaliCalendar::nameList()
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZN15QJalaliCalendar8nameListEv() {
  return new QList<QString>(QJalaliCalendar::nameList());
}

//  int QJalaliCalendar::daysInMonth(int month, int year) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QJalaliCalendar11daysInMonthEii(
    const QJalaliCalendar *self,
    int month,
    int year) {
  return self->daysInMonth(month, year);
}

//  bool QJalaliCalendar::isLeapYear(int year) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QJalaliCalendar10isLeapYearEi(
    const QJalaliCalendar *self,
    int year) {
  return self->isLeapYear(year);
}

//  bool QJalaliCalendar::isLunar() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QJalaliCalendar7isLunarEv(const QJalaliCalendar *self) {
  return self->isLunar();
}

//  bool QJalaliCalendar::isLuniSolar() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QJalaliCalendar11isLuniSolarEv(
    const QJalaliCalendar *self) {
  return self->isLuniSolar();
}

//  bool QJalaliCalendar::isSolar() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QJalaliCalendar7isSolarEv(const QJalaliCalendar *self) {
  return self->isSolar();
}

//  bool QJalaliCalendar::dateToJulianDay(int year, int month, int day,
//      qint64 *jd) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QJalaliCalendar15dateToJulianDayEiiiPx(
    const QJalaliCalendar *self,
    int year,
    int month,
    int day,
    qint64 *jd) {
  return self->dateToJulianDay(year, month, day, jd);
}

//  QCalendar::YearMonthDay QJalaliCalendar::julianDayToDate(qint64 jd) const
extern "C" Q_DECL_EXPORT
QCalendar::YearMonthDay *ritual_ZNK15QJalaliCalendar15julianDayToDateEx(
    const QJalaliCalendar *self,
    qint64 jd) {
  return new QCalendar::YearMonthDay(self->julianDayToDate(jd));
}

//  const QCalendarLocale *QJalaliCalendar::localeMonthIndexData() const
extern "C" Q_DECL_EXPORT
const QCalendarLocale *ritual_ZNK15QJalaliCalendar20localeMonthIndexDataEv(
    const QJalaliCalendar *self) {
  return self->localeMonthIndexData();
}

//  const char16_t *QJalaliCalendar::localeMonthData() const
extern "C" Q_DECL_EXPORT
const char16_t *ritual_ZNK15QJalaliCalendar15localeMonthDataEv(
    const QJalaliCalendar *self) {
  return self->localeMonthData();
}

//  a Python function taken by a CuteQJalaliCalendar, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QJalaliCalendar(
    QJalaliCalendar *self,
    const char *key,
    void *call) {
  return static_cast<CuteQJalaliCalendar *>(self)->take(key, call);
}

//  QString QJalaliCalendar::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK15QJalaliCalendar4nameEv(
    const QJalaliCalendar *self) {
  return new QString(self->QJalaliCalendar::name());
}

//  int QJalaliCalendar::daysInMonth(int month, int year) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK15QJalaliCalendar11daysInMonthEii(
    const QJalaliCalendar *self,
    int month,
    int year) {
  return self->QJalaliCalendar::daysInMonth(month, year);
}

//  bool QJalaliCalendar::isLeapYear(int year) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK15QJalaliCalendar10isLeapYearEi(
    const QJalaliCalendar *self,
    int year) {
  return self->QJalaliCalendar::isLeapYear(year);
}

//  bool QJalaliCalendar::isLunar() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK15QJalaliCalendar7isLunarEv(const QJalaliCalendar *self) {
  return self->QJalaliCalendar::isLunar();
}

//  bool QJalaliCalendar::isLuniSolar() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK15QJalaliCalendar11isLuniSolarEv(
    const QJalaliCalendar *self) {
  return self->QJalaliCalendar::isLuniSolar();
}

//  bool QJalaliCalendar::isSolar() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK15QJalaliCalendar7isSolarEv(const QJalaliCalendar *self) {
  return self->QJalaliCalendar::isSolar();
}

//  QCalendar::YearMonthDay QJalaliCalendar::julianDayToDate(qint64 jd) const
extern "C" Q_DECL_EXPORT
QCalendar::YearMonthDay *ritual_own_ZNK15QJalaliCalendar15julianDayToDateEx(
    const QJalaliCalendar *self,
    qint64 jd) {
  return new QCalendar::YearMonthDay(
      self->QJalaliCalendar::julianDayToDate(
          jd));
}

//  const QCalendarLocale *QJalaliCalendar::localeMonthIndexData() const
extern "C" Q_DECL_EXPORT
const QCalendarLocale *ritual_own_ZNK15QJalaliCalendar20localeMonthIndexDataEv(
    const QJalaliCalendar *self) {
  return static_cast<const OwnQJalaliCalendar *>(self)->OwnQJalaliCalendar::localeMonthIndexData();
}

//  const char16_t *QJalaliCalendar::localeMonthData() const
extern "C" Q_DECL_EXPORT
const char16_t *ritual_own_ZNK15QJalaliCalendar15localeMonthDataEv(
    const QJalaliCalendar *self) {
  return static_cast<const OwnQJalaliCalendar *>(self)->OwnQJalaliCalendar::localeMonthData();
}

#endif  // QT_CONFIG(jalalicalendar)
#endif  // QT_CONFIG(jalalicalendar)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(jalalicalendar)
#if QT_CONFIG(jalalicalendar)

//  QJalaliCalendar::QJalaliCalendar()
extern "C" Q_DECL_EXPORT
QJalaliCalendar *ritual_ZN15QJalaliCalendarC1Ev() {
  return new CuteQJalaliCalendar();
}

#endif  // QT_CONFIG(jalalicalendar)
#endif  // QT_CONFIG(jalalicalendar)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(jalalicalendar)
#if QT_CONFIG(jalalicalendar)

//  bool QJalaliCalendar::dateToJulianDay(int year, int month, int day,
//      qint64 *jd) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK15QJalaliCalendar15dateToJulianDayEiiiPx(
    const QJalaliCalendar *self,
    int year,
    int month,
    int day,
    qint64 *jd) {
  return self->QJalaliCalendar::dateToJulianDay(year, month, day, jd);
}

//  the QMetaType of QJalaliCalendar, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QJalaliCalendar() {
  return new QMetaType(QMetaType::fromType<QJalaliCalendar>());
}

#endif  // QT_CONFIG(jalalicalendar)
#endif  // QT_CONFIG(jalalicalendar)
