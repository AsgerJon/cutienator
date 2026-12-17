//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qlocale.h, Qt 6.12.0. Changes made here are lost, save what
//  was added by hand on 2026-12-07, at the end of the file:
//  ritual_cute_day_of_week_list_make, _add, _size, _at and _drop, the
//  list 'QList<Qt::DayOfWeek>' for QLocale.weekdays.
#include <QtCore/qlocale.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringview.h>
#include <QtCore/qdatetime.h>
#include <QtCore/qcalendar.h>
#include <QtCore/qlist.h>
#include <QtCore/QLocale>
#include <QtCore/QList>
#include <QtCore/Qt>
#include <QtCore/QStringView>

//  QLocale::QLocale()
extern "C" Q_DECL_EXPORT
QLocale *ritual_ZN7QLocaleC1Ev() {
  return new QLocale();
}

//  QLocale::QLocale(const QString &name)
extern "C" Q_DECL_EXPORT
QLocale *ritual_ZN7QLocaleC1ERK7QString(const QString *name) {
  return new QLocale(*name);
}

//  QLocale::QLocale(QStringView name)
extern "C" Q_DECL_EXPORT
QLocale *ritual_ZN7QLocaleC1E11QStringView(const QString *name) {
  return new QLocale(QStringView(*name));
}

//  QLocale::QLocale(Language language, Territory territory)
extern "C" Q_DECL_EXPORT
QLocale *ritual_ZN7QLocaleC1ENS_8LanguageENS_7CountryE(
    QLocale::Language language,
    QLocale::Territory territory) {
  return new QLocale(language, territory);
}

//  QLocale::QLocale(Language language, Script script, Territory territory)
extern "C" Q_DECL_EXPORT
QLocale *ritual_ZN7QLocaleC1ENS_8LanguageENS_6ScriptENS_7CountryE(
    QLocale::Language language,
    QLocale::Script script,
    QLocale::Territory territory) {
  return new QLocale(language, script, territory);
}

//  QLocale::QLocale(const QLocale &other)
extern "C" Q_DECL_EXPORT
QLocale *ritual_ZN7QLocaleC1ERKS_(const QLocale *other) {
  return new QLocale(*other);
}

//  QLocale &QLocale::operator=(QLocale &&other)
extern "C" Q_DECL_EXPORT
QLocale *ritual_ZN7QLocaleaSEOS_(QLocale *self, QLocale *other) {
  return &(self->operator=(std::move(*other)));
}

//  QLocale &QLocale::operator=(const QLocale &other)
extern "C" Q_DECL_EXPORT
QLocale *ritual_ZN7QLocaleaSERKS_(QLocale *self, const QLocale *other) {
  return &(self->operator=(*other));
}

//  QLocale::~QLocale()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QLocaleD1Ev(QLocale *self) {
  delete self;
}

//  void QLocale::swap(QLocale &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QLocale4swapERS_(QLocale *self, QLocale *other) {
  self->swap(*other);
}

//  Language QLocale::language() const
extern "C" Q_DECL_EXPORT
QLocale::Language ritual_ZNK7QLocale8languageEv(const QLocale *self) {
  return self->language();
}

//  Script QLocale::script() const
extern "C" Q_DECL_EXPORT
QLocale::Script ritual_ZNK7QLocale6scriptEv(const QLocale *self) {
  return self->script();
}

//  Territory QLocale::territory() const
extern "C" Q_DECL_EXPORT
QLocale::Territory *ritual_ZNK7QLocale9territoryEv(const QLocale *self) {
  return new QLocale::Territory(self->territory());
}

#if QT_DEPRECATED_SINCE(6, 6)
//  Country QLocale::country() const
extern "C" Q_DECL_EXPORT
QLocale::Country ritual_ZNK7QLocale7countryEv(const QLocale *self) {
  return self->country();
}
#endif  // QT_DEPRECATED_SINCE(6, 6)

//  QString QLocale::name(TagSeparator separator) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale4nameENS_12TagSeparatorE(
    const QLocale *self,
    QLocale::TagSeparator separator) {
  return new QString(self->name(separator));
}

//  QString QLocale::bcp47Name(TagSeparator separator) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale9bcp47NameENS_12TagSeparatorE(
    const QLocale *self,
    QLocale::TagSeparator separator) {
  return new QString(self->bcp47Name(separator));
}

//  QString QLocale::nativeLanguageName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale18nativeLanguageNameEv(const QLocale *self) {
  return new QString(self->nativeLanguageName());
}

//  QString QLocale::nativeTerritoryName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale19nativeTerritoryNameEv(const QLocale *self) {
  return new QString(self->nativeTerritoryName());
}

#if QT_DEPRECATED_SINCE(6, 6)
//  QString QLocale::nativeCountryName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale17nativeCountryNameEv(const QLocale *self) {
  return new QString(self->nativeCountryName());
}
#endif  // QT_DEPRECATED_SINCE(6, 6)

//  short QLocale::toShort(const QString &s, bool *ok) const
extern "C" Q_DECL_EXPORT
short ritual_ZNK7QLocale7toShortERK7QStringPb(
    const QLocale *self,
    const QString *s,
    bool *ok) {
  return self->toShort(*s, ok);
}

//  ushort QLocale::toUShort(const QString &s, bool *ok) const
extern "C" Q_DECL_EXPORT
ushort ritual_ZNK7QLocale8toUShortERK7QStringPb(
    const QLocale *self,
    const QString *s,
    bool *ok) {
  return self->toUShort(*s, ok);
}

