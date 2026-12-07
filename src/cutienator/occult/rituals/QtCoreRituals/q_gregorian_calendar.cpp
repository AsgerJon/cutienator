//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qgregoriancalendar_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qgregoriancalendar_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qcalendar.h>
#include <QtCore/qdatetime.h>
#include <QtCore/qlocale.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <optional>

//  A QGregorianCalendar that Python can take functions over in. Every QGregorianCalendar
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef QString * (*CuteQGregorianCalendarCall0)(const void *, int *);
typedef bool (*CuteQGregorianCalendarCall1)(const void *, int, int *);
typedef bool (*CuteQGregorianCalendarCall2)(const void *, int, int, int, qint64 *, int *);
typedef const QCalendar::YearMonthDay * (*CuteQGregorianCalendarCall3)(const void *, qint64, int *);
typedef qint64 (*CuteQGregorianCalendarCall4)(const void *, const QCalendar::YearMonthDay *, int, int *);
typedef int (*CuteQGregorianCalendarCall5)(const void *, int, int, int *);
typedef int (*CuteQGregorianCalendarCall6)(const void *, int *);
typedef bool (*CuteQGregorianCalendarCall7)(const void *, int *);
typedef bool (*CuteQGregorianCalendarCall8)(const void *, int *);
typedef bool (*CuteQGregorianCalendarCall9)(const void *, int *);
typedef QString * (*CuteQGregorianCalendarCall10)(const void *, const QLocale *, int, int, int, int *);
typedef QString * (*CuteQGregorianCalendarCall11)(const void *, const QLocale *, int, int, int, int *);
typedef void * (*CuteQGregorianCalendarCall12)(const void *, int *);
typedef void * (*CuteQGregorianCalendarCall13)(const void *, int *);
typedef int (*CuteQGregorianCalendarCall14)(const void *, int, int *);
typedef int (*CuteQGregorianCalendarCall15)(const void *, int, int *);
typedef bool (*CuteQGregorianCalendarCall16)(const void *, int, int, int, int *);
typedef bool (*CuteQGregorianCalendarCall17)(const void *, int *);
typedef bool (*CuteQGregorianCalendarCall18)(const void *, int *);
typedef int (*CuteQGregorianCalendarCall19)(const void *, int *);
typedef int (*CuteQGregorianCalendarCall20)(const void *, int *);
typedef int (*CuteQGregorianCalendarCall21)(const void *, qint64, int *);
typedef QString * (*CuteQGregorianCalendarCall22)(const void *, const QLocale *, int, int, int *);
typedef QString * (*CuteQGregorianCalendarCall23)(const void *, const QLocale *, int, int, int *);
class CuteQGregorianCalendar : public QGregorianCalendar {
public:
  using QGregorianCalendar::QGregorianCalendar;
  void *taken[24] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK16QCalendarBackend4nameEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend10isLeapYearEi")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend15dateToJulianDayEiiiPx")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend15julianDayToDateEx")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend21matchCenturyToWeekdayERKN9QCalendar12YearMonthDayEi")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend11daysInMonthEii")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend18minimumDaysInMonthEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend7isLunarEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend11isLuniSolarEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend7isSolarEv")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend9monthNameERK7QLocaleiiNS0_10FormatTypeE")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend19standaloneMonthNameERK7QLocaleiiNS0_10FormatTypeE")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend20localeMonthIndexDataEv")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend15localeMonthDataEv")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend10daysInYearEi")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend12monthsInYearEi")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend11isDateValidEiii")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend11isProlepticEv")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend11hasYearZeroEv")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend18maximumDaysInMonthEv")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend19maximumMonthsInYearEv")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend9dayOfWeekEx")) {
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

  //  QString QGregorianCalendar::name() const
  QString name() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQGregorianCalendarCall0 cuteCall = reinterpret_cast<CuteQGregorianCalendarCall0>(taken[0]);
      QString * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QGregorianCalendar::name();
  }

  //  bool QGregorianCalendar::isLeapYear(int year) const
  bool isLeapYear(int year) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQGregorianCalendarCall1 cuteCall = reinterpret_cast<CuteQGregorianCalendarCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, year, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGregorianCalendar::isLeapYear(year);
  }

  //  bool QGregorianCalendar::dateToJulianDay(int year, int month, int
  //      day, qint64 *jd) const
  bool dateToJulianDay(
      int year,
      int month,
      int day,
      qint64 *jd) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQGregorianCalendarCall2 cuteCall = reinterpret_cast<CuteQGregorianCalendarCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, year, month, day, jd, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGregorianCalendar::dateToJulianDay(year, month, day, jd);
  }

  //  QCalendar::YearMonthDay QGregorianCalendar::julianDayToDate(qint64
  //      jd) const
  QCalendar::YearMonthDay julianDayToDate(qint64 jd) const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQGregorianCalendarCall3 cuteCall = reinterpret_cast<CuteQGregorianCalendarCall3>(taken[3]);
      const QCalendar::YearMonthDay * cuteGiven = cuteCall(this, jd, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGregorianCalendar::julianDayToDate(jd);
  }

  //  qint64 QGregorianCalendar::matchCenturyToWeekday(const
  //      QCalendar::YearMonthDay &parts, int dow) const
  qint64 matchCenturyToWeekday(
      const QCalendar::YearMonthDay &parts,
      int dow) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQGregorianCalendarCall4 cuteCall = reinterpret_cast<CuteQGregorianCalendarCall4>(taken[4]);
      qint64 cuteGiven = cuteCall(this, &parts, dow, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGregorianCalendar::matchCenturyToWeekday(parts, dow);
  }

  //  int QRomanCalendar::daysInMonth(int month, int year) const
  int daysInMonth(int month, int year) const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQGregorianCalendarCall5 cuteCall = reinterpret_cast<CuteQGregorianCalendarCall5>(taken[5]);
      int cuteGiven = cuteCall(this, month, year, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRomanCalendar::daysInMonth(month, year);
  }

  //  int QRomanCalendar::minimumDaysInMonth() const
  int minimumDaysInMonth() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQGregorianCalendarCall6 cuteCall = reinterpret_cast<CuteQGregorianCalendarCall6>(taken[6]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRomanCalendar::minimumDaysInMonth();
  }

  //  bool QRomanCalendar::isLunar() const
  bool isLunar() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQGregorianCalendarCall7 cuteCall = reinterpret_cast<CuteQGregorianCalendarCall7>(taken[7]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRomanCalendar::isLunar();
  }

  //  bool QRomanCalendar::isLuniSolar() const
  bool isLuniSolar() const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQGregorianCalendarCall8 cuteCall = reinterpret_cast<CuteQGregorianCalendarCall8>(taken[8]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRomanCalendar::isLuniSolar();
  }

  //  bool QRomanCalendar::isSolar() const
  bool isSolar() const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQGregorianCalendarCall9 cuteCall = reinterpret_cast<CuteQGregorianCalendarCall9>(taken[9]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRomanCalendar::isSolar();
  }

  //  QString QRomanCalendar::monthName(const QLocale &locale, int month,
  //      int year, QLocale::FormatType format) const
  QString monthName(
      const QLocale &locale,
      int month,
      int year,
      QLocale::FormatType format) const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQGregorianCalendarCall10 cuteCall = reinterpret_cast<CuteQGregorianCalendarCall10>(taken[10]);
      QString * cuteGiven = cuteCall(this, &locale, month, year, static_cast<int>(format), &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QRomanCalendar::monthName(locale, month, year, format);
  }

  //  QString QRomanCalendar::standaloneMonthName(const QLocale &locale,
  //      int month, int year, QLocale::FormatType format) const
  QString standaloneMonthName(
      const QLocale &locale,
      int month,
      int year,
      QLocale::FormatType format) const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQGregorianCalendarCall11 cuteCall = reinterpret_cast<CuteQGregorianCalendarCall11>(taken[11]);
      QString * cuteGiven = cuteCall(this, &locale, month, year, static_cast<int>(format), &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QRomanCalendar::standaloneMonthName(locale, month, year, format);
  }

  //  const QCalendarLocale *QRomanCalendar::localeMonthIndexData() const
  const QCalendarLocale *localeMonthIndexData() const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQGregorianCalendarCall12 cuteCall = reinterpret_cast<CuteQGregorianCalendarCall12>(taken[12]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<const QCalendarLocale *>(cuteGiven);
    }
    return QRomanCalendar::localeMonthIndexData();
  }

  //  const char16_t *QRomanCalendar::localeMonthData() const
  const char16_t *localeMonthData() const override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQGregorianCalendarCall13 cuteCall = reinterpret_cast<CuteQGregorianCalendarCall13>(taken[13]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<const char16_t *>(cuteGiven);
    }
    return QRomanCalendar::localeMonthData();
  }

  //  int QCalendarBackend::daysInYear(int year) const
  int daysInYear(int year) const override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQGregorianCalendarCall14 cuteCall = reinterpret_cast<CuteQGregorianCalendarCall14>(taken[14]);
      int cuteGiven = cuteCall(this, year, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QCalendarBackend::daysInYear(year);
  }

  //  int QCalendarBackend::monthsInYear(int year) const
  int monthsInYear(int year) const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQGregorianCalendarCall15 cuteCall = reinterpret_cast<CuteQGregorianCalendarCall15>(taken[15]);
      int cuteGiven = cuteCall(this, year, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QCalendarBackend::monthsInYear(year);
  }

  //  bool QCalendarBackend::isDateValid(int year, int month, int day)
  //      const
  bool isDateValid(int year, int month, int day) const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQGregorianCalendarCall16 cuteCall = reinterpret_cast<CuteQGregorianCalendarCall16>(taken[16]);
      bool cuteGiven = cuteCall(this, year, month, day, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QCalendarBackend::isDateValid(year, month, day);
  }

  //  bool QCalendarBackend::isProleptic() const
  bool isProleptic() const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQGregorianCalendarCall17 cuteCall = reinterpret_cast<CuteQGregorianCalendarCall17>(taken[17]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QCalendarBackend::isProleptic();
  }

  //  bool QCalendarBackend::hasYearZero() const
  bool hasYearZero() const override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQGregorianCalendarCall18 cuteCall = reinterpret_cast<CuteQGregorianCalendarCall18>(taken[18]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QCalendarBackend::hasYearZero();
  }

  //  int QCalendarBackend::maximumDaysInMonth() const
  int maximumDaysInMonth() const override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQGregorianCalendarCall19 cuteCall = reinterpret_cast<CuteQGregorianCalendarCall19>(taken[19]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QCalendarBackend::maximumDaysInMonth();
  }

  //  int QCalendarBackend::maximumMonthsInYear() const
  int maximumMonthsInYear() const override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQGregorianCalendarCall20 cuteCall = reinterpret_cast<CuteQGregorianCalendarCall20>(taken[20]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QCalendarBackend::maximumMonthsInYear();
  }

  //  int QCalendarBackend::dayOfWeek(qint64 jd) const
  int dayOfWeek(qint64 jd) const override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQGregorianCalendarCall21 cuteCall = reinterpret_cast<CuteQGregorianCalendarCall21>(taken[21]);
      int cuteGiven = cuteCall(this, jd, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QCalendarBackend::dayOfWeek(jd);
  }

  //  QString QCalendarBackend::weekDayName(const QLocale &locale, int day,
  //      QLocale::FormatType format) const
  QString weekDayName(
      const QLocale &locale,
      int day,
      QLocale::FormatType format) const override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQGregorianCalendarCall22 cuteCall = reinterpret_cast<CuteQGregorianCalendarCall22>(taken[22]);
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
      CuteQGregorianCalendarCall23 cuteCall = reinterpret_cast<CuteQGregorianCalendarCall23>(taken[23]);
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

