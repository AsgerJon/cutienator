//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qromancalendar_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qromancalendar_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlocale.h>
#include <QtCore/qstring.h>
#include <QtCore/qcalendar.h>
#include <cstring>

//  Only a class built on QRomanCalendar may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQRomanCalendar : QRomanCalendar {
  using QRomanCalendar::localeMonthIndexData;
  using QRomanCalendar::localeMonthData;
};

//  A QRomanCalendar that Python can take functions over in. Every QRomanCalendar
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQRomanCalendarCall0)(const void *, int, int, int *);
typedef int (*CuteQRomanCalendarCall1)(const void *, int *);
typedef bool (*CuteQRomanCalendarCall2)(const void *, int *);
typedef bool (*CuteQRomanCalendarCall3)(const void *, int *);
typedef bool (*CuteQRomanCalendarCall4)(const void *, int *);
typedef QString * (*CuteQRomanCalendarCall5)(const void *, const QLocale *, int, int, int, int *);
typedef QString * (*CuteQRomanCalendarCall6)(const void *, const QLocale *, int, int, int, int *);
typedef void * (*CuteQRomanCalendarCall7)(const void *, int *);
typedef void * (*CuteQRomanCalendarCall8)(const void *, int *);
typedef QString * (*CuteQRomanCalendarCall9)(const void *, int *);
typedef int (*CuteQRomanCalendarCall10)(const void *, int, int *);
typedef int (*CuteQRomanCalendarCall11)(const void *, int, int *);
typedef bool (*CuteQRomanCalendarCall12)(const void *, int, int, int, int *);
typedef bool (*CuteQRomanCalendarCall13)(const void *, int, int *);
typedef bool (*CuteQRomanCalendarCall14)(const void *, int *);
typedef bool (*CuteQRomanCalendarCall15)(const void *, int *);
typedef int (*CuteQRomanCalendarCall16)(const void *, int *);
typedef int (*CuteQRomanCalendarCall17)(const void *, int *);
typedef bool (*CuteQRomanCalendarCall18)(const void *, int, int, int, qint64 *, int *);
typedef const QCalendar::YearMonthDay * (*CuteQRomanCalendarCall19)(const void *, qint64, int *);
typedef int (*CuteQRomanCalendarCall20)(const void *, qint64, int *);
typedef qint64 (*CuteQRomanCalendarCall21)(const void *, const QCalendar::YearMonthDay *, int, int *);
typedef QString * (*CuteQRomanCalendarCall22)(const void *, const QLocale *, int, int, int *);
typedef QString * (*CuteQRomanCalendarCall23)(const void *, const QLocale *, int, int, int *);
class CuteQRomanCalendar : public QRomanCalendar {
public:
  using QRomanCalendar::QRomanCalendar;
  void *taken[24] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK16QCalendarBackend11daysInMonthEii")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend18minimumDaysInMonthEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend7isLunarEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend11isLuniSolarEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend7isSolarEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend9monthNameERK7QLocaleiiNS0_10FormatTypeE")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend19standaloneMonthNameERK7QLocaleiiNS0_10FormatTypeE")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend20localeMonthIndexDataEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend15localeMonthDataEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend4nameEv")) {
      taken[9] = call;
      return true;
    }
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
    if (!std::strcmp(key, "_ZNK16QCalendarBackend10isLeapYearEi")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend11isProlepticEv")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend11hasYearZeroEv")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend18maximumDaysInMonthEv")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend19maximumMonthsInYearEv")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend15dateToJulianDayEiiiPx")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend15julianDayToDateEx")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend9dayOfWeekEx")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend21matchCenturyToWeekdayERKN9QCalendar12YearMonthDayEi")) {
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

  //  int QRomanCalendar::daysInMonth(int month, int year) const
  int daysInMonth(int month, int year) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQRomanCalendarCall0 cuteCall = reinterpret_cast<CuteQRomanCalendarCall0>(taken[0]);
      int cuteGiven = cuteCall(this, month, year, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRomanCalendar::daysInMonth(month, year);
  }

  //  int QRomanCalendar::minimumDaysInMonth() const
  int minimumDaysInMonth() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQRomanCalendarCall1 cuteCall = reinterpret_cast<CuteQRomanCalendarCall1>(taken[1]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRomanCalendar::minimumDaysInMonth();
  }

  //  bool QRomanCalendar::isLunar() const
  bool isLunar() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQRomanCalendarCall2 cuteCall = reinterpret_cast<CuteQRomanCalendarCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRomanCalendar::isLunar();
  }

  //  bool QRomanCalendar::isLuniSolar() const
  bool isLuniSolar() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQRomanCalendarCall3 cuteCall = reinterpret_cast<CuteQRomanCalendarCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRomanCalendar::isLuniSolar();
  }

  //  bool QRomanCalendar::isSolar() const
  bool isSolar() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQRomanCalendarCall4 cuteCall = reinterpret_cast<CuteQRomanCalendarCall4>(taken[4]);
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
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQRomanCalendarCall5 cuteCall = reinterpret_cast<CuteQRomanCalendarCall5>(taken[5]);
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
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQRomanCalendarCall6 cuteCall = reinterpret_cast<CuteQRomanCalendarCall6>(taken[6]);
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
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQRomanCalendarCall7 cuteCall = reinterpret_cast<CuteQRomanCalendarCall7>(taken[7]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<const QCalendarLocale *>(cuteGiven);
    }
    return QRomanCalendar::localeMonthIndexData();
  }

  //  const char16_t *QRomanCalendar::localeMonthData() const
  const char16_t *localeMonthData() const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQRomanCalendarCall8 cuteCall = reinterpret_cast<CuteQRomanCalendarCall8>(taken[8]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<const char16_t *>(cuteGiven);
    }
    return QRomanCalendar::localeMonthData();
  }

  //  QString QCalendarBackend::name() const
  QString name() const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQRomanCalendarCall9 cuteCall = reinterpret_cast<CuteQRomanCalendarCall9>(taken[9]);
      QString * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QString();
  }

  //  int QCalendarBackend::daysInYear(int year) const
  int daysInYear(int year) const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQRomanCalendarCall10 cuteCall = reinterpret_cast<CuteQRomanCalendarCall10>(taken[10]);
      int cuteGiven = cuteCall(this, year, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QCalendarBackend::daysInYear(year);
  }

  //  int QCalendarBackend::monthsInYear(int year) const
  int monthsInYear(int year) const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQRomanCalendarCall11 cuteCall = reinterpret_cast<CuteQRomanCalendarCall11>(taken[11]);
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
      CuteQRomanCalendarCall12 cuteCall = reinterpret_cast<CuteQRomanCalendarCall12>(taken[12]);
      bool cuteGiven = cuteCall(this, year, month, day, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QCalendarBackend::isDateValid(year, month, day);
  }

  //  bool QCalendarBackend::isLeapYear(int year) const
  bool isLeapYear(int year) const override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQRomanCalendarCall13 cuteCall = reinterpret_cast<CuteQRomanCalendarCall13>(taken[13]);
      bool cuteGiven = cuteCall(this, year, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  bool QCalendarBackend::isProleptic() const
  bool isProleptic() const override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQRomanCalendarCall14 cuteCall = reinterpret_cast<CuteQRomanCalendarCall14>(taken[14]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QCalendarBackend::isProleptic();
  }

  //  bool QCalendarBackend::hasYearZero() const
  bool hasYearZero() const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQRomanCalendarCall15 cuteCall = reinterpret_cast<CuteQRomanCalendarCall15>(taken[15]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QCalendarBackend::hasYearZero();
  }

  //  int QCalendarBackend::maximumDaysInMonth() const
  int maximumDaysInMonth() const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQRomanCalendarCall16 cuteCall = reinterpret_cast<CuteQRomanCalendarCall16>(taken[16]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QCalendarBackend::maximumDaysInMonth();
  }

  //  int QCalendarBackend::maximumMonthsInYear() const
  int maximumMonthsInYear() const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQRomanCalendarCall17 cuteCall = reinterpret_cast<CuteQRomanCalendarCall17>(taken[17]);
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
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQRomanCalendarCall18 cuteCall = reinterpret_cast<CuteQRomanCalendarCall18>(taken[18]);
      bool cuteGiven = cuteCall(this, year, month, day, jd, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  QCalendar::YearMonthDay QCalendarBackend::julianDayToDate(qint64 jd)
  //      const
  QCalendar::YearMonthDay julianDayToDate(qint64 jd) const override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQRomanCalendarCall19 cuteCall = reinterpret_cast<CuteQRomanCalendarCall19>(taken[19]);
      const QCalendar::YearMonthDay * cuteGiven = cuteCall(this, jd, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QCalendar::YearMonthDay();
  }

  //  int QCalendarBackend::dayOfWeek(qint64 jd) const
  int dayOfWeek(qint64 jd) const override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQRomanCalendarCall20 cuteCall = reinterpret_cast<CuteQRomanCalendarCall20>(taken[20]);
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
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQRomanCalendarCall21 cuteCall = reinterpret_cast<CuteQRomanCalendarCall21>(taken[21]);
      qint64 cuteGiven = cuteCall(this, &parts, dow, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QCalendarBackend::matchCenturyToWeekday(parts, dow);
  }

  //  QString QCalendarBackend::weekDayName(const QLocale &locale, int day,
  //      QLocale::FormatType format) const
  QString weekDayName(
      const QLocale &locale,
      int day,
      QLocale::FormatType format) const override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQRomanCalendarCall22 cuteCall = reinterpret_cast<CuteQRomanCalendarCall22>(taken[22]);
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
      CuteQRomanCalendarCall23 cuteCall = reinterpret_cast<CuteQRomanCalendarCall23>(taken[23]);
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

//  int QRomanCalendar::daysInMonth(int month, int year) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QRomanCalendar11daysInMonthEii(
    const QRomanCalendar *self,
    int month,
    int year) {
  return self->daysInMonth(month, year);
}

//  int QRomanCalendar::minimumDaysInMonth() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QRomanCalendar18minimumDaysInMonthEv(
    const QRomanCalendar *self) {
  return self->minimumDaysInMonth();
}