//  int QLocale::toInt(const QString &s, bool *ok) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7QLocale5toIntERK7QStringPb(
    const QLocale *self,
    const QString *s,
    bool *ok) {
  return self->toInt(*s, ok);
}

//  uint QLocale::toUInt(const QString &s, bool *ok) const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK7QLocale6toUIntERK7QStringPb(
    const QLocale *self,
    const QString *s,
    bool *ok) {
  return self->toUInt(*s, ok);
}

//  long QLocale::toLong(const QString &s, bool *ok) const
extern "C" Q_DECL_EXPORT
long ritual_ZNK7QLocale6toLongERK7QStringPb(
    const QLocale *self,
    const QString *s,
    bool *ok) {
  return self->toLong(*s, ok);
}

//  ulong QLocale::toULong(const QString &s, bool *ok) const
extern "C" Q_DECL_EXPORT
ulong ritual_ZNK7QLocale7toULongERK7QStringPb(
    const QLocale *self,
    const QString *s,
    bool *ok) {
  return self->toULong(*s, ok);
}

//  qlonglong QLocale::toLongLong(const QString &s, bool *ok) const
extern "C" Q_DECL_EXPORT
qlonglong ritual_ZNK7QLocale10toLongLongERK7QStringPb(
    const QLocale *self,
    const QString *s,
    bool *ok) {
  return self->toLongLong(*s, ok);
}

//  qulonglong QLocale::toULongLong(const QString &s, bool *ok) const
extern "C" Q_DECL_EXPORT
qulonglong ritual_ZNK7QLocale11toULongLongERK7QStringPb(
    const QLocale *self,
    const QString *s,
    bool *ok) {
  return self->toULongLong(*s, ok);
}

//  float QLocale::toFloat(const QString &s, bool *ok) const
extern "C" Q_DECL_EXPORT
float ritual_ZNK7QLocale7toFloatERK7QStringPb(
    const QLocale *self,
    const QString *s,
    bool *ok) {
  return self->toFloat(*s, ok);
}

//  double QLocale::toDouble(const QString &s, bool *ok) const
extern "C" Q_DECL_EXPORT
double ritual_ZNK7QLocale8toDoubleERK7QStringPb(
    const QLocale *self,
    const QString *s,
    bool *ok) {
  return self->toDouble(*s, ok);
}

//  short QLocale::toShort(QStringView s, bool *ok) const
extern "C" Q_DECL_EXPORT
short ritual_ZNK7QLocale7toShortE11QStringViewPb(
    const QLocale *self,
    const QString *s,
    bool *ok) {
  return self->toShort(QStringView(*s), ok);
}

//  ushort QLocale::toUShort(QStringView s, bool *ok) const
extern "C" Q_DECL_EXPORT
ushort ritual_ZNK7QLocale8toUShortE11QStringViewPb(
    const QLocale *self,
    const QString *s,
    bool *ok) {
  return self->toUShort(QStringView(*s), ok);
}

//  int QLocale::toInt(QStringView s, bool *ok) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7QLocale5toIntE11QStringViewPb(
    const QLocale *self,
    const QString *s,
    bool *ok) {
  return self->toInt(QStringView(*s), ok);
}

//  uint QLocale::toUInt(QStringView s, bool *ok) const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK7QLocale6toUIntE11QStringViewPb(
    const QLocale *self,
    const QString *s,
    bool *ok) {
  return self->toUInt(QStringView(*s), ok);
}

//  long QLocale::toLong(QStringView s, bool *ok) const
extern "C" Q_DECL_EXPORT
long ritual_ZNK7QLocale6toLongE11QStringViewPb(
    const QLocale *self,
    const QString *s,
    bool *ok) {
  return self->toLong(QStringView(*s), ok);
}

//  ulong QLocale::toULong(QStringView s, bool *ok) const
extern "C" Q_DECL_EXPORT
ulong ritual_ZNK7QLocale7toULongE11QStringViewPb(
    const QLocale *self,
    const QString *s,
    bool *ok) {
  return self->toULong(QStringView(*s), ok);
}

//  qlonglong QLocale::toLongLong(QStringView s, bool *ok) const
extern "C" Q_DECL_EXPORT
qlonglong ritual_ZNK7QLocale10toLongLongE11QStringViewPb(
    const QLocale *self,
    const QString *s,
    bool *ok) {
  return self->toLongLong(QStringView(*s), ok);
}

//  qulonglong QLocale::toULongLong(QStringView s, bool *ok) const
extern "C" Q_DECL_EXPORT
qulonglong ritual_ZNK7QLocale11toULongLongE11QStringViewPb(
    const QLocale *self,
    const QString *s,
    bool *ok) {
  return self->toULongLong(QStringView(*s), ok);
}

//  float QLocale::toFloat(QStringView s, bool *ok) const
extern "C" Q_DECL_EXPORT
float ritual_ZNK7QLocale7toFloatE11QStringViewPb(
    const QLocale *self,
    const QString *s,
    bool *ok) {
  return self->toFloat(QStringView(*s), ok);
}

//  double QLocale::toDouble(QStringView s, bool *ok) const
extern "C" Q_DECL_EXPORT
double ritual_ZNK7QLocale8toDoubleE11QStringViewPb(
    const QLocale *self,
    const QString *s,
    bool *ok) {
  return self->toDouble(QStringView(*s), ok);
}

