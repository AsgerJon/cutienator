//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qiconloader_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#if !defined(QT_NO_ICON)
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qiconloader_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QThemeIconInfo::~QThemeIconInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QThemeIconInfoD1Ev(QThemeIconInfo *self) {
  delete self;
}

#endif  // !defined(QT_NO_ICON)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_ICON)
#include <QtCore/qstring.h>

//  QThemeIconInfo::QThemeIconInfo()
extern "C" Q_DECL_EXPORT
QThemeIconInfo *ritual_ZN14QThemeIconInfoC1Ev() {
  return new QThemeIconInfo();
}

//  reads the data member QString QThemeIconInfo::iconName
extern "C" Q_DECL_EXPORT
QString *ritual_get_14QThemeIconInfo8iconName(QThemeIconInfo *self) {
  return new QString(self->iconName);
}

//  writes the data member QString QThemeIconInfo::iconName
extern "C" Q_DECL_EXPORT
void ritual_set_14QThemeIconInfo8iconName(
    QThemeIconInfo *self,
    const QString *value) {
  self->iconName = *value;
}

#endif  // !defined(QT_NO_ICON)
