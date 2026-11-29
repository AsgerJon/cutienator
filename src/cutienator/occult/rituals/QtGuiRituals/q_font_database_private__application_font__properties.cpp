//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qfontdatabase_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qfontdatabase_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QFontDatabasePrivate::ApplicationFont::Properties::~Properties()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QFontDatabasePrivate15ApplicationFont10PropertiesD1Ev(
    QFontDatabasePrivate::ApplicationFont::Properties *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QFontDatabasePrivate::ApplicationFont::Properties::Properties()
extern "C" Q_DECL_EXPORT
QFontDatabasePrivate::ApplicationFont::Properties *ritual_ZN20QFontDatabasePrivate15ApplicationFont10PropertiesC1Ev() {
  return new QFontDatabasePrivate::ApplicationFont::Properties();
}

//  QFontDatabasePrivate::ApplicationFont::Properties::Properties(const
//      QFontDatabasePrivate::ApplicationFont::Properties &other)
extern "C" Q_DECL_EXPORT
QFontDatabasePrivate::ApplicationFont::Properties *ritual_ZN20QFontDatabasePrivate15ApplicationFont10PropertiesC1ERKS1_(
    const QFontDatabasePrivate::ApplicationFont::Properties *other) {
  return new QFontDatabasePrivate::ApplicationFont::Properties(*other);
}

//  reads the data member QString
//      QFontDatabasePrivate::ApplicationFont::Properties::familyName
extern "C" Q_DECL_EXPORT
QString *ritual_get_20QFontDatabasePrivate15ApplicationFont10Properties10familyName(
    QFontDatabasePrivate::ApplicationFont::Properties *self) {
  return new QString(self->familyName);
}

//  writes the data member QString
//      QFontDatabasePrivate::ApplicationFont::Properties::familyName
extern "C" Q_DECL_EXPORT
void ritual_set_20QFontDatabasePrivate15ApplicationFont10Properties10familyName(
    QFontDatabasePrivate::ApplicationFont::Properties *self,
    const QString *value) {
  self->familyName = *value;
}

//  reads the data member QString
//      QFontDatabasePrivate::ApplicationFont::Properties::styleName
extern "C" Q_DECL_EXPORT
QString *ritual_get_20QFontDatabasePrivate15ApplicationFont10Properties9styleName(
    QFontDatabasePrivate::ApplicationFont::Properties *self) {
  return new QString(self->styleName);
}

//  writes the data member QString
//      QFontDatabasePrivate::ApplicationFont::Properties::styleName
extern "C" Q_DECL_EXPORT
void ritual_set_20QFontDatabasePrivate15ApplicationFont10Properties9styleName(
    QFontDatabasePrivate::ApplicationFont::Properties *self,
    const QString *value) {
  self->styleName = *value;
}

//  reads the data member int
//      QFontDatabasePrivate::ApplicationFont::Properties::weight
extern "C" Q_DECL_EXPORT
int ritual_get_20QFontDatabasePrivate15ApplicationFont10Properties6weight(
    QFontDatabasePrivate::ApplicationFont::Properties *self) {
  return self->weight;
}

//  writes the data member int
//      QFontDatabasePrivate::ApplicationFont::Properties::weight
extern "C" Q_DECL_EXPORT
void ritual_set_20QFontDatabasePrivate15ApplicationFont10Properties6weight(
    QFontDatabasePrivate::ApplicationFont::Properties *self,
    int value) {
  self->weight = value;
}

//  reads the data member QFont::Style
//      QFontDatabasePrivate::ApplicationFont::Properties::style
extern "C" Q_DECL_EXPORT
QFont::Style ritual_get_20QFontDatabasePrivate15ApplicationFont10Properties5style(
    QFontDatabasePrivate::ApplicationFont::Properties *self) {
  return self->style;
}

//  writes the data member QFont::Style
//      QFontDatabasePrivate::ApplicationFont::Properties::style
extern "C" Q_DECL_EXPORT
void ritual_set_20QFontDatabasePrivate15ApplicationFont10Properties5style(
    QFontDatabasePrivate::ApplicationFont::Properties *self,
    QFont::Style value) {
  self->style = value;
}

//  reads the data member int
//      QFontDatabasePrivate::ApplicationFont::Properties::stretch
extern "C" Q_DECL_EXPORT
int ritual_get_20QFontDatabasePrivate15ApplicationFont10Properties7stretch(
    QFontDatabasePrivate::ApplicationFont::Properties *self) {
  return self->stretch;
}

//  writes the data member int
//      QFontDatabasePrivate::ApplicationFont::Properties::stretch
extern "C" Q_DECL_EXPORT
void ritual_set_20QFontDatabasePrivate15ApplicationFont10Properties7stretch(
    QFontDatabasePrivate::ApplicationFont::Properties *self,
    int value) {
  self->stretch = value;
}

//  QList<QFontDatabasePrivate::ApplicationFont::Properties>::QList()
extern "C" Q_DECL_EXPORT
QList<QFontDatabasePrivate::ApplicationFont::Properties> *ritual_list_make_QFontDatabasePrivate__ApplicationFont__Properties() {
  return new QList<QFontDatabasePrivate::ApplicationFont::Properties>();
}

//  void
//      QList<QFontDatabasePrivate::ApplicationFont::Properties>::append(cons
//      t QFontDatabasePrivate::ApplicationFont::Properties &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QFontDatabasePrivate__ApplicationFont__Properties(
    QList<QFontDatabasePrivate::ApplicationFont::Properties> *self,
    const QFontDatabasePrivate::ApplicationFont::Properties *element) {
  self->append(*element);
}

//  qsizetype
//      QList<QFontDatabasePrivate::ApplicationFont::Properties>::size()
//      const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QFontDatabasePrivate__ApplicationFont__Properties(
    const QList<QFontDatabasePrivate::ApplicationFont::Properties> *self) {
  return self->size();
}

//  const QFontDatabasePrivate::ApplicationFont::Properties
//      &QList<QFontDatabasePrivate::ApplicationFont::Properties>::at(qsizety
//      pe i) const
extern "C" Q_DECL_EXPORT
QFontDatabasePrivate::ApplicationFont::Properties *ritual_list_at_QFontDatabasePrivate__ApplicationFont__Properties(
    const QList<QFontDatabasePrivate::ApplicationFont::Properties> *self,
    long long index) {
  return new QFontDatabasePrivate::ApplicationFont::Properties(self->at(index));
}

//  QList<QFontDatabasePrivate::ApplicationFont::Properties>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QFontDatabasePrivate__ApplicationFont__Properties(
    QList<QFontDatabasePrivate::ApplicationFont::Properties> *self) {
  delete self;
}