//  QString QLocale::toString(qlonglong i) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale8toStringEx(const QLocale *self, qlonglong i) {
  return new QString(self->toString(i));
}

//  QString QLocale::toString(qulonglong i) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale8toStringEy(const QLocale *self, qulonglong i) {
  return new QString(self->toString(i));
}

//  QString QLocale::toString(long i) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale8toStringEl(const QLocale *self, long i) {
  return new QString(self->toString(i));
}

//  QString QLocale::toString(ulong i) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale8toStringEm(const QLocale *self, ulong i) {
  return new QString(self->toString(i));
}

//  QString QLocale::toString(short i) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale8toStringEs(const QLocale *self, short i) {
  return new QString(self->toString(i));
}

//  QString QLocale::toString(ushort i) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale8toStringEt(const QLocale *self, ushort i) {
  return new QString(self->toString(i));
}

//  QString QLocale::toString(int i) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale8toStringEi(const QLocale *self, int i) {
  return new QString(self->toString(i));
}

//  QString QLocale::toString(uint i) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale8toStringEj(const QLocale *self, uint i) {
  return new QString(self->toString(i));
}

//  QString QLocale::toString(qlonglong number, int fieldWidth, char32_t
//      fillChar) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale8toStringExiDi(
    const QLocale *self,
    qlonglong number,
    int fieldWidth,
    char32_t fillChar) {
  return new QString(self->toString(number, fieldWidth, fillChar));
}

//  QString QLocale::toString(qulonglong number, int fieldWidth, char32_t
//      fillChar) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale8toStringEyiDi(
    const QLocale *self,
    qulonglong number,
    int fieldWidth,
    char32_t fillChar) {
  return new QString(self->toString(number, fieldWidth, fillChar));
}

//  QString QLocale::toString(int number, int fieldWidth, char32_t fillChar)
//      const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale8toStringEiiDi(
    const QLocale *self,
    int number,
    int fieldWidth,
    char32_t fillChar) {
  return new QString(self->toString(number, fieldWidth, fillChar));
}

//  QString QLocale::toString(uint number, int fieldWidth, char32_t fillChar)
//      const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale8toStringEjiDi(
    const QLocale *self,
    uint number,
    int fieldWidth,
    char32_t fillChar) {
  return new QString(self->toString(number, fieldWidth, fillChar));
}

//  QString QLocale::toString(long number, int fieldWidth, char32_t fillChar)
//      const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale8toStringEliDi(
    const QLocale *self,
    long number,
    int fieldWidth,
    char32_t fillChar) {
  return new QString(self->toString(number, fieldWidth, fillChar));
}

//  QString QLocale::toString(ulong number, int fieldWidth, char32_t
//      fillChar) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale8toStringEmiDi(
    const QLocale *self,
    ulong number,
    int fieldWidth,
    char32_t fillChar) {
  return new QString(self->toString(number, fieldWidth, fillChar));
}

//  QString QLocale::toString(short number, int fieldWidth, char32_t
//      fillChar) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale8toStringEsiDi(
    const QLocale *self,
    short number,
    int fieldWidth,
    char32_t fillChar) {
  return new QString(self->toString(number, fieldWidth, fillChar));
}

//  QString QLocale::toString(ushort number, int fieldWidth, char32_t
//      fillChar) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale8toStringEtiDi(
    const QLocale *self,
    ushort number,
    int fieldWidth,
    char32_t fillChar) {
  return new QString(self->toString(number, fieldWidth, fillChar));
}

//  QString QLocale::toString(double f, char format, int precision) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale8toStringEdci(
    const QLocale *self,
    double f,
    char format,
    int precision) {
  return new QString(self->toString(f, format, precision));
}

//  QString QLocale::toString(float f, char format, int precision) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale8toStringEfci(
    const QLocale *self,
    float f,
    char format,
    int precision) {
  return new QString(self->toString(f, format, precision));
}

//  QString QLocale::toString(QDate date, const QString &format) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale8toStringE5QDateRK7QString(
    const QLocale *self,
    const QDate *date,
    const QString *format) {
  return new QString(self->toString(*date, *format));
}

//  QString QLocale::toString(QTime time, const QString &format) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale8toStringE5QTimeRK7QString(
    const QLocale *self,
    const QTime *time,
    const QString *format) {
  return new QString(self->toString(*time, *format));
}

//  QString QLocale::toString(const QDateTime &dateTime, const QString
//      &format) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale8toStringERK9QDateTimeRK7QString(
    const QLocale *self,
    const QDateTime *dateTime,
    const QString *format) {
  return new QString(self->toString(*dateTime, *format));
}

//  QString QLocale::toString(QDate date, QStringView format) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale8toStringE5QDate11QStringView(
    const QLocale *self,
    const QDate *date,
    const QString *format) {
  return new QString(self->toString(*date, QStringView(*format)));
}

//  QString QLocale::toString(QTime time, QStringView format) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale8toStringE5QTime11QStringView(
    const QLocale *self,
    const QTime *time,
    const QString *format) {
  return new QString(self->toString(*time, QStringView(*format)));
}

//  QString QLocale::toString(const QDateTime &dateTime, QStringView format)
//      const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale8toStringERK9QDateTime11QStringView(
    const QLocale *self,
    const QDateTime *dateTime,
    const QString *format) {
  return new QString(self->toString(*dateTime, QStringView(*format)));
}