//  bool QRomanCalendar::isLunar() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QRomanCalendar7isLunarEv(const QRomanCalendar *self) {
  return self->isLunar();
}

//  bool QRomanCalendar::isLuniSolar() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QRomanCalendar11isLuniSolarEv(const QRomanCalendar *self) {
  return self->isLuniSolar();
}

//  bool QRomanCalendar::isSolar() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QRomanCalendar7isSolarEv(const QRomanCalendar *self) {
  return self->isSolar();
}

//  QString QRomanCalendar::monthName(const QLocale &locale, int month, int
//      year, QLocale::FormatType format) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK14QRomanCalendar9monthNameERK7QLocaleiiNS0_10FormatTypeE(
    const QRomanCalendar *self,
    const QLocale *locale,
    int month,
    int year,
    QLocale::FormatType format) {
  return new QString(self->monthName(*locale, month, year, format));
}

//  QString QRomanCalendar::standaloneMonthName(const QLocale &locale, int
//      month, int year, QLocale::FormatType format) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK14QRomanCalendar19standaloneMonthNameERK7QLocaleiiNS0_10FormatTypeE(
    const QRomanCalendar *self,
    const QLocale *locale,
    int month,
    int year,
    QLocale::FormatType format) {
  return new QString(
      self->standaloneMonthName(
          *locale,
          month,
          year,
          format));
}

