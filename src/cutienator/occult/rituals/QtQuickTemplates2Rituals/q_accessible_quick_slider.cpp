//  Written by dev_tooling.RitualGenerator from the records of QtQuickTemplat
//  es2/6.12.0/QtQuickTemplates2/private/qaccessiblequickslider_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtQuickTemplates2/qtquicktemplates2exports.h>
#include <QtQuickTemplates2/private/qtquicktemplates2global_p.h>
#if QT_CONFIG(accessibility)
#include <QtQuickTemplates2/private/qtquicktemplates2global_p.h>
#include <QtQuickTemplates2/QtQuickTemplates2>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTemplates2/private/qaccessiblequickslider_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qvariant.h>
#include <QtCore/QList>
#include <QtGui/QAccessible>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTemplates2/private/qaccessiblequickcontrol_p.h>
#include <QtQuickTemplates2/private/qquickcontrol_p.h>
#include <QtQuickTemplates2/private/qaccessiblequickslider_p.h>
#include <QtQuickTemplates2/private/qquickslider_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quicktemplates/accessible/qaccessiblequickcontrol.cpp, line 10, as _ZN23QAccessibleQuickControlC2EP13QQuickControl
inline QAccessibleQuickControl::QAccessibleQuickControl(QQuickControl *control)
    : QAccessibleQuickItem(control)
{
}

//  from ../qtdeclarative/src/quicktemplates/accessible/qaccessiblequickslider.cpp, line 15, as _ZNK22QAccessibleQuickSlider13attributeKeysEv
inline QList<QAccessible::Attribute> QAccessibleQuickSlider::attributeKeys() const
{
    QList<QAccessible::Attribute> keys = QAccessibleQuickControl::attributeKeys();
    keys.append(QAccessible::Attribute::Orientation);

    return keys;
}

//  from ../qtdeclarative/src/quicktemplates/accessible/qaccessiblequickslider.cpp, line 23, as _ZNK22QAccessibleQuickSlider14attributeValueEN11QAccessible9AttributeE
inline QVariant QAccessibleQuickSlider::attributeValue(QAccessible::Attribute key) const
{
    if (key == QAccessible::Attribute::Orientation)
        return QVariant::fromValue(slider()->orientation());

    return QAccessibleQuickControl::attributeValue(key);
}

//  from ../qtdeclarative/src/quicktemplates/accessible/qaccessiblequickcontrol.cpp, line 15, as _ZNK23QAccessibleQuickControl13attributeKeysEv
inline QList<QAccessible::Attribute> QAccessibleQuickControl::attributeKeys() const
{
    auto keys = QAccessibleQuickItem::attributeKeys();
    if (!keys.contains(QAccessible::Attribute::Locale))
        keys << QAccessible::Attribute::Locale;

    return keys;
}

//  from ../qtdeclarative/src/quicktemplates/accessible/qaccessiblequickcontrol.cpp, line 24, as _ZNK23QAccessibleQuickControl14attributeValueEN11QAccessible9AttributeE
inline QVariant QAccessibleQuickControl::attributeValue(QAccessible::Attribute key) const
{
    if (key == QAccessible::Attribute::Locale)
        return QVariant::fromValue(control()->locale());

    return QAccessibleQuickItem::attributeValue(key);
}

//  from ../qtdeclarative/src/quicktemplates/accessible/qaccessiblequickcontrol.cpp, line 32, as _ZNK23QAccessibleQuickControl7controlEv
inline QQuickControl *QAccessibleQuickControl::control() const
{
    return static_cast<QQuickControl *>(object());
}

//  from ../qtdeclarative/src/quicktemplates/accessible/qaccessiblequickslider.cpp, line 10, as _ZN22QAccessibleQuickSliderC1EP12QQuickSlider
inline QAccessibleQuickSlider::QAccessibleQuickSlider(QQuickSlider *slider)
    : QAccessibleQuickControl(slider)
{
}

//  from ../qtdeclarative/src/quicktemplates/accessible/qaccessiblequickslider.cpp, line 31, as _ZNK22QAccessibleQuickSlider6sliderEv
inline QQuickSlider *QAccessibleQuickSlider::slider() const
{
    return static_cast<QQuickSlider *>(object());
}
//  -----------------------------------------------------------------------

//  QAccessibleQuickSlider::QAccessibleQuickSlider(QQuickSlider *slider)
extern "C" Q_DECL_EXPORT
QAccessibleQuickSlider *ritual_ZN22QAccessibleQuickSliderC1EP12QQuickSlider(
    QQuickSlider *slider) {
  return new QAccessibleQuickSlider(slider);
}

//  QList<QAccessible::Attribute> QAccessibleQuickSlider::attributeKeys()
//      const
extern "C" Q_DECL_EXPORT
QList<QAccessible::Attribute> *ritual_ZNK22QAccessibleQuickSlider13attributeKeysEv(
    const QAccessibleQuickSlider *self) {
  return new QList<QAccessible::Attribute>(self->attributeKeys());
}

//  QVariant QAccessibleQuickSlider::attributeValue(QAccessible::Attribute
//      key) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK22QAccessibleQuickSlider14attributeValueEN11QAccessible9AttributeE(
    const QAccessibleQuickSlider *self,
    QAccessible::Attribute key) {
  return new QVariant(self->attributeValue(key));
}

//  QQuickSlider *QAccessibleQuickSlider::slider() const
extern "C" Q_DECL_EXPORT
QQuickSlider *ritual_ZNK22QAccessibleQuickSlider6sliderEv(
    const QAccessibleQuickSlider *self) {
  return self->slider();
}

//  QVariant QAccessibleQuickSlider::attributeValue(QAccessible::Attribute
//      key) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK22QAccessibleQuickSlider14attributeValueEN11QAccessible9AttributeE(
    const QAccessibleQuickSlider *self,
    QAccessible::Attribute key) {
  return new QVariant(self->QAccessibleQuickSlider::attributeValue(key));
}

//  a QList<QAccessible::Attribute> a ritual of QAccessibleQuickSlider gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QAccessibleQuickSlider__QList_QAccessible_Attribute(
    QList<QAccessible::Attribute> *self) {
  delete self;
}

#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(accessibility)

//  the QMetaType of QAccessibleQuickSlider, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAccessibleQuickSlider() {
  return new QMetaType(QMetaType::fromType<QAccessibleQuickSlider>());
}

#endif  // QT_CONFIG(accessibility)