//  QString QLocale::toString(QDate date, FormatType format) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale8toStringE5QDateNS_10FormatTypeE(
    const QLocale *self,
    const QDate *date,
    QLocale::FormatType format) {
  return new QString(self->toString(*date, format));
}

//  QString QLocale::toString(QTime time, FormatType format) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale8toStringE5QTimeNS_10FormatTypeE(
    const QLocale *self,
    const QTime *time,
    QLocale::FormatType format) {
  return new QString(self->toString(*time, format));
}

//  QString QLocale::toString(const QDateTime &dateTime, FormatType format)
//      const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale8toStringERK9QDateTimeNS_10FormatTypeE(
    const QLocale *self,
    const QDateTime *dateTime,
    QLocale::FormatType format) {
  return new QString(self->toString(*dateTime, format));
}

//  QString QLocale::toString(QDate date, QStringView format, QCalendar cal)
//      const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale8toStringE5QDate11QStringView9QCalendar(
    const QLocale *self,
    const QDate *date,
    const QString *format,
    const QCalendar *cal) {
  return new QString(self->toString(*date, QStringView(*format), *cal));
}

//  QString QLocale::toString(QDate date, FormatType format, QCalendar cal)
//      const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale8toStringE5QDateNS_10FormatTypeE9QCalendar(
    const QLocale *self,
    const QDate *date,
    QLocale::FormatType format,
    const QCalendar *cal) {
  return new QString(self->toString(*date, format, *cal));
}

//  QString QLocale::toString(const QDateTime &dateTime, FormatType format,
//      QCalendar cal) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale8toStringERK9QDateTimeNS_10FormatTypeE9QCalendar(
    const QLocale *self,
    const QDateTime *dateTime,
    QLocale::FormatType format,
    const QCalendar *cal) {
  return new QString(self->toString(*dateTime, format, *cal));
}

//  QString QLocale::toString(const QDateTime &dateTime, QStringView format,
//      QCalendar cal) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale8toStringERK9QDateTime11QStringView9QCalendar(
    const QLocale *self,
    const QDateTime *dateTime,
    const QString *format,
    const QCalendar *cal) {
  return new QString(self->toString(*dateTime, QStringView(*format), *cal));
}

//  QString QLocale::dateFormat(FormatType format) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale10dateFormatENS_10FormatTypeE(
    const QLocale *self,
    QLocale::FormatType format) {
  return new QString(self->dateFormat(format));
}

//  QString QLocale::timeFormat(FormatType format) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale10timeFormatENS_10FormatTypeE(
    const QLocale *self,
    QLocale::FormatType format) {
  return new QString(self->timeFormat(format));
}

//  QString QLocale::dateTimeFormat(FormatType format) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale14dateTimeFormatENS_10FormatTypeE(
    const QLocale *self,
    QLocale::FormatType format) {
  return new QString(self->dateTimeFormat(format));
}

#if QT_CONFIG(datestring)
//  QTime QLocale::toTime(const QString &string, FormatType a1) const
extern "C" Q_DECL_EXPORT
QTime *ritual_ZNK7QLocale6toTimeERK7QStringNS_10FormatTypeE(
    const QLocale *self,
    const QString *string,
    QLocale::FormatType a1) {
  return new QTime(self->toTime(*string, a1));
}
#endif  // QT_CONFIG(datestring)

#if QT_CONFIG(datestring)
//  QTime QLocale::toTime(const QString &string, const QString &format) const
extern "C" Q_DECL_EXPORT
QTime *ritual_ZNK7QLocale6toTimeERK7QStringS2_(
    const QLocale *self,
    const QString *string,
    const QString *format) {
  return new QTime(self->toTime(*string, *format));
}
#endif  // QT_CONFIG(datestring)

#if QT_CONFIG(datestring)
//  QDate QLocale::toDate(const QString &string, FormatType a1, int baseYear)
//      const
extern "C" Q_DECL_EXPORT
QDate *ritual_ZNK7QLocale6toDateERK7QStringNS_10FormatTypeEi(
    const QLocale *self,
    const QString *string,
    QLocale::FormatType a1,
    int baseYear) {
  return new QDate(self->toDate(*string, a1, baseYear));
}
#endif  // QT_CONFIG(datestring)

#if QT_CONFIG(datestring)
//  QDate QLocale::toDate(const QString &string, const QString &format, int
//      baseYear) const
extern "C" Q_DECL_EXPORT
QDate *ritual_ZNK7QLocale6toDateERK7QStringS2_i(
    const QLocale *self,
    const QString *string,
    const QString *format,
    int baseYear) {
  return new QDate(self->toDate(*string, *format, baseYear));
}
#endif  // QT_CONFIG(datestring)

#if QT_CONFIG(datestring)
//  QDateTime QLocale::toDateTime(const QString &string, FormatType format,
//      int baseYear) const
extern "C" Q_DECL_EXPORT
QDateTime *ritual_ZNK7QLocale10toDateTimeERK7QStringNS_10FormatTypeEi(
    const QLocale *self,
    const QString *string,
    QLocale::FormatType format,
    int baseYear) {
  return new QDateTime(self->toDateTime(*string, format, baseYear));
}
#endif  // QT_CONFIG(datestring)

#if QT_CONFIG(datestring)
//  QDateTime QLocale::toDateTime(const QString &string, const QString
//      &format, int baseYear) const
extern "C" Q_DECL_EXPORT
QDateTime *ritual_ZNK7QLocale10toDateTimeERK7QStringS2_i(
    const QLocale *self,
    const QString *string,
    const QString *format,
    int baseYear) {
  return new QDateTime(self->toDateTime(*string, *format, baseYear));
}
#endif  // QT_CONFIG(datestring)