//  const QCalendarLocale *QRomanCalendar::localeMonthIndexData() const
extern "C" Q_DECL_EXPORT
const QCalendarLocale *ritual_ZNK14QRomanCalendar20localeMonthIndexDataEv(
    const QRomanCalendar *self) {
  return self->localeMonthIndexData();
}

//  const char16_t *QRomanCalendar::localeMonthData() const
extern "C" Q_DECL_EXPORT
const char16_t *ritual_ZNK14QRomanCalendar15localeMonthDataEv(
    const QRomanCalendar *self) {
  return self->localeMonthData();
}

//  a Python function taken by a CuteQRomanCalendar, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QRomanCalendar(
    QRomanCalendar *self,
    const char *key,
    void *call) {
  return static_cast<CuteQRomanCalendar *>(self)->take(key, call);
}

//  int QRomanCalendar::daysInMonth(int month, int year) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK14QRomanCalendar11daysInMonthEii(
    const QRomanCalendar *self,
    int month,
    int year) {
  return self->QRomanCalendar::daysInMonth(month, year);
}

//  int QRomanCalendar::minimumDaysInMonth() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK14QRomanCalendar18minimumDaysInMonthEv(
    const QRomanCalendar *self) {
  return self->QRomanCalendar::minimumDaysInMonth();
}

