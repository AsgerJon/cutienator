//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qfontdatabase_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qfontdatabase_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  QtFontFamily::QtFontFamily(const QString &n)
extern "C" Q_DECL_EXPORT
QtFontFamily *ritual_ZN12QtFontFamilyC1ERK7QString(const QString *n) {
  return new QtFontFamily(*n);
}

//  QtFontFamily::~QtFontFamily()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QtFontFamilyD1Ev(QtFontFamily *self) {
  delete self;
}

//  bool QtFontFamily::matchesFamilyName(const QString &familyName) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QtFontFamily17matchesFamilyNameERK7QString(
    const QtFontFamily *self,
    const QString *familyName) {
  return self->matchesFamilyName(*familyName);
}

//  QtFontFoundry *QtFontFamily::foundry(const QString &f, bool a1)
extern "C" Q_DECL_EXPORT
QtFontFoundry *ritual_ZN12QtFontFamily7foundryERK7QStringb(
    QtFontFamily *self,
    const QString *f,
    bool a1) {
  return self->foundry(*f, a1);
}

//  bool QtFontFamily::ensurePopulated()
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QtFontFamily15ensurePopulatedEv(QtFontFamily *self) {
  return self->ensurePopulated();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QtFontFamily::QtFontFamily(const QtFontFamily &other)
extern "C" Q_DECL_EXPORT
QtFontFamily *ritual_ZN12QtFontFamilyC1ERKS_(const QtFontFamily *other) {
  return new QtFontFamily(*other);
}

//  reads the data member bool QtFontFamily::populated
extern "C" Q_DECL_EXPORT
bool ritual_get_12QtFontFamily9populated(QtFontFamily *self) {
  return self->populated;
}

//  writes the data member bool QtFontFamily::populated
extern "C" Q_DECL_EXPORT
void ritual_set_12QtFontFamily9populated(QtFontFamily *self, bool value) {
  self->populated = value;
}

//  reads the data member bool QtFontFamily::fixedPitch
extern "C" Q_DECL_EXPORT
bool ritual_get_12QtFontFamily10fixedPitch(QtFontFamily *self) {
  return self->fixedPitch;
}

//  writes the data member bool QtFontFamily::fixedPitch
extern "C" Q_DECL_EXPORT
void ritual_set_12QtFontFamily10fixedPitch(QtFontFamily *self, bool value) {
  self->fixedPitch = value;
}

//  reads the data member bool QtFontFamily::colorFont
extern "C" Q_DECL_EXPORT
bool ritual_get_12QtFontFamily9colorFont(QtFontFamily *self) {
  return self->colorFont;
}

//  writes the data member bool QtFontFamily::colorFont
extern "C" Q_DECL_EXPORT
void ritual_set_12QtFontFamily9colorFont(QtFontFamily *self, bool value) {
  self->colorFont = value;
}

//  reads the data member QString QtFontFamily::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_12QtFontFamily4name(QtFontFamily *self) {
  return new QString(self->name);
}

//  writes the data member QString QtFontFamily::name
extern "C" Q_DECL_EXPORT
void ritual_set_12QtFontFamily4name(
    QtFontFamily *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member QStringList QtFontFamily::aliases
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_12QtFontFamily7aliases(QtFontFamily *self) {
  return &self->aliases;
}

//  writes the data member QStringList QtFontFamily::aliases
extern "C" Q_DECL_EXPORT
void ritual_set_12QtFontFamily7aliases(
    QtFontFamily *self,
    const QList<QString> *value) {
  self->aliases = *value;
}

//  reads the data member int QtFontFamily::count
extern "C" Q_DECL_EXPORT
int ritual_get_12QtFontFamily5count(QtFontFamily *self) {
  return self->count;
}

//  writes the data member int QtFontFamily::count
extern "C" Q_DECL_EXPORT
void ritual_set_12QtFontFamily5count(QtFontFamily *self, int value) {
  self->count = value;
}

//  reads the data member QtFontFoundry ** QtFontFamily::foundries
extern "C" Q_DECL_EXPORT
QtFontFoundry **ritual_get_12QtFontFamily9foundries(QtFontFamily *self) {
  return self->foundries;
}

//  writes the data member QtFontFoundry ** QtFontFamily::foundries
extern "C" Q_DECL_EXPORT
void ritual_set_12QtFontFamily9foundries(
    QtFontFamily *self,
    QtFontFoundry **value) {
  self->foundries = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtFontFamily, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtFontFamily() {
  return new QMetaType(QMetaType::fromType<QtFontFamily>());
}