#if QT_CONFIG(datestring)
//  QDate QLocale::toDate(const QString &string, FormatType format, QCalendar
//      cal, int baseYear) const
extern "C" Q_DECL_EXPORT
QDate *ritual_ZNK7QLocale6toDateERK7QStringNS_10FormatTypeE9QCalendari(
    const QLocale *self,
    const QString *string,
    QLocale::FormatType format,
    const QCalendar *cal,
    int baseYear) {
  return new QDate(self->toDate(*string, format, *cal, baseYear));
}
#endif  // QT_CONFIG(datestring)

#if QT_CONFIG(datestring)
//  QDate QLocale::toDate(const QString &string, const QString &format,
//      QCalendar cal, int baseYear) const
extern "C" Q_DECL_EXPORT
QDate *ritual_ZNK7QLocale6toDateERK7QStringS2_9QCalendari(
    const QLocale *self,
    const QString *string,
    const QString *format,
    const QCalendar *cal,
    int baseYear) {
  return new QDate(self->toDate(*string, *format, *cal, baseYear));
}
#endif  // QT_CONFIG(datestring)

#if QT_CONFIG(datestring)
//  QDateTime QLocale::toDateTime(const QString &string, FormatType format,
//      QCalendar cal, int baseYear) const
extern "C" Q_DECL_EXPORT
QDateTime *ritual_ZNK7QLocale10toDateTimeERK7QStringNS_10FormatTypeE9QCalendari(
    const QLocale *self,
    const QString *string,
    QLocale::FormatType format,
    const QCalendar *cal,
    int baseYear) {
  return new QDateTime(self->toDateTime(*string, format, *cal, baseYear));
}
#endif  // QT_CONFIG(datestring)

#if QT_CONFIG(datestring)
//  QDateTime QLocale::toDateTime(const QString &string, const QString
//      &format, QCalendar cal, int baseYear) const
extern "C" Q_DECL_EXPORT
QDateTime *ritual_ZNK7QLocale10toDateTimeERK7QStringS2_9QCalendari(
    const QLocale *self,
    const QString *string,
    const QString *format,
    const QCalendar *cal,
    int baseYear) {
  return new QDateTime(self->toDateTime(*string, *format, *cal, baseYear));
}
#endif  // QT_CONFIG(datestring)

//  QString QLocale::decimalPoint() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale12decimalPointEv(const QLocale *self) {
  return new QString(self->decimalPoint());
}

//  QString QLocale::groupSeparator() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale14groupSeparatorEv(const QLocale *self) {
  return new QString(self->groupSeparator());
}

//  QString QLocale::percent() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale7percentEv(const QLocale *self) {
  return new QString(self->percent());
}

//  QString QLocale::zeroDigit() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale9zeroDigitEv(const QLocale *self) {
  return new QString(self->zeroDigit());
}

//  QString QLocale::negativeSign() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale12negativeSignEv(const QLocale *self) {
  return new QString(self->negativeSign());
}

//  QString QLocale::positiveSign() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale12positiveSignEv(const QLocale *self) {
  return new QString(self->positiveSign());
}

//  QString QLocale::exponential() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale11exponentialEv(const QLocale *self) {
  return new QString(self->exponential());
}

//  QString QLocale::monthName(int a0, FormatType format) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale9monthNameEiNS_10FormatTypeE(
    const QLocale *self,
    int a0,
    QLocale::FormatType format) {
  return new QString(self->monthName(a0, format));
}

//  QString QLocale::standaloneMonthName(int a0, FormatType format) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale19standaloneMonthNameEiNS_10FormatTypeE(
    const QLocale *self,
    int a0,
    QLocale::FormatType format) {
  return new QString(self->standaloneMonthName(a0, format));
}

//  QString QLocale::dayName(int a0, FormatType format) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale7dayNameEiNS_10FormatTypeE(
    const QLocale *self,
    int a0,
    QLocale::FormatType format) {
  return new QString(self->dayName(a0, format));
}

//  QString QLocale::standaloneDayName(int a0, FormatType format) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale17standaloneDayNameEiNS_10FormatTypeE(
    const QLocale *self,
    int a0,
    QLocale::FormatType format) {
  return new QString(self->standaloneDayName(a0, format));
}

//  Qt::DayOfWeek QLocale::firstDayOfWeek() const
extern "C" Q_DECL_EXPORT
Qt::DayOfWeek ritual_ZNK7QLocale14firstDayOfWeekEv(const QLocale *self) {
  return self->firstDayOfWeek();
}

//  QList<Qt::DayOfWeek> QLocale::weekdays() const
extern "C" Q_DECL_EXPORT
QList<Qt::DayOfWeek> *ritual_ZNK7QLocale8weekdaysEv(const QLocale *self) {
  return new QList<Qt::DayOfWeek>(self->weekdays());
}

//  QString QLocale::amText() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale6amTextEv(const QLocale *self) {
  return new QString(self->amText());
}

//  QString QLocale::pmText() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale6pmTextEv(const QLocale *self) {
  return new QString(self->pmText());
}

//  MeasurementSystem QLocale::measurementSystem() const
extern "C" Q_DECL_EXPORT
QLocale::MeasurementSystem ritual_ZNK7QLocale17measurementSystemEv(
    const QLocale *self) {
  return self->measurementSystem();
}

