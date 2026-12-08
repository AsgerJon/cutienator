//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qfontdatabase_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qfontdatabase_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QtFontFallbacksCacheKey::~QtFontFallbacksCacheKey()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QtFontFallbacksCacheKeyD1Ev(QtFontFallbacksCacheKey *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  QtFontFallbacksCacheKey::QtFontFallbacksCacheKey()
extern "C" Q_DECL_EXPORT
QtFontFallbacksCacheKey *ritual_ZN23QtFontFallbacksCacheKeyC1Ev() {
  return new QtFontFallbacksCacheKey();
}

//  QtFontFallbacksCacheKey::QtFontFallbacksCacheKey(const
//      QtFontFallbacksCacheKey &other)
extern "C" Q_DECL_EXPORT
QtFontFallbacksCacheKey *ritual_ZN23QtFontFallbacksCacheKeyC1ERKS_(
    const QtFontFallbacksCacheKey *other) {
  return new QtFontFallbacksCacheKey(*other);
}

//  reads the data member QString QtFontFallbacksCacheKey::family
extern "C" Q_DECL_EXPORT
QString *ritual_get_23QtFontFallbacksCacheKey6family(
    QtFontFallbacksCacheKey *self) {
  return new QString(self->family);
}

//  writes the data member QString QtFontFallbacksCacheKey::family
extern "C" Q_DECL_EXPORT
void ritual_set_23QtFontFallbacksCacheKey6family(
    QtFontFallbacksCacheKey *self,
    const QString *value) {
  self->family = *value;
}

//  reads the data member QFont::Style QtFontFallbacksCacheKey::style
extern "C" Q_DECL_EXPORT
QFont::Style ritual_get_23QtFontFallbacksCacheKey5style(
    QtFontFallbacksCacheKey *self) {
  return self->style;
}

//  writes the data member QFont::Style QtFontFallbacksCacheKey::style
extern "C" Q_DECL_EXPORT
void ritual_set_23QtFontFallbacksCacheKey5style(
    QtFontFallbacksCacheKey *self,
    QFont::Style value) {
  self->style = value;
}

//  reads the data member QFont::StyleHint QtFontFallbacksCacheKey::styleHint
extern "C" Q_DECL_EXPORT
QFont::StyleHint ritual_get_23QtFontFallbacksCacheKey9styleHint(
    QtFontFallbacksCacheKey *self) {
  return self->styleHint;
}

//  writes the data member QFont::StyleHint
//      QtFontFallbacksCacheKey::styleHint
extern "C" Q_DECL_EXPORT
void ritual_set_23QtFontFallbacksCacheKey9styleHint(
    QtFontFallbacksCacheKey *self,
    QFont::StyleHint value) {
  self->styleHint = value;
}

//  reads the data member int QtFontFallbacksCacheKey::script
extern "C" Q_DECL_EXPORT
int ritual_get_23QtFontFallbacksCacheKey6script(
    QtFontFallbacksCacheKey *self) {
  return self->script;
}

//  writes the data member int QtFontFallbacksCacheKey::script
extern "C" Q_DECL_EXPORT
void ritual_set_23QtFontFallbacksCacheKey6script(
    QtFontFallbacksCacheKey *self,
    int value) {
  self->script = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtFontFallbacksCacheKey, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtFontFallbacksCacheKey() {
  return new QMetaType(QMetaType::fromType<QtFontFallbacksCacheKey>());
}