//  QString QGregorianCalendar::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18QGregorianCalendar4nameEv(
    const QGregorianCalendar *self) {
  return new QString(self->name());
}

//  QStringList QGregorianCalendar::nameList()
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZN18QGregorianCalendar8nameListEv() {
  return new QList<QString>(QGregorianCalendar::nameList());
}

//  bool QGregorianCalendar::isLeapYear(int year) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QGregorianCalendar10isLeapYearEi(
    const QGregorianCalendar *self,
    int year) {
  return self->isLeapYear(year);
}

//  bool QGregorianCalendar::dateToJulianDay(int year, int month, int day,
//      qint64 *jd) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QGregorianCalendar15dateToJulianDayEiiiPx(
    const QGregorianCalendar *self,
    int year,
    int month,
    int day,
    qint64 *jd) {
  return self->dateToJulianDay(year, month, day, jd);
}

//  QCalendar::YearMonthDay QGregorianCalendar::julianDayToDate(qint64 jd)
//      const
extern "C" Q_DECL_EXPORT
QCalendar::YearMonthDay *ritual_ZNK18QGregorianCalendar15julianDayToDateEx(
    const QGregorianCalendar *self,
    qint64 jd) {
  return new QCalendar::YearMonthDay(self->julianDayToDate(jd));
}

