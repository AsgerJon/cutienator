//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmldelegatemodel_p_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmldelegatemodel_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmldelegatemodel_p_p.h>
#include <QtQml/qqmlinfo.h>
#include <QtCore/private/qabstractitemmodel_p.h>
#include <QtCore/private/qcoreapplication_p.h>
#include <QtQml/private/qjsvalue_p.h>
#include <QtCore/private/qmetaobjectbuilder_p.h>
#include <QtQmlModels/private/qqmlabstractdelegatecomponent_p.h>
#include <QtQmlModels/private/qqmladaptormodel_p.h>
#include <QtQml/private/qqmlanybinding_p.h>
#include <QtQmlModels/private/qqmlchangeset_p.h>
#include <QtQml/private/qqmlcomponent_p.h>
#include <QtQml/private/qqmlengine_p.h>
#include <QtQml/private/qqmlpropertytopropertybinding_p.h>
#include <QtQmlModels/private/qqmltableinstancemodel_p.h>
#include <QtQmlModels/private/qquickpackage_p.h>
#include <QtQml/private/qv4functionobject_p.h>
#include <QtQml/private/qv4objectiterator_p.h>
#include <QtQml/private/qv4value_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/qmlmodels/qqmldelegatemodel.cpp, line 1473, as _ZN24QQmlDelegateModelPrivate12removeGroupsEN18QQmlListCompositor8iteratorEiNS0_5GroupEi
inline void QQmlDelegateModelPrivate::removeGroups(
        Compositor::iterator from, int count, Compositor::Group group, int groupFlags)
{
    QList<Compositor::Remove> removes;
    m_compositor.clearFlags(from, count, group, groupFlags, &removes);
    itemsRemoved(removes);
    emitChanges();
}

//  from ../qtdeclarative/src/qmlmodels/qqmldelegatemodel.cpp, line 1464, as _ZN24QQmlDelegateModelPrivate9addGroupsEN18QQmlListCompositor8iteratorEiNS0_5GroupEi
inline void QQmlDelegateModelPrivate::addGroups(
        Compositor::iterator from, int count, Compositor::Group group, int groupFlags)
{
    QList<Compositor::Insert> inserts;
    m_compositor.setFlags(from, count, group, groupFlags, &inserts);
    itemsInserted(inserts);
    emitChanges();
}

//  from ../qtdeclarative/src/qmlmodels/qqmldelegatemodel.cpp, line 2657, as _ZN35QQmlDelegateModelAttachedMetaObjectD1Ev
inline QQmlDelegateModelAttachedMetaObject::~QQmlDelegateModelAttachedMetaObject()
{
    ::free(metaObject);
}

//  from ../qtdeclarative/src/qmlmodels/qqmldelegatemodel.cpp, line 2662, as _ZN35QQmlDelegateModelAttachedMetaObject15objectDestroyedEP7QObject
inline void QQmlDelegateModelAttachedMetaObject::objectDestroyed(QObject *)
{
    release();
}
//  -----------------------------------------------------------------------

//  QQmlDelegateModelAttachedMetaObject::~QQmlDelegateModelAttachedMetaObject
//      ()
extern "C" Q_DECL_EXPORT
void ritual_ZN35QQmlDelegateModelAttachedMetaObjectD1Ev(
    QQmlDelegateModelAttachedMetaObject *self) {
  delete self;
}

//  void QQmlDelegateModelAttachedMetaObject::objectDestroyed(QObject *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN35QQmlDelegateModelAttachedMetaObject15objectDestroyedEP7QObject(
    QQmlDelegateModelAttachedMetaObject *self,
    QObject *a0) {
  self->objectDestroyed(a0);
}

#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_delegate_model)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)

//  reads the data member QQmlDelegateModelItemMetaType *const
//      QQmlDelegateModelAttachedMetaObject::metaType
extern "C" Q_DECL_EXPORT
QQmlDelegateModelItemMetaType *ritual_get_35QQmlDelegateModelAttachedMetaObject8metaType(
    QQmlDelegateModelAttachedMetaObject *self) {
  return self->metaType;
}

//  reads the data member QMetaObject *const
//      QQmlDelegateModelAttachedMetaObject::metaObject
extern "C" Q_DECL_EXPORT
QMetaObject *ritual_get_35QQmlDelegateModelAttachedMetaObject10metaObject(
    QQmlDelegateModelAttachedMetaObject *self) {
  return self->metaObject;
}

//  reads the data member const int
//      QQmlDelegateModelAttachedMetaObject::memberPropertyOffset
extern "C" Q_DECL_EXPORT
int ritual_get_35QQmlDelegateModelAttachedMetaObject20memberPropertyOffset(
    QQmlDelegateModelAttachedMetaObject *self) {
  return self->memberPropertyOffset;
}

//  reads the data member const int
//      QQmlDelegateModelAttachedMetaObject::indexPropertyOffset
extern "C" Q_DECL_EXPORT
int ritual_get_35QQmlDelegateModelAttachedMetaObject19indexPropertyOffset(
    QQmlDelegateModelAttachedMetaObject *self) {
  return self->indexPropertyOffset;
}

#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_delegate_model)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)

//  the QMetaType of QQmlDelegateModelAttachedMetaObject, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlDelegateModelAttachedMetaObject() {
  return new QMetaType(QMetaType::fromType<QQmlDelegateModelAttachedMetaObject>());
}

#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_delegate_model)
