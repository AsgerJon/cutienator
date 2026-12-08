//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qplatformtheme_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qplatformtheme_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QPlatformThemePrivate::QPlatformThemePrivate()
extern "C" Q_DECL_EXPORT
QPlatformThemePrivate *ritual_ZN21QPlatformThemePrivateC1Ev() {
  return new QPlatformThemePrivate();
}

//  QPlatformThemePrivate::~QPlatformThemePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QPlatformThemePrivateD1Ev(QPlatformThemePrivate *self) {
  delete self;
}

//  void QPlatformThemePrivate::initializeSystemPalette()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QPlatformThemePrivate23initializeSystemPaletteEv(
    QPlatformThemePrivate *self) {
  self->initializeSystemPalette();
}

//  unsigned int QPlatformThemePrivate::currentKeyPlatforms()
extern "C" Q_DECL_EXPORT
unsigned int ritual_ZN21QPlatformThemePrivate19currentKeyPlatformsEv() {
  return QPlatformThemePrivate::currentKeyPlatforms();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  QPlatformThemePrivate::QPlatformThemePrivate(const QPlatformThemePrivate
//      &other)
extern "C" Q_DECL_EXPORT
QPlatformThemePrivate *ritual_ZN21QPlatformThemePrivateC1ERKS_(
    const QPlatformThemePrivate *other) {
  return new QPlatformThemePrivate(*other);
}

//  reads the data member QPalette * QPlatformThemePrivate::systemPalette
extern "C" Q_DECL_EXPORT
QPalette *ritual_get_21QPlatformThemePrivate13systemPalette(
    QPlatformThemePrivate *self) {
  return self->systemPalette;
}

//  writes the data member QPalette * QPlatformThemePrivate::systemPalette
extern "C" Q_DECL_EXPORT
void ritual_set_21QPlatformThemePrivate13systemPalette(
    QPlatformThemePrivate *self,
    QPalette *value) {
  self->systemPalette = value;
}

//  reads the data member QString QPlatformThemePrivate::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QPlatformThemePrivate4name(
    QPlatformThemePrivate *self) {
  return new QString(self->name);
}

//  writes the data member QString QPlatformThemePrivate::name
extern "C" Q_DECL_EXPORT
void ritual_set_21QPlatformThemePrivate4name(
    QPlatformThemePrivate *self,
    const QString *value) {
  self->name = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPlatformThemePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPlatformThemePrivate() {
  return new QMetaType(QMetaType::fromType<QPlatformThemePrivate>());
}
