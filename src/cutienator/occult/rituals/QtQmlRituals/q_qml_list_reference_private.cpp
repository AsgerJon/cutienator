//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmllist_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmllist_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetatype.h>
#include <QtQml/qqmllist.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/qqmllist.h>
#include <QtQml/private/qqmllist_p.h>
#include <QtQml/private/qqmlcontextdata_p.h>
#include <QtQml/private/qqmlproperty_p.h>
#include <QtQml/private/qqmlpropertycache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/qml/qml/qqmllist.cpp, line 24, as _ZN24QQmlListReferencePrivateC1Ev
inline QQmlListReferencePrivate::QQmlListReferencePrivate()
: refCount(1)
{
}

//  from ../qtdeclarative/src/qml/qml/qqmllist.cpp, line 29, as _ZN24QQmlListReferencePrivate4initERK16QQmlListPropertyI7QObjectE9QMetaType
inline QQmlListReference QQmlListReferencePrivate::init(
        const QQmlListProperty<QObject> &prop, QMetaType propType)
{
    QQmlListReference rv;

    if (!prop.object) return rv;

    rv.d = new QQmlListReferencePrivate;
    rv.d->object = prop.object;
    rv.d->property = prop;
    rv.d->propertyType = propType;

    return rv;
}

//  from ../qtdeclarative/src/qml/qml/qqmllist.cpp, line 44, as _ZN24QQmlListReferencePrivate6addrefEv
inline void QQmlListReferencePrivate::addref()
{
    Q_ASSERT(refCount > 0);
    ++refCount;
}

//  from ../qtdeclarative/src/qml/qml/qqmllist.cpp, line 50, as _ZN24QQmlListReferencePrivate7releaseEv
inline void QQmlListReferencePrivate::release()
{
    Q_ASSERT(refCount > 0);
    --refCount;
    if (!refCount)
        delete this;
}
//  -----------------------------------------------------------------------

//  QQmlListReferencePrivate::QQmlListReferencePrivate()
extern "C" Q_DECL_EXPORT
QQmlListReferencePrivate *ritual_ZN24QQmlListReferencePrivateC1Ev() {
  return new QQmlListReferencePrivate();
}

//  QQmlListReference QQmlListReferencePrivate::init(const
//      QQmlListProperty<QObject> &a0, QMetaType a1)
extern "C" Q_DECL_EXPORT
QQmlListReference *ritual_ZN24QQmlListReferencePrivate4initERK16QQmlListPropertyI7QObjectE9QMetaType(
    const QQmlListProperty<QObject> *a0,
    const QMetaType *a1) {
  return new QQmlListReference(QQmlListReferencePrivate::init(*a0, *a1));
}

//  void QQmlListReferencePrivate::addref()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQmlListReferencePrivate6addrefEv(
    QQmlListReferencePrivate *self) {
  self->addref();
}

//  void QQmlListReferencePrivate::release()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQmlListReferencePrivate7releaseEv(
    QQmlListReferencePrivate *self) {
  self->release();
}

//  QQmlListReferencePrivate *QQmlListReferencePrivate::get(QQmlListReference
//      *ref)
extern "C" Q_DECL_EXPORT
QQmlListReferencePrivate *ritual_ZN24QQmlListReferencePrivate3getEP17QQmlListReference(
    QQmlListReference *ref) {
  return QQmlListReferencePrivate::get(ref);
}

//  const QMetaObject *QQmlListReferencePrivate::elementType()
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZN24QQmlListReferencePrivate11elementTypeEv(
    QQmlListReferencePrivate *self) {
  return self->elementType();
}

//  QQmlListReferencePrivate::~QQmlListReferencePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQmlListReferencePrivateD1Ev(
    QQmlListReferencePrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlListReferencePrivate::QQmlListReferencePrivate(const
//      QQmlListReferencePrivate &other)
extern "C" Q_DECL_EXPORT
QQmlListReferencePrivate *ritual_ZN24QQmlListReferencePrivateC1ERKS_(
    const QQmlListReferencePrivate *other) {
  return new QQmlListReferencePrivate(*other);
}

//  reads the data member QMetaType QQmlListReferencePrivate::propertyType
extern "C" Q_DECL_EXPORT
QMetaType *ritual_get_24QQmlListReferencePrivate12propertyType(
    QQmlListReferencePrivate *self) {
  return &self->propertyType;
}

//  writes the data member QMetaType QQmlListReferencePrivate::propertyType
extern "C" Q_DECL_EXPORT
void ritual_set_24QQmlListReferencePrivate12propertyType(
    QQmlListReferencePrivate *self,
    const QMetaType *value) {
  self->propertyType = *value;
}

//  reads the data member int QQmlListReferencePrivate::refCount
extern "C" Q_DECL_EXPORT
int ritual_get_24QQmlListReferencePrivate8refCount(
    QQmlListReferencePrivate *self) {
  return self->refCount;
}

//  writes the data member int QQmlListReferencePrivate::refCount
extern "C" Q_DECL_EXPORT
void ritual_set_24QQmlListReferencePrivate8refCount(
    QQmlListReferencePrivate *self,
    int value) {
  self->refCount = value;
}

//  reads the data member const QMetaObject *
//      QQmlListReferencePrivate::m_elementType
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_get_24QQmlListReferencePrivate13m_elementType(
    QQmlListReferencePrivate *self) {
  return self->m_elementType;
}

//  writes the data member const QMetaObject *
//      QQmlListReferencePrivate::m_elementType
extern "C" Q_DECL_EXPORT
void ritual_set_24QQmlListReferencePrivate13m_elementType(
    QQmlListReferencePrivate *self,
    const QMetaObject *value) {
  self->m_elementType = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qobject.h>

//  reads the data member QPointer<QObject> QQmlListReferencePrivate::object
extern "C" Q_DECL_EXPORT
QObject *ritual_get_24QQmlListReferencePrivate6object(
    QQmlListReferencePrivate *self) {
  return (self->object).data();
}

//  writes the data member QPointer<QObject> QQmlListReferencePrivate::object
extern "C" Q_DECL_EXPORT
void ritual_set_24QQmlListReferencePrivate6object(
    QQmlListReferencePrivate *self,
    QObject *value) {
  self->object = QPointer<QObject>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  the QMetaType of QQmlListReferencePrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlListReferencePrivate() {
  return new QMetaType(QMetaType::fromType<QQmlListReferencePrivate>());
}