//  qint64 QGregorianCalendar::matchCenturyToWeekday(const
//      QCalendar::YearMonthDay &parts, int dow) const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK18QGregorianCalendar21matchCenturyToWeekdayERKN9QCalendar12YearMonthDayEi(
    const QGregorianCalendar *self,
    const QCalendar::YearMonthDay *parts,
    int dow) {
  return self->matchCenturyToWeekday(*parts, dow);
}

//  int QGregorianCalendar::weekDayOfJulian(qint64 jd)
extern "C" Q_DECL_EXPORT
int ritual_ZN18QGregorianCalendar15weekDayOfJulianEx(qint64 jd) {
  return QGregorianCalendar::weekDayOfJulian(jd);
}

//  bool QGregorianCalendar::leapTest(int year)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QGregorianCalendar8leapTestEi(int year) {
  return QGregorianCalendar::leapTest(year);
}

//  int QGregorianCalendar::monthLength(int month, int year)
extern "C" Q_DECL_EXPORT
int ritual_ZN18QGregorianCalendar11monthLengthEii(int month, int year) {
  return QGregorianCalendar::monthLength(month, year);
}

//  bool QGregorianCalendar::validParts(int year, int month, int day)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QGregorianCalendar10validPartsEiii(
    int year,
    int month,
    int day) {
  return QGregorianCalendar::validParts(year, month, day);
}