//  QLocale QLocale::collation() const
extern "C" Q_DECL_EXPORT
QLocale *ritual_ZNK7QLocale9collationEv(const QLocale *self) {
  return new QLocale(self->collation());
}

//  Qt::LayoutDirection QLocale::textDirection() const
extern "C" Q_DECL_EXPORT
Qt::LayoutDirection ritual_ZNK7QLocale13textDirectionEv(
    const QLocale *self) {
  return self->textDirection();
}

//  QString QLocale::toUpper(const QString &str) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale7toUpperERK7QString(
    const QLocale *self,
    const QString *str) {
  return new QString(self->toUpper(*str));
}

//  QString QLocale::toLower(const QString &str) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale7toLowerERK7QString(
    const QLocale *self,
    const QString *str) {
  return new QString(self->toLower(*str));
}

//  QString QLocale::currencySymbol(CurrencySymbolFormat a0) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale14currencySymbolENS_20CurrencySymbolFormatE(
    const QLocale *self,
    QLocale::CurrencySymbolFormat a0) {
  return new QString(self->currencySymbol(a0));
}

//  QString QLocale::toCurrencyString(qlonglong a0, const QString &symbol)
//      const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale16toCurrencyStringExRK7QString(
    const QLocale *self,
    qlonglong a0,
    const QString *symbol) {
  return new QString(self->toCurrencyString(a0, *symbol));
}

//  QString QLocale::toCurrencyString(qulonglong a0, const QString &symbol)
//      const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale16toCurrencyStringEyRK7QString(
    const QLocale *self,
    qulonglong a0,
    const QString *symbol) {
  return new QString(self->toCurrencyString(a0, *symbol));
}

//  QString QLocale::toCurrencyString(short i, const QString &symbol) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale16toCurrencyStringEsRK7QString(
    const QLocale *self,
    short i,
    const QString *symbol) {
  return new QString(self->toCurrencyString(i, *symbol));
}

//  QString QLocale::toCurrencyString(ushort i, const QString &symbol) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale16toCurrencyStringEtRK7QString(
    const QLocale *self,
    ushort i,
    const QString *symbol) {
  return new QString(self->toCurrencyString(i, *symbol));
}

//  QString QLocale::toCurrencyString(int i, const QString &symbol) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale16toCurrencyStringEiRK7QString(
    const QLocale *self,
    int i,
    const QString *symbol) {
  return new QString(self->toCurrencyString(i, *symbol));
}

//  QString QLocale::toCurrencyString(uint i, const QString &symbol) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale16toCurrencyStringEjRK7QString(
    const QLocale *self,
    uint i,
    const QString *symbol) {
  return new QString(self->toCurrencyString(i, *symbol));
}

//  QString QLocale::toCurrencyString(double a0, const QString &symbol, int
//      precision) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale16toCurrencyStringEdRK7QStringi(
    const QLocale *self,
    double a0,
    const QString *symbol,
    int precision) {
  return new QString(self->toCurrencyString(a0, *symbol, precision));
}

//  QString QLocale::toCurrencyString(float i, const QString &symbol, int
//      precision) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale16toCurrencyStringEfRK7QStringi(
    const QLocale *self,
    float i,
    const QString *symbol,
    int precision) {
  return new QString(self->toCurrencyString(i, *symbol, precision));
}

//  QString QLocale::formattedDataSize(qint64 bytes, int precision,
//      DataSizeFormats format) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale17formattedDataSizeExi6QFlagsINS_14DataSizeFormatEE(
    const QLocale *self,
    qint64 bytes,
    int precision,
    int format) {
  return new QString(
      self->formattedDataSize(
          bytes,
          precision,
          QFlags<QLocale::DataSizeFormat>::fromInt(format)));
}

//  QStringList QLocale::uiLanguages(TagSeparator separator) const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK7QLocale11uiLanguagesENS_12TagSeparatorE(
    const QLocale *self,
    QLocale::TagSeparator separator) {
  return new QList<QString>(self->uiLanguages(separator));
}

//  QString QLocale::languageToCode(Language language, LanguageCodeTypes
//      codeTypes)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN7QLocale14languageToCodeENS_8LanguageE6QFlagsINS_16LanguageCodeTypeEE(
    QLocale::Language language,
    int codeTypes) {
  return new QString(
      QLocale::languageToCode(
          language,
          QFlags<QLocale::LanguageCodeType>::fromInt(codeTypes)));
}

//  Language QLocale::codeToLanguage(QStringView languageCode,
//      LanguageCodeTypes codeTypes)
extern "C" Q_DECL_EXPORT
QLocale::Language ritual_ZN7QLocale14codeToLanguageE11QStringView6QFlagsINS_16LanguageCodeTypeEE(
    const QString *languageCode,
    int codeTypes) {
  return QLocale::codeToLanguage(
      QStringView(*languageCode),
      QFlags<QLocale::LanguageCodeType>::fromInt(codeTypes));
}

//  QString QLocale::territoryToCode(Territory territory)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN7QLocale15territoryToCodeENS_7CountryE(
    QLocale::Territory territory) {
  return new QString(QLocale::territoryToCode(territory));
}

//  Territory QLocale::codeToTerritory(QStringView territoryCode)
extern "C" Q_DECL_EXPORT
QLocale::Territory *ritual_ZN7QLocale15codeToTerritoryE11QStringView(
    const QString *territoryCode) {
  return new QLocale::Territory(
      QLocale::codeToTerritory(
          QStringView(*territoryCode)));
}

