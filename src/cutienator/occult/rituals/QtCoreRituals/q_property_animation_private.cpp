//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qpropertyanimation_p.h, Qt 6.12.0. Edited by
//  hand on 2026-11-30 (the hand fix): the rituals the cute class calls that
//  this file lacked are added at its end, under the heading of that day:
//  written by dev_tooling.RitualGenerator, with its probe compiled as the
//  summon compiles the file, which its probe of every part at once refused.
//  Kept as it is when the generator runs again.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(animation)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/qpropertyanimation.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qpropertyanimation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtCore/qvariant.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include "qvariantanimation.h"
#include "qvariantanimation_p.h"
#include <QtCore/qrect.h>
#include <QtCore/qline.h>
#include <QtCore/qmutex.h>
#include <QtCore/private/qlocking_p.h>
#include <algorithm>
#include "qpropertyanimation.h"
#include "qanimationgroup.h"
#include "qpropertyanimation_p.h"
#include <QtCore/QMutex>
#include <QtCore/QHash>
#include <QtCore/private/qlocking_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/corelib/animation/qvariantanimation.cpp, line 159, as _ZN24QVariantAnimationPrivate13convertValuesEi
inline void QVariantAnimationPrivate::convertValues(int t)
{
    auto type = QMetaType(t);
    //this ensures that all the keyValues are of type t
    for (int i = 0; i < keyValues.size(); ++i) {
        QVariantAnimation::KeyValue &pair = keyValues[i];
        pair.second.convert(type);
    }
    //we also need update to the current interval if needed
    currentInterval.start.second.convert(type);
    currentInterval.end.second.convert(type);

    //... and the interpolator
    updateInterpolator();
}

//  from src/corelib/animation/qpropertyanimation.cpp, line 100, as _ZN25QPropertyAnimationPrivate14updatePropertyERK8QVariant
inline void QPropertyAnimationPrivate::updateProperty(const QVariant &newValue)
{
    if (state == QAbstractAnimation::Stopped)
        return;

    if (!targetObject)
        return;

    if (newValue.userType() == propertyType) {
        //no conversion is needed, we directly call the QMetaObject::metacall
        //check QMetaProperty::write for an explanation of these
        int status = -1;
        int flags = 0;
        void *argv[] = { const_cast<void *>(newValue.constData()), const_cast<QVariant *>(&newValue), &status, &flags };
        QMetaObject::metacall(targetObject, QMetaObject::WriteProperty, propertyIndex, argv);
    } else {
        targetObject->setProperty(propertyName.value().constData(), newValue);
    }
}
//  -----------------------------------------------------------------------

//  QPropertyAnimation *QPropertyAnimationPrivate::q_func()
extern "C" Q_DECL_EXPORT
QPropertyAnimation *ritual_ZN25QPropertyAnimationPrivate6q_funcEv(
    QPropertyAnimationPrivate *self) {
  return self->q_func();
}

//  const QPropertyAnimation *QPropertyAnimationPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QPropertyAnimation *ritual_ZNK25QPropertyAnimationPrivate6q_funcEv(
    const QPropertyAnimationPrivate *self) {
  return self->q_func();
}

//  void QPropertyAnimationPrivate::setTargetObjectForwarder(QObject *target)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QPropertyAnimationPrivate24setTargetObjectForwarderEP7QObject(
    QPropertyAnimationPrivate *self,
    QObject *target) {
  self->setTargetObjectForwarder(target);
}

//  void QPropertyAnimationPrivate::targetObjectDestroyed()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QPropertyAnimationPrivate21targetObjectDestroyedEv(
    QPropertyAnimationPrivate *self) {
  self->targetObjectDestroyed();
}

//  void QPropertyAnimationPrivate::setPropertyName(const QByteArray
//      &propertyName)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QPropertyAnimationPrivate15setPropertyNameERK10QByteArray(
    QPropertyAnimationPrivate *self,
    const QByteArray *propertyName) {
  self->setPropertyName(*propertyName);
}

//  void QPropertyAnimationPrivate::updateProperty(const QVariant &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QPropertyAnimationPrivate14updatePropertyERK8QVariant(
    QPropertyAnimationPrivate *self,
    const QVariant *a0) {
  self->updateProperty(*a0);
}

#endif  // QT_CONFIG(animation)

//  Added by dev_tooling.RitualGenerator on 2026-11-30 (the hand fix
//  of the classes its probe refused): the rituals the cute class
//  calls that this file did not have yet.

#if QT_CONFIG(animation)
#if QT_CONFIG(animation)
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qvariantanimation.h>
#include <QtCore/private/qvariantanimation_p.h>
#include <QtCore/qanimationgroup.h>
#include <QtCore/private/qpropertyanimation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/corelib/animation/qvariantanimation.cpp, line 118, as local:qvariantanimation.cpp:defaultInterpolator
static QVariant defaultInterpolator(const void *, const void *, qreal)
{
    return QVariant();
}

//  from src/corelib/animation/qvariantanimation.cpp, line 153, as _ZN24QVariantAnimationPrivateC2Ev
inline QVariantAnimationPrivate::QVariantAnimationPrivate() : duration(250), interpolator(&defaultInterpolator)
{ }

