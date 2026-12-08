//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qmilankoviccalendar_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qmilankoviccalendar_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qcalendar.h>
#include <QtCore/qlocale.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QMilankovicCalendar that Python can take functions over in. Every QMilankovicCalendar
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef QString * (*CuteQMilankovicCalendarCall0)(const void *, int *);
typedef bool (*CuteQMilankovicCalendarCall1)(const void *, int, int *);
typedef bool (*CuteQMilankovicCalendarCall2)(const void *, int, int, int, qint64 *, int *);
typedef const QCalendar::YearMonthDay * (*CuteQMilankovicCalendarCall3)(const void *, qint64, int *);
typedef int (*CuteQMilankovicCalendarCall4)(const void *, int, int, int *);
typedef int (*CuteQMilankovicCalendarCall5)(const void *, int *);
typedef bool (*CuteQMilankovicCalendarCall6)(const void *, int *);
typedef bool (*CuteQMilankovicCalendarCall7)(const void *, int *);
typedef bool (*CuteQMilankovicCalendarCall8)(const void *, int *);
typedef QString * (*CuteQMilankovicCalendarCall9)(const void *, const QLocale *, int, int, int, int *);
typedef QString * (*CuteQMilankovicCalendarCall10)(const void *, const QLocale *, int, int, int, int *);
typedef void * (*CuteQMilankovicCalendarCall11)(const void *, int *);
typedef void * (*CuteQMilankovicCalendarCall12)(const void *, int *);
typedef int (*CuteQMilankovicCalendarCall13)(const void *, int, int *);
typedef int (*CuteQMilankovicCalendarCall14)(const void *, int, int *);
typedef bool (*CuteQMilankovicCalendarCall15)(const void *, int, int, int, int *);
typedef bool (*CuteQMilankovicCalendarCall16)(const void *, int *);
typedef bool (*CuteQMilankovicCalendarCall17)(const void *, int *);
typedef int (*CuteQMilankovicCalendarCall18)(const void *, int *);
typedef int (*CuteQMilankovicCalendarCall19)(const void *, int *);
typedef int (*CuteQMilankovicCalendarCall20)(const void *, qint64, int *);
typedef qint64 (*CuteQMilankovicCalendarCall21)(const void *, const QCalendar::YearMonthDay *, int, int *);
typedef QString * (*CuteQMilankovicCalendarCall22)(const void *, const QLocale *, int, int, int *);
typedef QString * (*CuteQMilankovicCalendarCall23)(const void *, const QLocale *, int, int, int *);
class CuteQMilankovicCalendar : public QMilankovicCalendar {
public:
  using QMilankovicCalendar::QMilankovicCalendar;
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
    if (!std::strcmp(key, "_ZNK16QCalendarBackend11daysInMonthEii")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend18minimumDaysInMonthEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend7isLunarEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend11isLuniSolarEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend7isSolarEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend9monthNameERK7QLocaleiiNS0_10FormatTypeE")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend19standaloneMonthNameERK7QLocaleiiNS0_10FormatTypeE")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend20localeMonthIndexDataEv")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend15localeMonthDataEv")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend10daysInYearEi")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend12monthsInYearEi")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend11isDateValidEiii")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend11isProlepticEv")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend11hasYearZeroEv")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend18maximumDaysInMonthEv")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QCalendarBackend19maximumMonthsInYearEv")) {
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

  //  QString QMilankovicCalendar::name() const
  QString name() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQMilankovicCalendarCall0 cuteCall = reinterpret_cast<CuteQMilankovicCalendarCall0>(taken[0]);
      QString * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QMilankovicCalendar::name();
  }

  //  bool QMilankovicCalendar::isLeapYear(int year) const
  bool isLeapYear(int year) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQMilankovicCalendarCall1 cuteCall = reinterpret_cast<CuteQMilankovicCalendarCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, year, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QMilankovicCalendar::isLeapYear(year);
  }

  //  bool QMilankovicCalendar::dateToJulianDay(int year, int month, int
  //      day, qint64 *jd) const
  bool dateToJulianDay(
      int year,
      int month,
      int day,
      qint64 *jd) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQMilankovicCalendarCall2 cuteCall = reinterpret_cast<CuteQMilankovicCalendarCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, year, month, day, jd, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QMilankovicCalendar::dateToJulianDay(year, month, day, jd);
  }

  //  QCalendar::YearMonthDay QMilankovicCalendar::julianDayToDate(qint64
  //      jd) const
  QCalendar::YearMonthDay julianDayToDate(qint64 jd) const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQMilankovicCalendarCall3 cuteCall = reinterpret_cast<CuteQMilankovicCalendarCall3>(taken[3]);
      const QCalendar::YearMonthDay * cuteGiven = cuteCall(this, jd, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QMilankovicCalendar::julianDayToDate(jd);
  }

  //  int QRomanCalendar::daysInMonth(int month, int year) const
  int daysInMonth(int month, int year) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQMilankovicCalendarCall4 cuteCall = reinterpret_cast<CuteQMilankovicCalendarCall4>(taken[4]);
      int cuteGiven = cuteCall(this, month, year, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRomanCalendar::daysInMonth(month, year);
  }

  //  int QRomanCalendar::minimumDaysInMonth() const
  int minimumDaysInMonth() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQMilankovicCalendarCall5 cuteCall = reinterpret_cast<CuteQMilankovicCalendarCall5>(taken[5]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRomanCalendar::minimumDaysInMonth();
  }

  //  bool QRomanCalendar::isLunar() const
  bool isLunar() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQMilankovicCalendarCall6 cuteCall = reinterpret_cast<CuteQMilankovicCalendarCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRomanCalendar::isLunar();
  }

  //  bool QRomanCalendar::isLuniSolar() const
  bool isLuniSolar() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQMilankovicCalendarCall7 cuteCall = reinterpret_cast<CuteQMilankovicCalendarCall7>(taken[7]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRomanCalendar::isLuniSolar();
  }

  //  bool QRomanCalendar::isSolar() const
  bool isSolar() const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQMilankovicCalendarCall8 cuteCall = reinterpret_cast<CuteQMilankovicCalendarCall8>(taken[8]);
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
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQMilankovicCalendarCall9 cuteCall = reinterpret_cast<CuteQMilankovicCalendarCall9>(taken[9]);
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
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQMilankovicCalendarCall10 cuteCall = reinterpret_cast<CuteQMilankovicCalendarCall10>(taken[10]);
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
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQMilankovicCalendarCall11 cuteCall = reinterpret_cast<CuteQMilankovicCalendarCall11>(taken[11]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<const QCalendarLocale *>(cuteGiven);
    }
    return QRomanCalendar::localeMonthIndexData();
  }

  //  const char16_t *QRomanCalendar::localeMonthData() const
  const char16_t *localeMonthData() const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQMilankovicCalendarCall12 cuteCall = reinterpret_cast<CuteQMilankovicCalendarCall12>(taken[12]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<const char16_t *>(cuteGiven);
    }
    return QRomanCalendar::localeMonthData();
  }

  //  int QCalendarBackend::daysInYear(int year) const
  int daysInYear(int year) const override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQMilankovicCalendarCall13 cuteCall = reinterpret_cast<CuteQMilankovicCalendarCall13>(taken[13]);
      int cuteGiven = cuteCall(this, year, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QCalendarBackend::daysInYear(year);
  }

  //  int QCalendarBackend::monthsInYear(int year) const
  int monthsInYear(int year) const override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQMilankovicCalendarCall14 cuteCall = reinterpret_cast<CuteQMilankovicCalendarCall14>(taken[14]);
      int cuteGiven = cuteCall(this, year, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QCalendarBackend::monthsInYear(year);
  }

  //  bool QCalendarBackend::isDateValid(int year, int month, int day)
  //      const
  bool isDateValid(int year, int month, int day) const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQMilankovicCalendarCall15 cuteCall = reinterpret_cast<CuteQMilankovicCalendarCall15>(taken[15]);
      bool cuteGiven = cuteCall(this, year, month, day, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QCalendarBackend::isDateValid(year, month, day);
  }

  //  bool QCalendarBackend::isProleptic() const
  bool isProleptic() const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQMilankovicCalendarCall16 cuteCall = reinterpret_cast<CuteQMilankovicCalendarCall16>(taken[16]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QCalendarBackend::isProleptic();
  }

  //  bool QCalendarBackend::hasYearZero() const
  bool hasYearZero() const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQMilankovicCalendarCall17 cuteCall = reinterpret_cast<CuteQMilankovicCalendarCall17>(taken[17]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QCalendarBackend::hasYearZero();
  }

  //  int QCalendarBackend::maximumDaysInMonth() const
  int maximumDaysInMonth() const override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQMilankovicCalendarCall18 cuteCall = reinterpret_cast<CuteQMilankovicCalendarCall18>(taken[18]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QCalendarBackend::maximumDaysInMonth();
  }

  //  int QCalendarBackend::maximumMonthsInYear() const
  int maximumMonthsInYear() const override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQMilankovicCalendarCall19 cuteCall = reinterpret_cast<CuteQMilankovicCalendarCall19>(taken[19]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QCalendarBackend::maximumMonthsInYear();
  }

  //  int QCalendarBackend::dayOfWeek(qint64 jd) const
  int dayOfWeek(qint64 jd) const override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQMilankovicCalendarCall20 cuteCall = reinterpret_cast<CuteQMilankovicCalendarCall20>(taken[20]);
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
      CuteQMilankovicCalendarCall21 cuteCall = reinterpret_cast<CuteQMilankovicCalendarCall21>(taken[21]);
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
      CuteQMilankovicCalendarCall22 cuteCall = reinterpret_cast<CuteQMilankovicCalendarCall22>(taken[22]);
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
      CuteQMilankovicCalendarCall23 cuteCall = reinterpret_cast<CuteQMilankovicCalendarCall23>(taken[23]);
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