#if QT_DEPRECATED_SINCE(6, 6)
//  QString QLocale::countryToCode(Country country)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN7QLocale13countryToCodeENS_7CountryE(
    QLocale::Country country) {
  return new QString(QLocale::countryToCode(country));
}
#endif  // QT_DEPRECATED_SINCE(6, 6)

#if QT_DEPRECATED_SINCE(6, 6)
//  Country QLocale::codeToCountry(QStringView countryCode)
extern "C" Q_DECL_EXPORT
QLocale::Country ritual_ZN7QLocale13codeToCountryE11QStringView(
    const QString *countryCode) {
  return QLocale::codeToCountry(QStringView(*countryCode));
}
#endif  // QT_DEPRECATED_SINCE(6, 6)

//  QString QLocale::scriptToCode(Script script)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN7QLocale12scriptToCodeENS_6ScriptE(
    QLocale::Script script) {
  return new QString(QLocale::scriptToCode(script));
}

//  Script QLocale::codeToScript(QStringView scriptCode)
extern "C" Q_DECL_EXPORT
QLocale::Script ritual_ZN7QLocale12codeToScriptE11QStringView(
    const QString *scriptCode) {
  return QLocale::codeToScript(QStringView(*scriptCode));
}

//  QString QLocale::languageToString(Language language)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN7QLocale16languageToStringENS_8LanguageE(
    QLocale::Language language) {
  return new QString(QLocale::languageToString(language));
}

//  QString QLocale::territoryToString(Territory territory)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN7QLocale17territoryToStringENS_7CountryE(
    QLocale::Territory territory) {
  return new QString(QLocale::territoryToString(territory));
}

#if QT_DEPRECATED_SINCE(6, 6)
//  QString QLocale::countryToString(Country country)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN7QLocale15countryToStringENS_7CountryE(
    QLocale::Country country) {
  return new QString(QLocale::countryToString(country));
}
#endif  // QT_DEPRECATED_SINCE(6, 6)

//  QString QLocale::scriptToString(Script script)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN7QLocale14scriptToStringENS_6ScriptE(
    QLocale::Script script) {
  return new QString(QLocale::scriptToString(script));
}

//  void QLocale::setDefault(const QLocale &locale)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QLocale10setDefaultERKS_(const QLocale *locale) {
  QLocale::setDefault(*locale);
}

//  QLocale QLocale::c()
extern "C" Q_DECL_EXPORT
QLocale *ritual_ZN7QLocale1cEv() {
  return new QLocale(QLocale::c());
}

//  QLocale QLocale::system()
extern "C" Q_DECL_EXPORT
QLocale *ritual_ZN7QLocale6systemEv() {
  return new QLocale(QLocale::system());
}

//  QList<QLocale> QLocale::matchingLocales(QLocale::Language language,
//      QLocale::Script script, QLocale::Territory territory)
extern "C" Q_DECL_EXPORT
QList<QLocale> *ritual_ZN7QLocale15matchingLocalesENS_8LanguageENS_6ScriptENS_7CountryE(
    QLocale::Language language,
    QLocale::Script script,
    QLocale::Territory territory) {
  return new QList<QLocale>(
      QLocale::matchingLocales(
          language,
          script,
          territory));
}

#if QT_DEPRECATED_SINCE(6, 6)
//  QList<Country> QLocale::countriesForLanguage(Language lang)
extern "C" Q_DECL_EXPORT
QList<QLocale::Country> *ritual_ZN7QLocale20countriesForLanguageENS_8LanguageE(
    QLocale::Language lang) {
  return new QList<QLocale::Country>(QLocale::countriesForLanguage(lang));
}
#endif  // QT_DEPRECATED_SINCE(6, 6)

//  void QLocale::setNumberOptions(NumberOptions options)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QLocale16setNumberOptionsE6QFlagsINS_12NumberOptionEE(
    QLocale *self,
    int options) {
  self->setNumberOptions(QFlags<QLocale::NumberOption>::fromInt(options));
}

//  NumberOptions QLocale::numberOptions() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7QLocale13numberOptionsEv(const QLocale *self) {
  return static_cast<int>(self->numberOptions().toInt());
}

//  QString QLocale::quoteString(const QString &str, QuotationStyle style)
//      const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale11quoteStringERK7QStringNS_14QuotationStyleE(
    const QLocale *self,
    const QString *str,
    QLocale::QuotationStyle style) {
  return new QString(self->quoteString(*str, style));
}

//  QString QLocale::quoteString(QStringView str, QuotationStyle style) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale11quoteStringE11QStringViewNS_14QuotationStyleE(
    const QLocale *self,
    const QString *str,
    QLocale::QuotationStyle style) {
  return new QString(self->quoteString(QStringView(*str), style));
}

//  QString QLocale::createSeparatedList(const QStringList &strl) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QLocale19createSeparatedListERK5QListI7QStringE(
    const QLocale *self,
    const QList<QString> *strl) {
  return new QString(self->createSeparatedList(*strl));
}



//  bool operator==(const QLocale &lhs, const QLocale &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK7QLocaleS1_(const QLocale *lhs, const QLocale *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QLocale &lhs, const QLocale &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK7QLocaleS1_(const QLocale *lhs, const QLocale *rhs) {
  return operator!=(*lhs, *rhs);
}