//  from src/corelib/animation/qvariantanimation.cpp, line 156, as _ZN24QVariantAnimationPrivateD2Ev
inline QVariantAnimationPrivate::~QVariantAnimationPrivate()
    = default;

//  from src/corelib/animation/qpropertyanimation.cpp, line 67, as _ZN25QPropertyAnimationPrivateD1Ev
inline QPropertyAnimationPrivate::~QPropertyAnimationPrivate()
    = default;

//  from src/corelib/animation/qvariantanimation.cpp, line 175, as _ZN24QVariantAnimationPrivate18updateInterpolatorEv
inline void QVariantAnimationPrivate::updateInterpolator()
{
    int type = currentInterval.start.second.userType();
    if (type == currentInterval.end.second.userType())
        interpolator = getInterpolator(type);
    else
        interpolator = nullptr;

    //we make sure that the interpolator is always set to something
    if (!interpolator)
        interpolator = &defaultInterpolator;
}

//  from src/corelib/animation/qpropertyanimation.cpp, line 70, as _ZN25QPropertyAnimationPrivate18updateMetaPropertyEv
inline void QPropertyAnimationPrivate::updateMetaProperty()
{
    const QObject *target = targetObject.valueBypassingBindings();
    if (!target || propertyName.value().isEmpty()) {
        propertyType = QMetaType::UnknownType;
        propertyIndex = -1;
        return;
    }

    //propertyType will be set to a valid type only if there is a Q_PROPERTY
    //otherwise it will be set to QVariant::Invalid at the end of this function
    propertyType = target->property(propertyName.value()).userType();
    propertyIndex = target->metaObject()->indexOfProperty(propertyName.value());

    if (propertyType != QMetaType::UnknownType)
        convertValues(propertyType);
    if (propertyIndex == -1) {
        //there is no Q_PROPERTY on the object
        propertyType = QMetaType::UnknownType;
        if (!target->dynamicPropertyNames().contains(propertyName))
            qWarning("QPropertyAnimation: you're trying to animate a non-existing property %s of "
                     "your QObject",
                     propertyName.value().constData());
    } else if (!target->metaObject()->property(propertyIndex).isWritable()) {
        qWarning("QPropertyAnimation: you're trying to animate the non-writable property %s of "
                 "your QObject",
                 propertyName.value().constData());
    }
}

//  -----------------------------------------------------------------------

//  QPropertyAnimationPrivate::QPropertyAnimationPrivate()
extern "C" Q_DECL_EXPORT
QPropertyAnimationPrivate *ritual_ZN25QPropertyAnimationPrivateC1Ev() {
  return new QPropertyAnimationPrivate();
}

//  size_t QPropertyAnimationPrivate::_qt_property_targetObject_offset()
extern "C" Q_DECL_EXPORT
size_t ritual_ZN25QPropertyAnimationPrivate32_qt_property_targetObject_offsetEv() {
  return QPropertyAnimationPrivate::_qt_property_targetObject_offset();
}

//  size_t QPropertyAnimationPrivate::_qt_property_propertyName_offset()
extern "C" Q_DECL_EXPORT
size_t ritual_ZN25QPropertyAnimationPrivate32_qt_property_propertyName_offsetEv() {
  return QPropertyAnimationPrivate::_qt_property_propertyName_offset();
}

//  void QPropertyAnimationPrivate::updateMetaProperty()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QPropertyAnimationPrivate18updateMetaPropertyEv(
    QPropertyAnimationPrivate *self) {
  self->updateMetaProperty();
}

//  reads the data member int QPropertyAnimationPrivate::propertyType
extern "C" Q_DECL_EXPORT
int ritual_get_25QPropertyAnimationPrivate12propertyType(
    QPropertyAnimationPrivate *self) {
  return self->propertyType;
}

//  writes the data member int QPropertyAnimationPrivate::propertyType
extern "C" Q_DECL_EXPORT
void ritual_set_25QPropertyAnimationPrivate12propertyType(
    QPropertyAnimationPrivate *self,
    int value) {
  self->propertyType = value;
}

//  reads the data member int QPropertyAnimationPrivate::propertyIndex
extern "C" Q_DECL_EXPORT
int ritual_get_25QPropertyAnimationPrivate13propertyIndex(
    QPropertyAnimationPrivate *self) {
  return self->propertyIndex;
}

//  writes the data member int QPropertyAnimationPrivate::propertyIndex
extern "C" Q_DECL_EXPORT
void ritual_set_25QPropertyAnimationPrivate13propertyIndex(
    QPropertyAnimationPrivate *self,
    int value) {
  self->propertyIndex = value;
}

#endif  // QT_CONFIG(animation)
#endif  // QT_CONFIG(animation)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(animation)
#if QT_CONFIG(animation)

//  QPropertyAnimationPrivate::~QPropertyAnimationPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QPropertyAnimationPrivateD1Ev(
    QPropertyAnimationPrivate *self) {
  delete self;
}

#endif  // QT_CONFIG(animation)
#endif  // QT_CONFIG(animation)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(animation)
#if QT_CONFIG(animation)

//  the QMetaType of QPropertyAnimationPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPropertyAnimationPrivate() {
  return new QMetaType(QMetaType::fromType<QPropertyAnimationPrivate>());
}

#endif  // QT_CONFIG(animation)
#endif  // QT_CONFIG(animation)