//  QString QMilankovicCalendar::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK19QMilankovicCalendar4nameEv(
    const QMilankovicCalendar *self) {
  return new QString(self->name());
}

//  QStringList QMilankovicCalendar::nameList()
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZN19QMilankovicCalendar8nameListEv() {
  return new QList<QString>(QMilankovicCalendar::nameList());
}

//  bool QMilankovicCalendar::isLeapYear(int year) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QMilankovicCalendar10isLeapYearEi(
    const QMilankovicCalendar *self,
    int year) {
  return self->isLeapYear(year);
}

//  bool QMilankovicCalendar::dateToJulianDay(int year, int month, int day,
//      qint64 *jd) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QMilankovicCalendar15dateToJulianDayEiiiPx(
    const QMilankovicCalendar *self,
    int year,
    int month,
    int day,
    qint64 *jd) {
  return self->dateToJulianDay(year, month, day, jd);
}

//  QCalendar::YearMonthDay QMilankovicCalendar::julianDayToDate(qint64 jd)
//      const
extern "C" Q_DECL_EXPORT
QCalendar::YearMonthDay *ritual_ZNK19QMilankovicCalendar15julianDayToDateEx(
    const QMilankovicCalendar *self,
    qint64 jd) {
  return new QCalendar::YearMonthDay(self->julianDayToDate(jd));
}

