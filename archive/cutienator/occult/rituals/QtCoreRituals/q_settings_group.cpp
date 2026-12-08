//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qsettings_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(settings)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qsettings_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  QSettingsGroup::QSettingsGroup()
extern "C" Q_DECL_EXPORT
QSettingsGroup *ritual_ZN14QSettingsGroupC1Ev() {
  return new QSettingsGroup();
}

//  QSettingsGroup::QSettingsGroup(const QString &s)
extern "C" Q_DECL_EXPORT
QSettingsGroup *ritual_ZN14QSettingsGroupC1ERK7QString(const QString *s) {
  return new QSettingsGroup(*s);
}

//  QSettingsGroup::QSettingsGroup(const QString &s, bool guessArraySize)
extern "C" Q_DECL_EXPORT
QSettingsGroup *ritual_ZN14QSettingsGroupC1ERK7QStringb(
    const QString *s,
    bool guessArraySize) {
  return new QSettingsGroup(*s, guessArraySize);
}

//  QString QSettingsGroup::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK14QSettingsGroup4nameEv(const QSettingsGroup *self) {
  return new QString(self->name());
}

//  QString QSettingsGroup::toString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK14QSettingsGroup8toStringEv(const QSettingsGroup *self) {
  return new QString(self->toString());
}

//  bool QSettingsGroup::isArray() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QSettingsGroup7isArrayEv(const QSettingsGroup *self) {
  return self->isArray();
}

//  qsizetype QSettingsGroup::arraySizeGuess() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK14QSettingsGroup14arraySizeGuessEv(
    const QSettingsGroup *self) {
  return self->arraySizeGuess();
}

//  void QSettingsGroup::setArrayIndex(qsizetype i)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSettingsGroup13setArrayIndexEx(
    QSettingsGroup *self,
    qsizetype i) {
  self->setArrayIndex(i);
}

//  QSettingsGroup::~QSettingsGroup()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSettingsGroupD1Ev(QSettingsGroup *self) {
  delete self;
}

#endif  // QT_CONFIG(settings)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(settings)

//  QSettingsGroup::QSettingsGroup(const QSettingsGroup &other)
extern "C" Q_DECL_EXPORT
QSettingsGroup *ritual_ZN14QSettingsGroupC1ERKS_(
    const QSettingsGroup *other) {
  return new QSettingsGroup(*other);
}

//  reads the data member QString QSettingsGroup::str
extern "C" Q_DECL_EXPORT
QString *ritual_get_14QSettingsGroup3str(QSettingsGroup *self) {
  return new QString(self->str);
}

//  writes the data member QString QSettingsGroup::str
extern "C" Q_DECL_EXPORT
void ritual_set_14QSettingsGroup3str(
    QSettingsGroup *self,
    const QString *value) {
  self->str = *value;
}

//  reads the data member qsizetype QSettingsGroup::num
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_14QSettingsGroup3num(QSettingsGroup *self) {
  return self->num;
}

//  writes the data member qsizetype QSettingsGroup::num
extern "C" Q_DECL_EXPORT
void ritual_set_14QSettingsGroup3num(QSettingsGroup *self, qsizetype value) {
  self->num = value;
}

//  reads the data member qsizetype QSettingsGroup::maxNum
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_14QSettingsGroup6maxNum(QSettingsGroup *self) {
  return self->maxNum;
}

//  writes the data member qsizetype QSettingsGroup::maxNum
extern "C" Q_DECL_EXPORT
void ritual_set_14QSettingsGroup6maxNum(
    QSettingsGroup *self,
    qsizetype value) {
  self->maxNum = value;
}

#endif  // QT_CONFIG(settings)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(settings)

//  the QMetaType of QSettingsGroup, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSettingsGroup() {
  return new QMetaType(QMetaType::fromType<QSettingsGroup>());
}

#endif  // QT_CONFIG(settings)
