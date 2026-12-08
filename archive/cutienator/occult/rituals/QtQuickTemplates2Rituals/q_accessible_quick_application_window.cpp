//  Written by dev_tooling.RitualGenerator from the records of QtQuickTemplat
//  es2/6.12.0/QtQuickTemplates2/private/qaccessiblequickapplicationwindow_p.
//  h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtQuickTemplates2/qtquicktemplates2exports.h>
#include <QtQuickTemplates2/private/qtquicktemplates2global_p.h>
#if QT_CONFIG(accessibility)
#include <QtQuickTemplates2/private/qtquicktemplates2global_p.h>
#include <QtQuickTemplates2/QtQuickTemplates2>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTemplates2/private/qaccessiblequickapplicationwindow_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qvariant.h>
#include <QtCore/QList>
#include <QtGui/QAccessible>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTemplates2/private/qaccessiblequickapplicationwindow_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quicktemplates/accessible/qaccessiblequickapplicationwindow.cpp, line 15, as _ZN33QAccessibleQuickApplicationWindow14interface_castEN11QAccessible13InterfaceTypeE
inline void *QAccessibleQuickApplicationWindow::interface_cast(QAccessible::InterfaceType t)
{
    if (t == QAccessible::AttributesInterface)
        return static_cast<QAccessibleAttributesInterface *>(this);

    return QAccessibleQuickWindow::interface_cast(t);
}

//  from ../qtdeclarative/src/quicktemplates/accessible/qaccessiblequickapplicationwindow.cpp, line 23, as _ZNK33QAccessibleQuickApplicationWindow13attributeKeysEv
inline QList<QAccessible::Attribute> QAccessibleQuickApplicationWindow::attributeKeys() const
{
    return { QAccessible::Attribute::Locale };
}

//  from ../qtdeclarative/src/quicktemplates/accessible/qaccessiblequickapplicationwindow.cpp, line 28, as _ZNK33QAccessibleQuickApplicationWindow14attributeValueEN11QAccessible9AttributeE
inline QVariant QAccessibleQuickApplicationWindow::attributeValue(QAccessible::Attribute key) const
{
    if (key == QAccessible::Attribute::Locale) {
        Q_ASSERT(applicationWindow());
        return QVariant::fromValue(applicationWindow()->locale());
    }

    return QVariant();
}

//  from ../qtdeclarative/src/quicktemplates/accessible/qaccessiblequickapplicationwindow.cpp, line 9, as _ZN33QAccessibleQuickApplicationWindowC1EP23QQuickApplicationWindow
inline QAccessibleQuickApplicationWindow::QAccessibleQuickApplicationWindow(
        QQuickApplicationWindow *window)
    : QAccessibleQuickWindow(window)
{
}

//  from ../qtdeclarative/src/quicktemplates/accessible/qaccessiblequickapplicationwindow.cpp, line 38, as _ZNK33QAccessibleQuickApplicationWindow17applicationWindowEv
inline QQuickApplicationWindow *QAccessibleQuickApplicationWindow::applicationWindow() const
{
    return static_cast<QQuickApplicationWindow *>(object());
}
//  -----------------------------------------------------------------------

//  QAccessibleQuickApplicationWindow::QAccessibleQuickApplicationWindow(QQui
//      ckApplicationWindow *window)
extern "C" Q_DECL_EXPORT
QAccessibleQuickApplicationWindow *ritual_ZN33QAccessibleQuickApplicationWindowC1EP23QQuickApplicationWindow(
    QQuickApplicationWindow *window) {
  return new QAccessibleQuickApplicationWindow(window);
}

//  void *QAccessibleQuickApplicationWindow::interface_cast(QAccessible::Inte
//      rfaceType t)
extern "C" Q_DECL_EXPORT
void *ritual_ZN33QAccessibleQuickApplicationWindow14interface_castEN11QAccessible13InterfaceTypeE(
    QAccessibleQuickApplicationWindow *self,
    QAccessible::InterfaceType t) {
  return self->interface_cast(t);
}

//  QList<QAccessible::Attribute>
//      QAccessibleQuickApplicationWindow::attributeKeys() const
extern "C" Q_DECL_EXPORT
QList<QAccessible::Attribute> *ritual_ZNK33QAccessibleQuickApplicationWindow13attributeKeysEv(
    const QAccessibleQuickApplicationWindow *self) {
  return new QList<QAccessible::Attribute>(self->attributeKeys());
}

//  QVariant
//      QAccessibleQuickApplicationWindow::attributeValue(QAccessible::Attrib
//      ute key) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK33QAccessibleQuickApplicationWindow14attributeValueEN11QAccessible9AttributeE(
    const QAccessibleQuickApplicationWindow *self,
    QAccessible::Attribute key) {
  return new QVariant(self->attributeValue(key));
}

//  QQuickApplicationWindow
//      *QAccessibleQuickApplicationWindow::applicationWindow() const
extern "C" Q_DECL_EXPORT
QQuickApplicationWindow *ritual_ZNK33QAccessibleQuickApplicationWindow17applicationWindowEv(
    const QAccessibleQuickApplicationWindow *self) {
  return self->applicationWindow();
}

//  QAccessibleQuickApplicationWindow as the QAccessibleAttributesInterface
//      it is built on
extern "C" Q_DECL_EXPORT
QAccessibleAttributesInterface *ritual_cast_QAccessibleQuickApplicationWindow_QAccessibleAttributesInterface(
    QAccessibleQuickApplicationWindow *self) {
  return static_cast<QAccessibleAttributesInterface *>(self);
}

//  void *QAccessibleQuickApplicationWindow::interface_cast(QAccessible::Inte
//      rfaceType t)
extern "C" Q_DECL_EXPORT
void *ritual_own_ZN33QAccessibleQuickApplicationWindow14interface_castEN11QAccessible13InterfaceTypeE(
    QAccessibleQuickApplicationWindow *self,
    QAccessible::InterfaceType t) {
  return self->QAccessibleQuickApplicationWindow::interface_cast(t);
}

//  QVariant
//      QAccessibleQuickApplicationWindow::attributeValue(QAccessible::Attrib
//      ute key) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK33QAccessibleQuickApplicationWindow14attributeValueEN11QAccessible9AttributeE(
    const QAccessibleQuickApplicationWindow *self,
    QAccessible::Attribute key) {
  return new QVariant(
      self->QAccessibleQuickApplicationWindow::attributeValue(
          key));
}

//  a QList<QAccessible::Attribute> a ritual of
//      QAccessibleQuickApplicationWindow gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QAccessibleQuickApplicationWindow__QList_QAccessible_Attribute(
    QList<QAccessible::Attribute> *self) {
  delete self;
}

#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(accessibility)

//  the QMetaType of QAccessibleQuickApplicationWindow, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAccessibleQuickApplicationWindow() {
  return new QMetaType(QMetaType::fromType<QAccessibleQuickApplicationWindow>());
}

#endif  // QT_CONFIG(accessibility)
