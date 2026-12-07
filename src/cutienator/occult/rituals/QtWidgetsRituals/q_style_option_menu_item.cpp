//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qstyleoption.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qstyleoption.h>

//  QStyleOptionMenuItem::QStyleOptionMenuItem()
extern "C" Q_DECL_EXPORT
QStyleOptionMenuItem *ritual_ZN20QStyleOptionMenuItemC1Ev() {
  return new QStyleOptionMenuItem();
}

//  QStyleOptionMenuItem::QStyleOptionMenuItem(const QStyleOptionMenuItem
//      &other)
extern "C" Q_DECL_EXPORT
QStyleOptionMenuItem *ritual_ZN20QStyleOptionMenuItemC1ERKS_(
    const QStyleOptionMenuItem *other) {
  return new QStyleOptionMenuItem(*other);
}

//  QStyleOptionMenuItem &QStyleOptionMenuItem::operator=(const
//      QStyleOptionMenuItem &a0)
extern "C" Q_DECL_EXPORT
QStyleOptionMenuItem *ritual_ZN20QStyleOptionMenuItemaSERKS_(
    QStyleOptionMenuItem *self,
    const QStyleOptionMenuItem *a0) {
  return &(self->operator=(*a0));
}

//  QStyleOptionMenuItem::QStyleOptionMenuItem(int version)
extern "C" Q_DECL_EXPORT
QStyleOptionMenuItem *ritual_ZN20QStyleOptionMenuItemC1Ei(int version) {
  return new QStyleOptionMenuItem(version);
}

//  QStyleOptionMenuItem::~QStyleOptionMenuItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QStyleOptionMenuItemD1Ev(QStyleOptionMenuItem *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qrect.h>
#include <QtCore/qstring.h>
#include <QtGui/qicon.h>
#include <QtGui/qfont.h>

//  reads the data member MenuItemType QStyleOptionMenuItem::menuItemType
extern "C" Q_DECL_EXPORT
QStyleOptionMenuItem::MenuItemType ritual_get_20QStyleOptionMenuItem12menuItemType(
    QStyleOptionMenuItem *self) {
  return self->menuItemType;
}

//  writes the data member MenuItemType QStyleOptionMenuItem::menuItemType
extern "C" Q_DECL_EXPORT
void ritual_set_20QStyleOptionMenuItem12menuItemType(
    QStyleOptionMenuItem *self,
    QStyleOptionMenuItem::MenuItemType value) {
  self->menuItemType = value;
}

//  reads the data member CheckType QStyleOptionMenuItem::checkType
extern "C" Q_DECL_EXPORT
QStyleOptionMenuItem::CheckType ritual_get_20QStyleOptionMenuItem9checkType(
    QStyleOptionMenuItem *self) {
  return self->checkType;
}

//  writes the data member CheckType QStyleOptionMenuItem::checkType
extern "C" Q_DECL_EXPORT
void ritual_set_20QStyleOptionMenuItem9checkType(
    QStyleOptionMenuItem *self,
    QStyleOptionMenuItem::CheckType value) {
  self->checkType = value;
}

//  reads the data member bool QStyleOptionMenuItem::checked
extern "C" Q_DECL_EXPORT
bool ritual_get_20QStyleOptionMenuItem7checked(QStyleOptionMenuItem *self) {
  return self->checked;
}

//  writes the data member bool QStyleOptionMenuItem::checked
extern "C" Q_DECL_EXPORT
void ritual_set_20QStyleOptionMenuItem7checked(
    QStyleOptionMenuItem *self,
    bool value) {
  self->checked = value;
}

//  reads the data member bool QStyleOptionMenuItem::menuHasCheckableItems
extern "C" Q_DECL_EXPORT
bool ritual_get_20QStyleOptionMenuItem21menuHasCheckableItems(
    QStyleOptionMenuItem *self) {
  return self->menuHasCheckableItems;
}

//  writes the data member bool QStyleOptionMenuItem::menuHasCheckableItems
extern "C" Q_DECL_EXPORT
void ritual_set_20QStyleOptionMenuItem21menuHasCheckableItems(
    QStyleOptionMenuItem *self,
    bool value) {
  self->menuHasCheckableItems = value;
}

//  reads the data member QRect QStyleOptionMenuItem::menuRect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_20QStyleOptionMenuItem8menuRect(
    QStyleOptionMenuItem *self) {
  return &self->menuRect;
}

//  writes the data member QRect QStyleOptionMenuItem::menuRect
extern "C" Q_DECL_EXPORT
void ritual_set_20QStyleOptionMenuItem8menuRect(
    QStyleOptionMenuItem *self,
    const QRect *value) {
  self->menuRect = *value;
}

//  reads the data member QString QStyleOptionMenuItem::text
extern "C" Q_DECL_EXPORT
QString *ritual_get_20QStyleOptionMenuItem4text(QStyleOptionMenuItem *self) {
  return new QString(self->text);
}

//  writes the data member QString QStyleOptionMenuItem::text
extern "C" Q_DECL_EXPORT
void ritual_set_20QStyleOptionMenuItem4text(
    QStyleOptionMenuItem *self,
    const QString *value) {
  self->text = *value;
}

//  reads the data member QIcon QStyleOptionMenuItem::icon
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_20QStyleOptionMenuItem4icon(QStyleOptionMenuItem *self) {
  return &self->icon;
}

//  writes the data member QIcon QStyleOptionMenuItem::icon
extern "C" Q_DECL_EXPORT
void ritual_set_20QStyleOptionMenuItem4icon(
    QStyleOptionMenuItem *self,
    const QIcon *value) {
  self->icon = *value;
}

//  reads the data member int QStyleOptionMenuItem::maxIconWidth
extern "C" Q_DECL_EXPORT
int ritual_get_20QStyleOptionMenuItem12maxIconWidth(
    QStyleOptionMenuItem *self) {
  return self->maxIconWidth;
}

//  writes the data member int QStyleOptionMenuItem::maxIconWidth
extern "C" Q_DECL_EXPORT
void ritual_set_20QStyleOptionMenuItem12maxIconWidth(
    QStyleOptionMenuItem *self,
    int value) {
  self->maxIconWidth = value;
}

//  reads the data member int QStyleOptionMenuItem::reservedShortcutWidth
extern "C" Q_DECL_EXPORT
int ritual_get_20QStyleOptionMenuItem21reservedShortcutWidth(
    QStyleOptionMenuItem *self) {
  return self->reservedShortcutWidth;
}

//  writes the data member int QStyleOptionMenuItem::reservedShortcutWidth
extern "C" Q_DECL_EXPORT
void ritual_set_20QStyleOptionMenuItem21reservedShortcutWidth(
    QStyleOptionMenuItem *self,
    int value) {
  self->reservedShortcutWidth = value;
}

//  reads the data member QFont QStyleOptionMenuItem::font
extern "C" Q_DECL_EXPORT
QFont *ritual_get_20QStyleOptionMenuItem4font(QStyleOptionMenuItem *self) {
  return &self->font;
}

//  writes the data member QFont QStyleOptionMenuItem::font
extern "C" Q_DECL_EXPORT
void ritual_set_20QStyleOptionMenuItem4font(
    QStyleOptionMenuItem *self,
    const QFont *value) {
  self->font = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QStyleOptionMenuItem, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStyleOptionMenuItem() {
  return new QMetaType(QMetaType::fromType<QStyleOptionMenuItem>());
}
