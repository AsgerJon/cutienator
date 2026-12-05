//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qspi_struct_marshallers_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#if __has_include(<QtGui/6.12.0/QtGui/private/qspi_struct_marshallers_p.h>)
#if QT_CONFIG(accessibility)
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qspi_struct_marshallers_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSpiMatchRule::~QSpiMatchRule()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSpiMatchRuleD1Ev(QSpiMatchRule *self) {
  delete self;
}

#endif  // QT_CONFIG(accessibility)
#endif  // __has_include(<QtGui/6.12.0/QtGui/private/qspi_struct_marshallers_p.h>)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if __has_include(<QtGui/6.12.0/QtGui/private/qspi_struct_marshallers_p.h>)
#if QT_CONFIG(accessibility)
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QSpiMatchRule::QSpiMatchRule()
extern "C" Q_DECL_EXPORT
QSpiMatchRule *ritual_ZN13QSpiMatchRuleC1Ev() {
  return new QSpiMatchRule();
}

//  QSpiMatchRule::QSpiMatchRule(const QSpiMatchRule &other)
extern "C" Q_DECL_EXPORT
QSpiMatchRule *ritual_ZN13QSpiMatchRuleC1ERKS_(const QSpiMatchRule *other) {
  return new QSpiMatchRule(*other);
}

//  reads the data member QSpiUIntList QSpiMatchRule::states
extern "C" Q_DECL_EXPORT
QList<unsigned int> *ritual_get_13QSpiMatchRule6states(QSpiMatchRule *self) {
  return &self->states;
}

//  writes the data member QSpiUIntList QSpiMatchRule::states
extern "C" Q_DECL_EXPORT
void ritual_set_13QSpiMatchRule6states(
    QSpiMatchRule *self,
    const QList<unsigned int> *value) {
  self->states = *value;
}

//  reads the data member int QSpiMatchRule::stateMatchType
extern "C" Q_DECL_EXPORT
int ritual_get_13QSpiMatchRule14stateMatchType(QSpiMatchRule *self) {
  return self->stateMatchType;
}

//  writes the data member int QSpiMatchRule::stateMatchType
extern "C" Q_DECL_EXPORT
void ritual_set_13QSpiMatchRule14stateMatchType(
    QSpiMatchRule *self,
    int value) {
  self->stateMatchType = value;
}

//  reads the data member int QSpiMatchRule::attributeMatchType
extern "C" Q_DECL_EXPORT
int ritual_get_13QSpiMatchRule18attributeMatchType(QSpiMatchRule *self) {
  return self->attributeMatchType;
}

//  writes the data member int QSpiMatchRule::attributeMatchType
extern "C" Q_DECL_EXPORT
void ritual_set_13QSpiMatchRule18attributeMatchType(
    QSpiMatchRule *self,
    int value) {
  self->attributeMatchType = value;
}

//  reads the data member QSpiIntList QSpiMatchRule::roles
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_13QSpiMatchRule5roles(QSpiMatchRule *self) {
  return &self->roles;
}

//  writes the data member QSpiIntList QSpiMatchRule::roles
extern "C" Q_DECL_EXPORT
void ritual_set_13QSpiMatchRule5roles(
    QSpiMatchRule *self,
    const QList<int> *value) {
  self->roles = *value;
}

//  reads the data member int QSpiMatchRule::roleMatchType
extern "C" Q_DECL_EXPORT
int ritual_get_13QSpiMatchRule13roleMatchType(QSpiMatchRule *self) {
  return self->roleMatchType;
}

//  writes the data member int QSpiMatchRule::roleMatchType
extern "C" Q_DECL_EXPORT
void ritual_set_13QSpiMatchRule13roleMatchType(
    QSpiMatchRule *self,
    int value) {
  self->roleMatchType = value;
}

//  reads the data member QStringList QSpiMatchRule::interfaces
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_13QSpiMatchRule10interfaces(QSpiMatchRule *self) {
  return &self->interfaces;
}

//  writes the data member QStringList QSpiMatchRule::interfaces
extern "C" Q_DECL_EXPORT
void ritual_set_13QSpiMatchRule10interfaces(
    QSpiMatchRule *self,
    const QList<QString> *value) {
  self->interfaces = *value;
}

//  reads the data member int QSpiMatchRule::interfaceMatchType
extern "C" Q_DECL_EXPORT
int ritual_get_13QSpiMatchRule18interfaceMatchType(QSpiMatchRule *self) {
  return self->interfaceMatchType;
}

//  writes the data member int QSpiMatchRule::interfaceMatchType
extern "C" Q_DECL_EXPORT
void ritual_set_13QSpiMatchRule18interfaceMatchType(
    QSpiMatchRule *self,
    int value) {
  self->interfaceMatchType = value;
}

//  reads the data member bool QSpiMatchRule::invert
extern "C" Q_DECL_EXPORT
bool ritual_get_13QSpiMatchRule6invert(QSpiMatchRule *self) {
  return self->invert;
}

//  writes the data member bool QSpiMatchRule::invert
extern "C" Q_DECL_EXPORT
void ritual_set_13QSpiMatchRule6invert(QSpiMatchRule *self, bool value) {
  self->invert = value;
}

#endif  // QT_CONFIG(accessibility)
#endif  // __has_include(<QtGui/6.12.0/QtGui/private/qspi_struct_marshallers_p.h>)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

#if __has_include(<QtGui/6.12.0/QtGui/private/qspi_struct_marshallers_p.h>)
#if QT_CONFIG(accessibility)

//  reads the data member QSpiAttributeSet QSpiMatchRule::attributes
extern "C" Q_DECL_EXPORT
QMap<QString, QString> *ritual_get_13QSpiMatchRule10attributes(
    QSpiMatchRule *self) {
  return &self->attributes;
}

//  writes the data member QSpiAttributeSet QSpiMatchRule::attributes
extern "C" Q_DECL_EXPORT
void ritual_set_13QSpiMatchRule10attributes(
    QSpiMatchRule *self,
    const QMap<QString, QString> *value) {
  self->attributes = *value;
}

#endif  // QT_CONFIG(accessibility)
#endif  // __has_include(<QtGui/6.12.0/QtGui/private/qspi_struct_marshallers_p.h>)