//  a Python function taken by a CuteQMilankovicCalendar, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QMilankovicCalendar(
    QMilankovicCalendar *self,
    const char *key,
    void *call) {
  return static_cast<CuteQMilankovicCalendar *>(self)->take(key, call);
}

//  QString QMilankovicCalendar::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK19QMilankovicCalendar4nameEv(
    const QMilankovicCalendar *self) {
  return new QString(self->QMilankovicCalendar::name());
}

//  bool QMilankovicCalendar::isLeapYear(int year) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK19QMilankovicCalendar10isLeapYearEi(
    const QMilankovicCalendar *self,
    int year) {
  return self->QMilankovicCalendar::isLeapYear(year);
}

//  QCalendar::YearMonthDay QMilankovicCalendar::julianDayToDate(qint64 jd)
//      const
extern "C" Q_DECL_EXPORT
QCalendar::YearMonthDay *ritual_own_ZNK19QMilankovicCalendar15julianDayToDateEx(
    const QMilankovicCalendar *self,
    qint64 jd) {
  return new QCalendar::YearMonthDay(
      self->QMilankovicCalendar::julianDayToDate(
          jd));
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QMilankovicCalendar::QMilankovicCalendar()
extern "C" Q_DECL_EXPORT
QMilankovicCalendar *ritual_ZN19QMilankovicCalendarC1Ev() {
  return new CuteQMilankovicCalendar();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  bool QMilankovicCalendar::dateToJulianDay(int year, int month, int day,
//      qint64 *jd) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK19QMilankovicCalendar15dateToJulianDayEiiiPx(
    const QMilankovicCalendar *self,
    int year,
    int month,
    int day,
    qint64 *jd) {
  return self->QMilankovicCalendar::dateToJulianDay(year, month, day, jd);
}

//  the QMetaType of QMilankovicCalendar, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMilankovicCalendar() {
  return new QMetaType(QMetaType::fromType<QMilankovicCalendar>());
}