//  QCalendar::YearMonthDay QGregorianCalendar::partsFromJulian(qint64 jd)
extern "C" Q_DECL_EXPORT
QCalendar::YearMonthDay *ritual_ZN18QGregorianCalendar15partsFromJulianEx(
    qint64 jd) {
  return new QCalendar::YearMonthDay(
      QGregorianCalendar::partsFromJulian(
          jd));
}

//  std::optional<qint64> QGregorianCalendar::julianFromParts(int year, int
//      month, int day)
extern "C" Q_DECL_EXPORT
long long *ritual_ZN18QGregorianCalendar15julianFromPartsEiii(
    int year,
    int month,
    int day) {
  static thread_local long long held;
  return [](const std::optional<qint64> &given) -> long long * {
    if (!given) return nullptr;
    held = static_cast<long long>(*given);
    return &held;
  }(
      QGregorianCalendar::julianFromParts(
          year,
          month,
          day));
}

//  int QGregorianCalendar::yearStartWeekDay(int year)
extern "C" Q_DECL_EXPORT
int ritual_ZN18QGregorianCalendar16yearStartWeekDayEi(int year) {
  return QGregorianCalendar::yearStartWeekDay(year);
}

//  int QGregorianCalendar::yearSharingWeekDays(QDate date)
extern "C" Q_DECL_EXPORT
int ritual_ZN18QGregorianCalendar19yearSharingWeekDaysE5QDate(
    const QDate *date) {
  return QGregorianCalendar::yearSharingWeekDays(*date);
}

//  a Python function taken by a CuteQGregorianCalendar, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGregorianCalendar(
    QGregorianCalendar *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGregorianCalendar *>(self)->take(key, call);
}

//  QString QGregorianCalendar::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK18QGregorianCalendar4nameEv(
    const QGregorianCalendar *self) {
  return new QString(self->QGregorianCalendar::name());
}

//  bool QGregorianCalendar::isLeapYear(int year) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK18QGregorianCalendar10isLeapYearEi(
    const QGregorianCalendar *self,
    int year) {
  return self->QGregorianCalendar::isLeapYear(year);
}

//  QCalendar::YearMonthDay QGregorianCalendar::julianDayToDate(qint64 jd)
//      const
extern "C" Q_DECL_EXPORT
QCalendar::YearMonthDay *ritual_own_ZNK18QGregorianCalendar15julianDayToDateEx(
    const QGregorianCalendar *self,
    qint64 jd) {
  return new QCalendar::YearMonthDay(
      self->QGregorianCalendar::julianDayToDate(
          jd));
}

//  qint64 QGregorianCalendar::matchCenturyToWeekday(const
//      QCalendar::YearMonthDay &parts, int dow) const
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZNK18QGregorianCalendar21matchCenturyToWeekdayERKN9QCalendar12YearMonthDayEi(
    const QGregorianCalendar *self,
    const QCalendar::YearMonthDay *parts,
    int dow) {
  return self->QGregorianCalendar::matchCenturyToWeekday(*parts, dow);
}

//  a std::optional<qint64> a ritual of QGregorianCalendar gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QGregorianCalendar__std_optional_qint64(
    std::optional<qint64> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QGregorianCalendar::QGregorianCalendar()
extern "C" Q_DECL_EXPORT
QGregorianCalendar *ritual_ZN18QGregorianCalendarC1Ev() {
  return new CuteQGregorianCalendar();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  bool QGregorianCalendar::dateToJulianDay(int year, int month, int day,
//      qint64 *jd) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK18QGregorianCalendar15dateToJulianDayEiiiPx(
    const QGregorianCalendar *self,
    int year,
    int month,
    int day,
    qint64 *jd) {
  return self->QGregorianCalendar::dateToJulianDay(year, month, day, jd);
}

//  the QMetaType of QGregorianCalendar, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGregorianCalendar() {
  return new QMetaType(QMetaType::fromType<QGregorianCalendar>());
}
