//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qfontdatabase_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qfontdatabase_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  QtFontFoundry::QtFontFoundry(const QString &n)
extern "C" Q_DECL_EXPORT
QtFontFoundry *ritual_ZN13QtFontFoundryC1ERK7QString(const QString *n) {
  return new QtFontFoundry(*n);
}

//  QtFontFoundry::~QtFontFoundry()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QtFontFoundryD1Ev(QtFontFoundry *self) {
  delete self;
}

//  QtFontStyle *QtFontFoundry::style(const QtFontStyle::Key &a0, const
//      QString &a1, StyleRetrievalFlags flags)
extern "C" Q_DECL_EXPORT
QtFontStyle *ritual_ZN13QtFontFoundry5styleERKN11QtFontStyle3KeyERK7QStringNS_19StyleRetrievalFlagsE(
    QtFontFoundry *self,
    const QtFontStyle::Key *a0,
    const QString *a1,
    QtFontFoundry::StyleRetrievalFlags flags) {
  return self->style(*a0, *a1, flags);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtFontFoundry::QtFontFoundry(const QtFontFoundry &other)
extern "C" Q_DECL_EXPORT
QtFontFoundry *ritual_ZN13QtFontFoundryC1ERKS_(const QtFontFoundry *other) {
  return new QtFontFoundry(*other);
}

//  reads the data member QString QtFontFoundry::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_13QtFontFoundry4name(QtFontFoundry *self) {
  return new QString(self->name);
}

//  writes the data member QString QtFontFoundry::name
extern "C" Q_DECL_EXPORT
void ritual_set_13QtFontFoundry4name(
    QtFontFoundry *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member int QtFontFoundry::count
extern "C" Q_DECL_EXPORT
int ritual_get_13QtFontFoundry5count(QtFontFoundry *self) {
  return self->count;
}

//  writes the data member int QtFontFoundry::count
extern "C" Q_DECL_EXPORT
void ritual_set_13QtFontFoundry5count(QtFontFoundry *self, int value) {
  self->count = value;
}

//  reads the data member QtFontStyle ** QtFontFoundry::styles
extern "C" Q_DECL_EXPORT
QtFontStyle **ritual_get_13QtFontFoundry6styles(QtFontFoundry *self) {
  return self->styles;
}

//  writes the data member QtFontStyle ** QtFontFoundry::styles
extern "C" Q_DECL_EXPORT
void ritual_set_13QtFontFoundry6styles(
    QtFontFoundry *self,
    QtFontStyle **value) {
  self->styles = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtFontFoundry, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtFontFoundry() {
  return new QMetaType(QMetaType::fromType<QtFontFoundry>());
}
