//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlpropertytopropertybinding_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlpropertytopropertybinding_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/qqmlproperty.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlanybinding_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetaobject.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlpropertytopropertybinding_p.h>
#include <QtQml/private/qqmlanybinding_p.h>
#include <QtQml/private/qqmlengine_p.h>
#include <QtQml/private/qqmlproperty_p.h>
#include <QtQml/private/qqmlvmemetaobject_p.h>
#include <QtQml/private/qv4alloca_p.h>
#include <QtQml/qqmlinfo.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/qml/qml/qqmlpropertytopropertybinding.cpp, line 52, as _ZN29QQmlPropertyToPropertyBindingC1EP10QQmlEngineRK12QQmlProperty
inline QQmlPropertyToPropertyBinding::QQmlPropertyToPropertyBinding(
        QQmlEngine *engine, const QQmlProperty &source)
    : engine(engine)
    , sourceObject(source.object())
    , sourcePropertyIndex(QQmlPropertyPrivate::get(source)->encodedIndex())
{
}
//  -----------------------------------------------------------------------

//  QQmlAnyBinding QQmlPropertyToPropertyBinding::create(QQmlEngine *engine,
//      const QQmlProperty &source, const QQmlProperty &target)
extern "C" Q_DECL_EXPORT
QQmlAnyBinding *ritual_ZN29QQmlPropertyToPropertyBinding6createEP10QQmlEngineRK12QQmlPropertyS4_(
    QQmlEngine *engine,
    const QQmlProperty *source,
    const QQmlProperty *target) {
  return new QQmlAnyBinding(
      QQmlPropertyToPropertyBinding::create(
          engine,
          *source,
          *target));
}

//  QQmlPropertyToPropertyBinding::QQmlPropertyToPropertyBinding(QQmlEngine
//      *engine, const QQmlProperty &source)
extern "C" Q_DECL_EXPORT
QQmlPropertyToPropertyBinding *ritual_ZN29QQmlPropertyToPropertyBindingC1EP10QQmlEngineRK12QQmlProperty(
    QQmlEngine *engine,
    const QQmlProperty *source) {
  return new QQmlPropertyToPropertyBinding(engine, *source);
}

//  void QQmlPropertyToPropertyBinding::doConnectNotify(QQmlNotifierEndpoint
//      *endpoint, const QMetaProperty &property)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QQmlPropertyToPropertyBinding15doConnectNotifyEP20QQmlNotifierEndpointRK13QMetaProperty(
    QQmlPropertyToPropertyBinding *self,
    QQmlNotifierEndpoint *endpoint,
    const QMetaProperty *property) {
  self->doConnectNotify(endpoint, *property);
}

//  QQmlPropertyToPropertyBinding::~QQmlPropertyToPropertyBinding()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QQmlPropertyToPropertyBindingD1Ev(
    QQmlPropertyToPropertyBinding *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQml/private/qqmlpropertyindex_p.h>

//  QQmlPropertyToPropertyBinding::QQmlPropertyToPropertyBinding(const
//      QQmlPropertyToPropertyBinding &other)
extern "C" Q_DECL_EXPORT
QQmlPropertyToPropertyBinding *ritual_ZN29QQmlPropertyToPropertyBindingC1ERKS_(
    const QQmlPropertyToPropertyBinding *other) {
  return new QQmlPropertyToPropertyBinding(*other);
}

//  reads the data member QQmlEngine * QQmlPropertyToPropertyBinding::engine
extern "C" Q_DECL_EXPORT
QQmlEngine *ritual_get_29QQmlPropertyToPropertyBinding6engine(
    QQmlPropertyToPropertyBinding *self) {
  return self->engine;
}

//  writes the data member QQmlEngine * QQmlPropertyToPropertyBinding::engine
extern "C" Q_DECL_EXPORT
void ritual_set_29QQmlPropertyToPropertyBinding6engine(
    QQmlPropertyToPropertyBinding *self,
    QQmlEngine *value) {
  self->engine = value;
}

//  reads the data member QObject *
//      QQmlPropertyToPropertyBinding::sourceObject
extern "C" Q_DECL_EXPORT
QObject *ritual_get_29QQmlPropertyToPropertyBinding12sourceObject(
    QQmlPropertyToPropertyBinding *self) {
  return self->sourceObject;
}

//  writes the data member QObject *
//      QQmlPropertyToPropertyBinding::sourceObject
extern "C" Q_DECL_EXPORT
void ritual_set_29QQmlPropertyToPropertyBinding12sourceObject(
    QQmlPropertyToPropertyBinding *self,
    QObject *value) {
  self->sourceObject = value;
}

//  reads the data member QQmlPropertyIndex
//      QQmlPropertyToPropertyBinding::sourcePropertyIndex
extern "C" Q_DECL_EXPORT
QQmlPropertyIndex *ritual_get_29QQmlPropertyToPropertyBinding19sourcePropertyIndex(
    QQmlPropertyToPropertyBinding *self) {
  return &self->sourcePropertyIndex;
}

//  writes the data member QQmlPropertyIndex
//      QQmlPropertyToPropertyBinding::sourcePropertyIndex
extern "C" Q_DECL_EXPORT
void ritual_set_29QQmlPropertyToPropertyBinding19sourcePropertyIndex(
    QQmlPropertyToPropertyBinding *self,
    const QQmlPropertyIndex *value) {
  self->sourcePropertyIndex = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlPropertyToPropertyBinding, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlPropertyToPropertyBinding() {
  return new QMetaType(QMetaType::fromType<QQmlPropertyToPropertyBinding>());
}
