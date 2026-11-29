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
#include <QtCore/qrect.h>
#include <QtCore/qstring.h>
#include <QtGui/qicon.h>
#include <QtGui/qfont.h>

//  QStyleOptionMenuItem &QQC2::QStyleOptionMenuItem::operator=(const
//      QStyleOptionMenuItem &a0)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionMenuItem *ritual_ZN4QQC220QStyleOptionMenuItemaSERKS0_(
    QQC2::QStyleOptionMenuItem *self,
    const QQC2::QStyleOptionMenuItem *a0) {
  return &(self->operator=(*a0));
}

//  reads the data member MenuItemType
//      QQC2::QStyleOptionMenuItem::menuItemType
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionMenuItem::MenuItemType ritual_get_4QQC220QStyleOptionMenuItem12menuItemType(
    QQC2::QStyleOptionMenuItem *self) {
  return self->menuItemType;
}

//  writes the data member MenuItemType
//      QQC2::QStyleOptionMenuItem::menuItemType
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionMenuItem12menuItemType(
    QQC2::QStyleOptionMenuItem *self,
    QQC2::QStyleOptionMenuItem::MenuItemType value) {
  self->menuItemType = value;
}

//  reads the data member CheckType QQC2::QStyleOptionMenuItem::checkType
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionMenuItem::CheckType ritual_get_4QQC220QStyleOptionMenuItem9checkType(
    QQC2::QStyleOptionMenuItem *self) {
  return self->checkType;
}

//  writes the data member CheckType QQC2::QStyleOptionMenuItem::checkType
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionMenuItem9checkType(
    QQC2::QStyleOptionMenuItem *self,
    QQC2::QStyleOptionMenuItem::CheckType value) {
  self->checkType = value;
}

//  reads the data member bool QQC2::QStyleOptionMenuItem::checked
extern "C" Q_DECL_EXPORT
bool ritual_get_4QQC220QStyleOptionMenuItem7checked(
    QQC2::QStyleOptionMenuItem *self) {
  return self->checked;
}

//  writes the data member bool QQC2::QStyleOptionMenuItem::checked
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionMenuItem7checked(
    QQC2::QStyleOptionMenuItem *self,
    bool value) {
  self->checked = value;
}

//  reads the data member bool
//      QQC2::QStyleOptionMenuItem::menuHasCheckableItems
extern "C" Q_DECL_EXPORT
bool ritual_get_4QQC220QStyleOptionMenuItem21menuHasCheckableItems(
    QQC2::QStyleOptionMenuItem *self) {
  return self->menuHasCheckableItems;
}

//  writes the data member bool
//      QQC2::QStyleOptionMenuItem::menuHasCheckableItems
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionMenuItem21menuHasCheckableItems(
    QQC2::QStyleOptionMenuItem *self,
    bool value) {
  self->menuHasCheckableItems = value;
}

//  reads the data member QRect QQC2::QStyleOptionMenuItem::menuRect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_4QQC220QStyleOptionMenuItem8menuRect(
    QQC2::QStyleOptionMenuItem *self) {
  return &self->menuRect;
}

//  writes the data member QRect QQC2::QStyleOptionMenuItem::menuRect
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionMenuItem8menuRect(
    QQC2::QStyleOptionMenuItem *self,
    const QRect *value) {
  self->menuRect = *value;
}

//  reads the data member QString QQC2::QStyleOptionMenuItem::text
extern "C" Q_DECL_EXPORT
QString *ritual_get_4QQC220QStyleOptionMenuItem4text(
    QQC2::QStyleOptionMenuItem *self) {
  return new QString(self->text);
}

//  writes the data member QString QQC2::QStyleOptionMenuItem::text
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionMenuItem4text(
    QQC2::QStyleOptionMenuItem *self,
    const QString *value) {
  self->text = *value;
}

//  reads the data member QIcon QQC2::QStyleOptionMenuItem::icon
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_4QQC220QStyleOptionMenuItem4icon(
    QQC2::QStyleOptionMenuItem *self) {
  return &self->icon;
}

//  writes the data member QIcon QQC2::QStyleOptionMenuItem::icon
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionMenuItem4icon(
    QQC2::QStyleOptionMenuItem *self,
    const QIcon *value) {
  self->icon = *value;
}

//  reads the data member int QQC2::QStyleOptionMenuItem::maxIconWidth
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC220QStyleOptionMenuItem12maxIconWidth(
    QQC2::QStyleOptionMenuItem *self) {
  return self->maxIconWidth;
}

//  writes the data member int QQC2::QStyleOptionMenuItem::maxIconWidth
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionMenuItem12maxIconWidth(
    QQC2::QStyleOptionMenuItem *self,
    int value) {
  self->maxIconWidth = value;
}

//  reads the data member int QQC2::QStyleOptionMenuItem::tabWidth
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC220QStyleOptionMenuItem8tabWidth(
    QQC2::QStyleOptionMenuItem *self) {
  return self->tabWidth;
}

//  writes the data member int QQC2::QStyleOptionMenuItem::tabWidth
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionMenuItem8tabWidth(
    QQC2::QStyleOptionMenuItem *self,
    int value) {
  self->tabWidth = value;
}

//  reads the data member QFont QQC2::QStyleOptionMenuItem::font
extern "C" Q_DECL_EXPORT
QFont *ritual_get_4QQC220QStyleOptionMenuItem4font(
    QQC2::QStyleOptionMenuItem *self) {
  return &self->font;
}

//  writes the data member QFont QQC2::QStyleOptionMenuItem::font
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionMenuItem4font(
    QQC2::QStyleOptionMenuItem *self,
    const QFont *value) {
  self->font = *value;
}
