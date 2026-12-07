//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qlocale_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qlocale_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstringview.h>
#include <QtCore/qstring.h>

//  void QLocaleData::NumericData::setZero(QStringView zero)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QLocaleData11NumericData7setZeroE11QStringView(
    QLocaleData::NumericData *self,
    const QString *zero) {
  self->setZero(QStringView(*zero));
}

//  qsizetype QLocaleData::NumericData::zeroWidth() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK11QLocaleData11NumericData9zeroWidthEv(
    const QLocaleData::NumericData *self) {
  return self->zeroWidth();
}

//  const GroupSizes &QLocaleData::NumericData::groupSizes() const
extern "C" Q_DECL_EXPORT
QLocaleData::GroupSizes *ritual_ZNK11QLocaleData11NumericData10groupSizesEv(
    const QLocaleData::NumericData *self) {
  return new QLocaleData::GroupSizes(self->groupSizes());
}

//  bool QLocaleData::NumericData::isValid(NumberMode mode) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QLocaleData11NumericData7isValidENS_10NumberModeE(
    const QLocaleData::NumericData *self,
    QLocaleData::NumberMode mode) {
  return self->isValid(mode);
}

//  qint8 QLocaleData::NumericData::digitValue(char32_t digit) const
extern "C" Q_DECL_EXPORT
qint8 ritual_ZNK11QLocaleData11NumericData10digitValueEDi(
    const QLocaleData::NumericData *self,
    char32_t digit) {
  return self->digitValue(digit);
}

//  bool QLocaleData::NumericData::fractionalIsGroup() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QLocaleData11NumericData17fractionalIsGroupEv(
    const QLocaleData::NumericData *self) {
  return self->fractionalIsGroup();
}

