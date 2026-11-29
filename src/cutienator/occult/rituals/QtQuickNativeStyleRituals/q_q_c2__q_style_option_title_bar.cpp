//  Edited by hand on 2026-11-25: the compiler found no file
//  'QtQuickNativeStyle/QtQuickNativeStyle' in Qt's Linux kit, as Qt
//  builds QtQuickNativeStyle for macOS and Windows only, so the file
//  stands under that condition and includes the header directly.
//  The class is not exported by Qt and has no virtual function: its
//  constructors and copy constructor call functions Qt's library
//  does not offer, so no ritual is written. Kept as it is when the
//  generator runs again.
#include <QtCore/qglobal.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)
#include <QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyleoption_p.h>

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuickNativeStyle/QtQuickNativeStyle>
#include <QtCore/qstring.h>
#include <QtGui/qicon.h>

//  QStyleOptionTitleBar &QQC2::QStyleOptionTitleBar::operator=(const
//      QStyleOptionTitleBar &a0)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionTitleBar *ritual_ZN4QQC220QStyleOptionTitleBaraSERKS0_(
    QQC2::QStyleOptionTitleBar *self,
    const QQC2::QStyleOptionTitleBar *a0) {
  return &(self->operator=(*a0));
}

//  reads the data member QString QQC2::QStyleOptionTitleBar::text
extern "C" Q_DECL_EXPORT
QString *ritual_get_4QQC220QStyleOptionTitleBar4text(
    QQC2::QStyleOptionTitleBar *self) {
  return new QString(self->text);
}

//  writes the data member QString QQC2::QStyleOptionTitleBar::text
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionTitleBar4text(
    QQC2::QStyleOptionTitleBar *self,
    const QString *value) {
  self->text = *value;
}

//  reads the data member QIcon QQC2::QStyleOptionTitleBar::icon
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_4QQC220QStyleOptionTitleBar4icon(
    QQC2::QStyleOptionTitleBar *self) {
  return &self->icon;
}

//  writes the data member QIcon QQC2::QStyleOptionTitleBar::icon
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionTitleBar4icon(
    QQC2::QStyleOptionTitleBar *self,
    const QIcon *value) {
  self->icon = *value;
}

//  reads the data member int QQC2::QStyleOptionTitleBar::titleBarState
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC220QStyleOptionTitleBar13titleBarState(
    QQC2::QStyleOptionTitleBar *self) {
  return self->titleBarState;
}

//  writes the data member int QQC2::QStyleOptionTitleBar::titleBarState
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionTitleBar13titleBarState(
    QQC2::QStyleOptionTitleBar *self,
    int value) {
  self->titleBarState = value;
}

//  reads the data member Qt::WindowFlags
//      QQC2::QStyleOptionTitleBar::titleBarFlags
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC220QStyleOptionTitleBar13titleBarFlags(
    QQC2::QStyleOptionTitleBar *self) {
  return static_cast<int>(self->titleBarFlags.toInt());
}

//  writes the data member Qt::WindowFlags
//      QQC2::QStyleOptionTitleBar::titleBarFlags
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionTitleBar13titleBarFlags(
    QQC2::QStyleOptionTitleBar *self,
    int value) {
  self->titleBarFlags = QFlags<Qt::WindowType>::fromInt(value);
}