//  bool QRomanCalendar::isLunar() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK14QRomanCalendar7isLunarEv(const QRomanCalendar *self) {
  return self->QRomanCalendar::isLunar();
}

//  bool QRomanCalendar::isLuniSolar() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK14QRomanCalendar11isLuniSolarEv(
    const QRomanCalendar *self) {
  return self->QRomanCalendar::isLuniSolar();
}

//  bool QRomanCalendar::isSolar() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK14QRomanCalendar7isSolarEv(const QRomanCalendar *self) {
  return self->QRomanCalendar::isSolar();
}

//  QString QRomanCalendar::monthName(const QLocale &locale, int month, int
//      year, QLocale::FormatType format) const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK14QRomanCalendar9monthNameERK7QLocaleiiNS0_10FormatTypeE(
    const QRomanCalendar *self,
    const QLocale *locale,
    int month,
    int year,
    QLocale::FormatType format) {
  return new QString(
      self->QRomanCalendar::monthName(
          *locale,
          month,
          year,
          format));
}

//  QString QRomanCalendar::standaloneMonthName(const QLocale &locale, int
//      month, int year, QLocale::FormatType format) const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK14QRomanCalendar19standaloneMonthNameERK7QLocaleiiNS0_10FormatTypeE(
    const QRomanCalendar *self,
    const QLocale *locale,
    int month,
    int year,
    QLocale::FormatType format) {
  return new QString(
      self->QRomanCalendar::standaloneMonthName(
          *locale,
          month,
          year,
          format));
}

//  const QCalendarLocale *QRomanCalendar::localeMonthIndexData() const
extern "C" Q_DECL_EXPORT
const QCalendarLocale *ritual_own_ZNK14QRomanCalendar20localeMonthIndexDataEv(
    const QRomanCalendar *self) {
  return static_cast<const OwnQRomanCalendar *>(self)->OwnQRomanCalendar::localeMonthIndexData();
}

//  const char16_t *QRomanCalendar::localeMonthData() const
extern "C" Q_DECL_EXPORT
const char16_t *ritual_own_ZNK14QRomanCalendar15localeMonthDataEv(
    const QRomanCalendar *self) {
  return static_cast<const OwnQRomanCalendar *>(self)->OwnQRomanCalendar::localeMonthData();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  QRomanCalendar::QRomanCalendar()
extern "C" Q_DECL_EXPORT
QRomanCalendar *ritual_ZN14QRomanCalendarC1Ev() {
  return new CuteQRomanCalendar();
}

//  the QMetaType of QRomanCalendar, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRomanCalendar() {
  return new QMetaType(QMetaType::fromType<QRomanCalendar>());
}
