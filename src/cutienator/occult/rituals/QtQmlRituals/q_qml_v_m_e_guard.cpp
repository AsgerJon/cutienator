//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlvme_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlvme_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlvme_p.h>
#include <QtCore/private/qmetaobjectbuilder_p.h>
#include <QtQml/qqmlengine.h>
#include <QtQml/private/qqmlcomponent_p.h>
#include <QtCore/QStack>
#include <QtCore/QPointF>
#include <QtCore/QSizeF>
#include <QtCore/QRectF>
#include <QtCore/qdebug.h>
#include <QtCore/qvarlengtharray.h>
#include <QtCore/qcoreapplication.h>
#include <QtCore/qdatetime.h>
#include <QtCore/qvarlengtharray.h>
#include <QtQml/qjsvalue.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/qml/qml/qqmlvme.cpp, line 41, as _ZN12QQmlVMEGuardC1Ev
inline QQmlVMEGuard::QQmlVMEGuard()
: m_objectCount(0), m_objects(nullptr), m_contextCount(0), m_contexts(nullptr)
{
}

//  from ../qtdeclarative/src/qml/qml/qqmlvme.cpp, line 46, as _ZN12QQmlVMEGuardD1Ev
inline QQmlVMEGuard::~QQmlVMEGuard()
{
    clear();
}

//  from ../qtdeclarative/src/qml/qml/qqmlvme.cpp, line 51, as _ZN12QQmlVMEGuard5guardEP17QQmlObjectCreator
inline void QQmlVMEGuard::guard(QQmlObjectCreator *creator)
{
    clear();

    std::vector<QQmlGuard<QObject>> &objects = creator->allCreatedObjects();
    m_objectCount = objects.size();
    m_objects = new QQmlGuard<QObject>[m_objectCount];
    for (size_t ii = 0; ii < m_objectCount; ++ii)
        m_objects[ii] = objects[ii];

    m_contextCount = 1;
    m_contexts = new QQmlGuardedContextData[m_contextCount];
    m_contexts[0] = creator->parentContextData();
}

//  from ../qtdeclarative/src/qml/qml/qqmlvme.cpp, line 66, as _ZN12QQmlVMEGuard5clearEv
inline void QQmlVMEGuard::clear()
{
    delete [] m_objects;
    delete [] m_contexts;

    m_objectCount = 0;
    m_objects = nullptr;
    m_contextCount = 0;
    m_contexts = nullptr;
}

//  from ../qtdeclarative/src/qml/qml/qqmlvme.cpp, line 77, as _ZNK12QQmlVMEGuard4isOKEv
inline bool QQmlVMEGuard::isOK() const
{
    for (size_t ii = 0; ii < m_objectCount; ++ii)
        if (m_objects[ii].isNull())
            return false;

    for (int ii = 0; ii < m_contextCount; ++ii)
        if (m_contexts[ii].isNull() || !m_contexts[ii]->engine())
            return false;

    return true;
}
//  -----------------------------------------------------------------------

//  QQmlVMEGuard::QQmlVMEGuard()
extern "C" Q_DECL_EXPORT
QQmlVMEGuard *ritual_ZN12QQmlVMEGuardC1Ev() {
  return new QQmlVMEGuard();
}

//  QQmlVMEGuard::~QQmlVMEGuard()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlVMEGuardD1Ev(QQmlVMEGuard *self) {
  delete self;
}

//  void QQmlVMEGuard::guard(QQmlObjectCreator *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlVMEGuard5guardEP17QQmlObjectCreator(
    QQmlVMEGuard *self,
    QQmlObjectCreator *a0) {
  self->guard(a0);
}

//  void QQmlVMEGuard::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlVMEGuard5clearEv(QQmlVMEGuard *self) {
  self->clear();
}

//  bool QQmlVMEGuard::isOK() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QQmlVMEGuard4isOKEv(const QQmlVMEGuard *self) {
  return self->isOK();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlVMEGuard::QQmlVMEGuard(const QQmlVMEGuard &other)
extern "C" Q_DECL_EXPORT
QQmlVMEGuard *ritual_ZN12QQmlVMEGuardC1ERKS_(const QQmlVMEGuard *other) {
  return new QQmlVMEGuard(*other);
}

//  reads the data member size_t QQmlVMEGuard::m_objectCount
extern "C" Q_DECL_EXPORT
size_t ritual_get_12QQmlVMEGuard13m_objectCount(QQmlVMEGuard *self) {
  return self->m_objectCount;
}

//  writes the data member size_t QQmlVMEGuard::m_objectCount
extern "C" Q_DECL_EXPORT
void ritual_set_12QQmlVMEGuard13m_objectCount(
    QQmlVMEGuard *self,
    size_t value) {
  self->m_objectCount = value;
}

//  reads the data member QQmlGuard<QObject> * QQmlVMEGuard::m_objects
extern "C" Q_DECL_EXPORT
QQmlGuard<QObject> *ritual_get_12QQmlVMEGuard9m_objects(QQmlVMEGuard *self) {
  return self->m_objects;
}

//  writes the data member QQmlGuard<QObject> * QQmlVMEGuard::m_objects
extern "C" Q_DECL_EXPORT
void ritual_set_12QQmlVMEGuard9m_objects(
    QQmlVMEGuard *self,
    QQmlGuard<QObject> *value) {
  self->m_objects = value;
}

//  reads the data member int QQmlVMEGuard::m_contextCount
extern "C" Q_DECL_EXPORT
int ritual_get_12QQmlVMEGuard14m_contextCount(QQmlVMEGuard *self) {
  return self->m_contextCount;
}

//  writes the data member int QQmlVMEGuard::m_contextCount
extern "C" Q_DECL_EXPORT
void ritual_set_12QQmlVMEGuard14m_contextCount(
    QQmlVMEGuard *self,
    int value) {
  self->m_contextCount = value;
}

//  reads the data member QQmlGuardedContextData * QQmlVMEGuard::m_contexts
extern "C" Q_DECL_EXPORT
QQmlGuardedContextData *ritual_get_12QQmlVMEGuard10m_contexts(
    QQmlVMEGuard *self) {
  return self->m_contexts;
}

//  writes the data member QQmlGuardedContextData * QQmlVMEGuard::m_contexts
extern "C" Q_DECL_EXPORT
void ritual_set_12QQmlVMEGuard10m_contexts(
    QQmlVMEGuard *self,
    QQmlGuardedContextData *value) {
  self->m_contexts = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlVMEGuard, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlVMEGuard() {
  return new QMetaType(QMetaType::fromType<QQmlVMEGuard>());
}
