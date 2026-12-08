//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlvmemetaobject_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlvmemetaobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlvmemetaobject_p.h>
#include <QtQml/private/qqmlrefcount_p.h>
#include <QtQml/private/qqmlpropertyvalueinterceptor_p.h>
#include <QtQml/qqmlinfo.h>
#include <QtQml/private/qqmlglobal_p.h>
#include <QtQml/private/qqmlpropertycachecreator_p.h>
#include <QtQml/private/qqmlpropertycachemethodarguments_p.h>
#include <QtQml/private/qqmlvaluetypewrapper_p.h>
#include <QtQml/private/qv4functionobject_p.h>
#include <QtQml/private/qv4jscall_p.h>
#include <QtQml/private/qv4object_p.h>
#include <QtQml/private/qv4qobjectwrapper_p.h>
#include <QtQml/private/qv4runtime_p.h>
#include <QtQml/private/qv4scopedvalue_p.h>
#include <QtQml/private/qv4sequenceobject_p.h>
#include <QtQml/private/qv4variantassociationobject_p.h>
#include <QtQml/private/qv4variantobject_p.h>
#include <QtCore/qmetasequence.h>
#include <climits> // for CHAR_BIT
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/qml/qml/qqmlvmemetaobject.cpp, line 209, as _ZN24QQmlVMEVariantQObjectPtr15setGuardedValueEP7QObjectP17QQmlVMEMetaObjecti
inline void QQmlVMEVariantQObjectPtr::setGuardedValue(QObject *obj, QQmlVMEMetaObject *target, int index)
{
    m_target = target;
    m_index = index;
    setObject(obj);
}
//  -----------------------------------------------------------------------

//  void QQmlVMEVariantQObjectPtr::setGuardedValue(QObject *obj,
//      QQmlVMEMetaObject *target, int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQmlVMEVariantQObjectPtr15setGuardedValueEP7QObjectP17QQmlVMEMetaObjecti(
    QQmlVMEVariantQObjectPtr *self,
    QObject *obj,
    QQmlVMEMetaObject *target,
    int index) {
  self->setGuardedValue(obj, target, index);
}

//  QQmlVMEVariantQObjectPtr::~QQmlVMEVariantQObjectPtr()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQmlVMEVariantQObjectPtrD1Ev(
    QQmlVMEVariantQObjectPtr *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QQmlVMEVariantQObjectPtr::QQmlVMEVariantQObjectPtr(const
//      QQmlVMEVariantQObjectPtr &other)
extern "C" Q_DECL_EXPORT
QQmlVMEVariantQObjectPtr *ritual_ZN24QQmlVMEVariantQObjectPtrC1ERKS_(
    const QQmlVMEVariantQObjectPtr *other) {
  return new QQmlVMEVariantQObjectPtr(*other);
}

//  reads the data member QQmlVMEMetaObject *
//      QQmlVMEVariantQObjectPtr::m_target
extern "C" Q_DECL_EXPORT
QQmlVMEMetaObject *ritual_get_24QQmlVMEVariantQObjectPtr8m_target(
    QQmlVMEVariantQObjectPtr *self) {
  return self->m_target;
}

//  writes the data member QQmlVMEMetaObject *
//      QQmlVMEVariantQObjectPtr::m_target
extern "C" Q_DECL_EXPORT
void ritual_set_24QQmlVMEVariantQObjectPtr8m_target(
    QQmlVMEVariantQObjectPtr *self,
    QQmlVMEMetaObject *value) {
  self->m_target = value;
}

//  reads the data member int QQmlVMEVariantQObjectPtr::m_index
extern "C" Q_DECL_EXPORT
int ritual_get_24QQmlVMEVariantQObjectPtr7m_index(
    QQmlVMEVariantQObjectPtr *self) {
  return self->m_index;
}

//  writes the data member int QQmlVMEVariantQObjectPtr::m_index
extern "C" Q_DECL_EXPORT
void ritual_set_24QQmlVMEVariantQObjectPtr7m_index(
    QQmlVMEVariantQObjectPtr *self,
    int value) {
  self->m_index = value;
}

//  QList<QQmlVMEVariantQObjectPtr *>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlVMEVariantQObjectPtr *> *ritual_list_make_QQmlVMEVariantQObjectPtr_ptr() {
  return new QList<QQmlVMEVariantQObjectPtr *>();
}

//  void QList<QQmlVMEVariantQObjectPtr *>::append(const
//      QQmlVMEVariantQObjectPtr * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlVMEVariantQObjectPtr_ptr(
    QList<QQmlVMEVariantQObjectPtr *> *self,
    QQmlVMEVariantQObjectPtr *element) {
  self->append(element);
}

//  qsizetype QList<QQmlVMEVariantQObjectPtr *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlVMEVariantQObjectPtr_ptr(
    const QList<QQmlVMEVariantQObjectPtr *> *self) {
  return self->size();
}

//  const QQmlVMEVariantQObjectPtr * &QList<QQmlVMEVariantQObjectPtr
//      *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQmlVMEVariantQObjectPtr *ritual_list_at_QQmlVMEVariantQObjectPtr_ptr(
    const QList<QQmlVMEVariantQObjectPtr *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QQmlVMEVariantQObjectPtr *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlVMEVariantQObjectPtr_ptr(
    QList<QQmlVMEVariantQObjectPtr *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QList<QQmlVMEVariantQObjectPtr *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQmlVMEVariantQObjectPtr_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QQmlVMEVariantQObjectPtr *>>());
}

//  the QMetaSequence of QList<QQmlVMEVariantQObjectPtr *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQmlVMEVariantQObjectPtr_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQmlVMEVariantQObjectPtr *>>());
}
