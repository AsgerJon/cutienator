//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qgnometheme_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if defined(Q_OS_UNIX) && (((QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))) || QT_CONFIG(wayland))
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qgnometheme_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  QGnomeThemePrivate::QGnomeThemePrivate()
extern "C" Q_DECL_EXPORT
QGnomeThemePrivate *ritual_ZN18QGnomeThemePrivateC1Ev() {
  return new QGnomeThemePrivate();
}

//  QGnomeThemePrivate::~QGnomeThemePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QGnomeThemePrivateD1Ev(QGnomeThemePrivate *self) {
  delete self;
}

//  void QGnomeThemePrivate::configureFonts(const QString &gtkFontName) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK18QGnomeThemePrivate14configureFontsERK7QString(
    const QGnomeThemePrivate *self,
    const QString *gtkFontName) {
  self->configureFonts(*gtkFontName);
}

//  Qt::ColorScheme QGnomeThemePrivate::colorScheme() const
extern "C" Q_DECL_EXPORT
Qt::ColorScheme ritual_ZNK18QGnomeThemePrivate11colorSchemeEv(
    const QGnomeThemePrivate *self) {
  return self->colorScheme();
}

//  bool QGnomeThemePrivate::hasRequestedColorScheme() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QGnomeThemePrivate23hasRequestedColorSchemeEv(
    const QGnomeThemePrivate *self) {
  return self->hasRequestedColorScheme();
}

#endif  // defined(Q_OS_UNIX) && (((QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))) || QT_CONFIG(wayland))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if defined(Q_OS_UNIX) && (((QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))) || QT_CONFIG(wayland))

//  reads the data member QFont * QGnomeThemePrivate::systemFont
extern "C" Q_DECL_EXPORT
QFont *ritual_get_18QGnomeThemePrivate10systemFont(
    QGnomeThemePrivate *self) {
  return self->systemFont;
}

//  writes the data member QFont * QGnomeThemePrivate::systemFont
extern "C" Q_DECL_EXPORT
void ritual_set_18QGnomeThemePrivate10systemFont(
    QGnomeThemePrivate *self,
    QFont *value) {
  self->systemFont = value;
}

//  reads the data member QFont * QGnomeThemePrivate::fixedFont
extern "C" Q_DECL_EXPORT
QFont *ritual_get_18QGnomeThemePrivate9fixedFont(QGnomeThemePrivate *self) {
  return self->fixedFont;
}

//  writes the data member QFont * QGnomeThemePrivate::fixedFont
extern "C" Q_DECL_EXPORT
void ritual_set_18QGnomeThemePrivate9fixedFont(
    QGnomeThemePrivate *self,
    QFont *value) {
  self->fixedFont = value;
}

//  reads the data member Qt::ColorScheme
//      QGnomeThemePrivate::m_requestedColorScheme
extern "C" Q_DECL_EXPORT
Qt::ColorScheme ritual_get_18QGnomeThemePrivate22m_requestedColorScheme(
    QGnomeThemePrivate *self) {
  return self->m_requestedColorScheme;
}

//  writes the data member Qt::ColorScheme
//      QGnomeThemePrivate::m_requestedColorScheme
extern "C" Q_DECL_EXPORT
void ritual_set_18QGnomeThemePrivate22m_requestedColorScheme(
    QGnomeThemePrivate *self,
    Qt::ColorScheme value) {
  self->m_requestedColorScheme = value;
}

#if QT_CONFIG(dbus)
//  reads the data member QString QGnomeThemePrivate::m_themeName
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QGnomeThemePrivate11m_themeName(
    QGnomeThemePrivate *self) {
  return new QString(self->m_themeName);
}
#endif  // QT_CONFIG(dbus)

#if QT_CONFIG(dbus)
//  writes the data member QString QGnomeThemePrivate::m_themeName
extern "C" Q_DECL_EXPORT
void ritual_set_18QGnomeThemePrivate11m_themeName(
    QGnomeThemePrivate *self,
    const QString *value) {
  self->m_themeName = *value;
}
#endif  // QT_CONFIG(dbus)

#endif  // defined(Q_OS_UNIX) && (((QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))) || QT_CONFIG(wayland))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if defined(Q_OS_UNIX) && (((QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))) || QT_CONFIG(wayland))

//  the QMetaType of QGnomeThemePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGnomeThemePrivate() {
  return new QMetaType(QMetaType::fromType<QGnomeThemePrivate>());
}

#endif  // defined(Q_OS_UNIX) && (((QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))) || QT_CONFIG(wayland))