//  bool operator==(const QLocale &lhs, const Language &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK7QLocaleRKNS_8LanguageE(
    const QLocale *lhs,
    const QLocale::Language *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QLocale &lhs, const Language &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK7QLocaleRKNS_8LanguageE(
    const QLocale *lhs,
    const QLocale::Language *rhs) {
  return operator!=(*lhs, *rhs);
}

//  bool operator==(const Language &lhs, const QLocale &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKN7QLocale8LanguageERKS_(
    const QLocale::Language *lhs,
    const QLocale *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const Language &lhs, const QLocale &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRKN7QLocale8LanguageERKS_(
    const QLocale::Language *lhs,
    const QLocale *rhs) {
  return operator!=(*lhs, *rhs);
}

//  QList<QLocale>::QList()
extern "C" Q_DECL_EXPORT
QList<QLocale> *ritual_list_make_QLocale() {
  return new QList<QLocale>();
}

//  void QList<QLocale>::append(const QLocale &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QLocale(QList<QLocale> *self, const QLocale *element) {
  self->append(*element);
}

//  qsizetype QList<QLocale>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QLocale(const QList<QLocale> *self) {
  return self->size();
}

//  const QLocale &QList<QLocale>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QLocale *ritual_list_at_QLocale(
    const QList<QLocale> *self,
    long long index) {
  return new QLocale(self->at(index));
}

//  QList<QLocale>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QLocale(QList<QLocale> *self) {
  delete self;
}

//  a QLocale::Territory a ritual of QLocale gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QLocale__QLocale_Territory(QLocale::Territory *self) {
  delete self;
}

//  a QList<Qt::DayOfWeek> a ritual of QLocale gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QLocale__QList_Qt_DayOfWeek(QList<Qt::DayOfWeek> *self) {
  delete self;
}

//  a QList<QLocale::Country> a ritual of QLocale gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QLocale__QList_QLocale_Country(
    QList<QLocale::Country> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QList<QLocale::Country>::QList()
extern "C" Q_DECL_EXPORT
QList<QLocale::Country> *ritual_list_make_QLocale__Country() {
  return new QList<QLocale::Country>();
}

//  void QList<QLocale::Country>::append(const QLocale::Country &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QLocale__Country(
    QList<QLocale::Country> *self,
    QLocale::Country element) {
  self->append(element);
}

//  qsizetype QList<QLocale::Country>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QLocale__Country(
    const QList<QLocale::Country> *self) {
  return self->size();
}

//  const QLocale::Country &QList<QLocale::Country>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QLocale::Country ritual_list_at_QLocale__Country(
    const QList<QLocale::Country> *self,
    long long index) {
  return self->at(index);
}

//  QList<QLocale::Country>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QLocale__Country(QList<QLocale::Country> *self) {
  delete self;
}

//  Added by hand on 2026-12-07, for QLocale.weekdays: the rituals of Qt's
//  'QList<Qt::DayOfWeek>', the list of the enum Qt declares in its
//  namespace 'Qt' and no class, so that no class's ritual file has them:
//  ListExpert writes the rituals of a list of an enum into the ritual file
//  of the class declaring the enum. These are its rituals in that shape,
//  here beside the one function of QtCore giving such a list. A member
//  crosses as its number, an 'int', which C++ keeps a Qt::DayOfWeek in.

//  QList<Qt::DayOfWeek>::QList()
extern "C" Q_DECL_EXPORT
QList<Qt::DayOfWeek> *ritual_cute_day_of_week_list_make() {
  return new QList<Qt::DayOfWeek>();
}

//  the QMetaType of QList<Qt::DayOfWeek>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_cute_day_of_week_list_meta_type() {
  return new QMetaType(
      QMetaType::fromType<QList<Qt::DayOfWeek>>());
}

//  the QMetaSequence of QList<Qt::DayOfWeek>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_cute_day_of_week_list_meta_sequence() {
  return new QMetaSequence(
      QMetaSequence::fromContainer<QList<Qt::DayOfWeek>>());
}

//  void QList<Qt::DayOfWeek>::append(const Qt::DayOfWeek &value)
extern "C" Q_DECL_EXPORT
void ritual_cute_day_of_week_list_add(
    QList<Qt::DayOfWeek> *self,
    int element) {
  self->append(static_cast<Qt::DayOfWeek>(element));
}

//  qsizetype QList<Qt::DayOfWeek>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_cute_day_of_week_list_size(
    const QList<Qt::DayOfWeek> *self) {
  return self->size();
}

//  const Qt::DayOfWeek &QList<Qt::DayOfWeek>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
int ritual_cute_day_of_week_list_at(
    const QList<Qt::DayOfWeek> *self,
    long long index) {
  return static_cast<int>(self->at(index));
}

//  QList<Qt::DayOfWeek>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_cute_day_of_week_list_drop(QList<Qt::DayOfWeek> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QLocale, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLocale() {
  return new QMetaType(QMetaType::fromType<QLocale>());
}

//  the meta-object moc wrote for QLocale, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QLocale() {
  return &QLocale::staticMetaObject;
}

//  the QMetaType of QList<QLocale>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QLocale() {
  return new QMetaType(QMetaType::fromType<QList<QLocale>>());
}

//  the QMetaSequence of QList<QLocale>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QLocale() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QLocale>>());
}

//  the QMetaType of QList<QLocale::Country>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QLocale__Country() {
  return new QMetaType(QMetaType::fromType<QList<QLocale::Country>>());
}

//  the QMetaSequence of QList<QLocale::Country>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QLocale__Country() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QLocale::Country>>());
}