//  QLocaleData::NumericData::~NumericData()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QLocaleData11NumericDataD1Ev(
    QLocaleData::NumericData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QLocaleData::NumericData::NumericData(const QLocaleData::NumericData
//      &other)
extern "C" Q_DECL_EXPORT
QLocaleData::NumericData *ritual_ZN11QLocaleData11NumericDataC1ERKS0_(
    const QLocaleData::NumericData *other) {
  return new QLocaleData::NumericData(*other);
}

#if !defined(QT_NO_SYSTEMLOCALE)
//  reads the data member QString QLocaleData::NumericData::sysDecimal
extern "C" Q_DECL_EXPORT
QString *ritual_get_11QLocaleData11NumericData10sysDecimal(
    QLocaleData::NumericData *self) {
  return new QString(self->sysDecimal);
}
#endif  // !defined(QT_NO_SYSTEMLOCALE)

#if !defined(QT_NO_SYSTEMLOCALE)
//  writes the data member QString QLocaleData::NumericData::sysDecimal
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData11NumericData10sysDecimal(
    QLocaleData::NumericData *self,
    const QString *value) {
  self->sysDecimal = *value;
}
#endif  // !defined(QT_NO_SYSTEMLOCALE)

#if !defined(QT_NO_SYSTEMLOCALE)
//  reads the data member QString QLocaleData::NumericData::sysGroup
extern "C" Q_DECL_EXPORT
QString *ritual_get_11QLocaleData11NumericData8sysGroup(
    QLocaleData::NumericData *self) {
  return new QString(self->sysGroup);
}
#endif  // !defined(QT_NO_SYSTEMLOCALE)

#if !defined(QT_NO_SYSTEMLOCALE)
//  writes the data member QString QLocaleData::NumericData::sysGroup
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData11NumericData8sysGroup(
    QLocaleData::NumericData *self,
    const QString *value) {
  self->sysGroup = *value;
}
#endif  // !defined(QT_NO_SYSTEMLOCALE)

#if !defined(QT_NO_SYSTEMLOCALE)
//  reads the data member QString QLocaleData::NumericData::sysMinus
extern "C" Q_DECL_EXPORT
QString *ritual_get_11QLocaleData11NumericData8sysMinus(
    QLocaleData::NumericData *self) {
  return new QString(self->sysMinus);
}
#endif  // !defined(QT_NO_SYSTEMLOCALE)

#if !defined(QT_NO_SYSTEMLOCALE)
//  writes the data member QString QLocaleData::NumericData::sysMinus
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData11NumericData8sysMinus(
    QLocaleData::NumericData *self,
    const QString *value) {
  self->sysMinus = *value;
}
#endif  // !defined(QT_NO_SYSTEMLOCALE)

#if !defined(QT_NO_SYSTEMLOCALE)
//  reads the data member QString QLocaleData::NumericData::sysPlus
extern "C" Q_DECL_EXPORT
QString *ritual_get_11QLocaleData11NumericData7sysPlus(
    QLocaleData::NumericData *self) {
  return new QString(self->sysPlus);
}
#endif  // !defined(QT_NO_SYSTEMLOCALE)

#if !defined(QT_NO_SYSTEMLOCALE)
//  writes the data member QString QLocaleData::NumericData::sysPlus
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData11NumericData7sysPlus(
    QLocaleData::NumericData *self,
    const QString *value) {
  self->sysPlus = *value;
}
#endif  // !defined(QT_NO_SYSTEMLOCALE)

//  reads the data member QStringView QLocaleData::NumericData::decimal
extern "C" Q_DECL_EXPORT
QString *ritual_get_11QLocaleData11NumericData7decimal(
    QLocaleData::NumericData *self) {
  return new QString(self->decimal.toString());
}

//  writes the data member QStringView QLocaleData::NumericData::decimal
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData11NumericData7decimal(
    QLocaleData::NumericData *self,
    const QString *value) {
  self->decimal = QStringView(*value);
}

//  reads the data member QStringView QLocaleData::NumericData::group
extern "C" Q_DECL_EXPORT
QString *ritual_get_11QLocaleData11NumericData5group(
    QLocaleData::NumericData *self) {
  return new QString(self->group.toString());
}

//  writes the data member QStringView QLocaleData::NumericData::group
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData11NumericData5group(
    QLocaleData::NumericData *self,
    const QString *value) {
  self->group = QStringView(*value);
}

//  reads the data member QStringView QLocaleData::NumericData::minus
extern "C" Q_DECL_EXPORT
QString *ritual_get_11QLocaleData11NumericData5minus(
    QLocaleData::NumericData *self) {
  return new QString(self->minus.toString());
}

//  writes the data member QStringView QLocaleData::NumericData::minus
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData11NumericData5minus(
    QLocaleData::NumericData *self,
    const QString *value) {
  self->minus = QStringView(*value);
}

//  reads the data member QStringView QLocaleData::NumericData::plus
extern "C" Q_DECL_EXPORT
QString *ritual_get_11QLocaleData11NumericData4plus(
    QLocaleData::NumericData *self) {
  return new QString(self->plus.toString());
}

//  writes the data member QStringView QLocaleData::NumericData::plus
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData11NumericData4plus(
    QLocaleData::NumericData *self,
    const QString *value) {
  self->plus = QStringView(*value);
}

//  reads the data member QStringView QLocaleData::NumericData::exponent
extern "C" Q_DECL_EXPORT
QString *ritual_get_11QLocaleData11NumericData8exponent(
    QLocaleData::NumericData *self) {
  return new QString(self->exponent.toString());
}

//  writes the data member QStringView QLocaleData::NumericData::exponent
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData11NumericData8exponent(
    QLocaleData::NumericData *self,
    const QString *value) {
  self->exponent = QStringView(*value);
}

//  reads the data member const GroupSizes QLocaleData::NumericData::grouping
extern "C" Q_DECL_EXPORT
QLocaleData::GroupSizes *ritual_get_11QLocaleData11NumericData8grouping(
    QLocaleData::NumericData *self) {
  return new QLocaleData::GroupSizes(self->grouping);
}

//  reads the data member char32_t QLocaleData::NumericData::zeroUcs
extern "C" Q_DECL_EXPORT
char32_t ritual_get_11QLocaleData11NumericData7zeroUcs(
    QLocaleData::NumericData *self) {
  return self->zeroUcs;
}

//  writes the data member char32_t QLocaleData::NumericData::zeroUcs
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData11NumericData7zeroUcs(
    QLocaleData::NumericData *self,
    char32_t value) {
  self->zeroUcs = value;
}

//  reads the data member qint8 QLocaleData::NumericData::zeroLen
extern "C" Q_DECL_EXPORT
qint8 ritual_get_11QLocaleData11NumericData7zeroLen(
    QLocaleData::NumericData *self) {
  return self->zeroLen;
}

//  writes the data member qint8 QLocaleData::NumericData::zeroLen
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData11NumericData7zeroLen(
    QLocaleData::NumericData *self,
    qint8 value) {
  self->zeroLen = value;
}

//  reads the data member bool QLocaleData::NumericData::exponentCyrillic
extern "C" Q_DECL_EXPORT
bool ritual_get_11QLocaleData11NumericData16exponentCyrillic(
    QLocaleData::NumericData *self) {
  return self->exponentCyrillic;
}

//  writes the data member bool QLocaleData::NumericData::exponentCyrillic
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData11NumericData16exponentCyrillic(
    QLocaleData::NumericData *self,
    bool value) {
  self->exponentCyrillic = value;
}

//  reads the data member const bool QLocaleData::NumericData::isC
extern "C" Q_DECL_EXPORT
bool ritual_get_11QLocaleData11NumericData3isC(
    QLocaleData::NumericData *self) {
  return self->isC;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QLocaleData::NumericData, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLocaleData_NumericData() {
  return new QMetaType(QMetaType::fromType<QLocaleData::NumericData>());
}
