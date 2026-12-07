//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qcssparser_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(cssparser)
#if !defined(QT_NO_CSSPARSER)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qcssparser_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QCss::Declaration::DeclarationData::DeclarationData()
extern "C" Q_DECL_EXPORT
QCss::Declaration::DeclarationData *ritual_ZN4QCss11Declaration15DeclarationDataC1Ev() {
  return new QCss::Declaration::DeclarationData();
}

//  QCss::Declaration::DeclarationData::~DeclarationData()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QCss11Declaration15DeclarationDataD1Ev(
    QCss::Declaration::DeclarationData *self) {
  delete self;
}

#endif  // !defined(QT_NO_CSSPARSER)
#endif  // QT_CONFIG(cssparser)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(cssparser)
#if !defined(QT_NO_CSSPARSER)
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtCore/qlist.h>

//  QCss::Declaration::DeclarationData::DeclarationData(const
//      QCss::Declaration::DeclarationData &other)
extern "C" Q_DECL_EXPORT
QCss::Declaration::DeclarationData *ritual_ZN4QCss11Declaration15DeclarationDataC1ERKS1_(
    const QCss::Declaration::DeclarationData *other) {
  return new QCss::Declaration::DeclarationData(*other);
}

//  reads the data member QString
//      QCss::Declaration::DeclarationData::property
extern "C" Q_DECL_EXPORT
QString *ritual_get_4QCss11Declaration15DeclarationData8property(
    QCss::Declaration::DeclarationData *self) {
  return new QString(self->property);
}

//  writes the data member QString
//      QCss::Declaration::DeclarationData::property
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss11Declaration15DeclarationData8property(
    QCss::Declaration::DeclarationData *self,
    const QString *value) {
  self->property = *value;
}

//  reads the data member Property
//      QCss::Declaration::DeclarationData::propertyId
extern "C" Q_DECL_EXPORT
QCss::Property ritual_get_4QCss11Declaration15DeclarationData10propertyId(
    QCss::Declaration::DeclarationData *self) {
  return self->propertyId;
}

//  writes the data member Property
//      QCss::Declaration::DeclarationData::propertyId
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss11Declaration15DeclarationData10propertyId(
    QCss::Declaration::DeclarationData *self,
    QCss::Property value) {
  self->propertyId = value;
}

//  reads the data member QList<Value>
//      QCss::Declaration::DeclarationData::values
extern "C" Q_DECL_EXPORT
QList<QCss::Value> *ritual_get_4QCss11Declaration15DeclarationData6values(
    QCss::Declaration::DeclarationData *self) {
  return &self->values;
}

//  writes the data member QList<Value>
//      QCss::Declaration::DeclarationData::values
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss11Declaration15DeclarationData6values(
    QCss::Declaration::DeclarationData *self,
    const QList<QCss::Value> *value) {
  self->values = *value;
}

//  reads the data member QVariant QCss::Declaration::DeclarationData::parsed
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_4QCss11Declaration15DeclarationData6parsed(
    QCss::Declaration::DeclarationData *self) {
  return &self->parsed;
}

//  writes the data member QVariant
//      QCss::Declaration::DeclarationData::parsed
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss11Declaration15DeclarationData6parsed(
    QCss::Declaration::DeclarationData *self,
    const QVariant *value) {
  self->parsed = *value;
}

//  reads the data member bool QCss::Declaration::DeclarationData::important
extern "C" Q_DECL_EXPORT
bool ritual_get_4QCss11Declaration15DeclarationData9important(
    QCss::Declaration::DeclarationData *self) {
  return self->important;
}

//  writes the data member bool QCss::Declaration::DeclarationData::important
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss11Declaration15DeclarationData9important(
    QCss::Declaration::DeclarationData *self,
    bool value) {
  self->important = value;
}

//  reads the data member bool
//      QCss::Declaration::DeclarationData::inheritable
extern "C" Q_DECL_EXPORT
bool ritual_get_4QCss11Declaration15DeclarationData11inheritable(
    QCss::Declaration::DeclarationData *self) {
  return self->inheritable;
}

//  writes the data member bool
//      QCss::Declaration::DeclarationData::inheritable
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss11Declaration15DeclarationData11inheritable(
    QCss::Declaration::DeclarationData *self,
    bool value) {
  self->inheritable = value;
}

#endif  // !defined(QT_NO_CSSPARSER)
#endif  // QT_CONFIG(cssparser)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(cssparser)
#if !defined(QT_NO_CSSPARSER)

//  the QMetaType of QCss::Declaration::DeclarationData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCss_Declaration_DeclarationData() {
  return new QMetaType(QMetaType::fromType<QCss::Declaration::DeclarationData>());
}

#endif  // !defined(QT_NO_CSSPARSER)
#endif  // QT_CONFIG(cssparser)
