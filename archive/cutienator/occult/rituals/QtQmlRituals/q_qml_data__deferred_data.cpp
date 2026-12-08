//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmldata_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmldata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmldata_p.h>
#include <QtCore/private/qmetaobject_p.h>
#include <QtQml/private/qqmlabstractbinding_p.h>
#include <QtQml/private/qqmlboundsignal_p.h>
#include <QtQml/private/qqmlcontextdata_p.h>
#include <QtQml/private/qqmlnotifier_p.h>
#include <QtCore/qtyperevision.h>
#include <QtCore/private/qthread_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/qml/qml/qqmldata.cpp, line 202, as _ZN8QQmlData12DeferredDataC1Ev
inline QQmlData::DeferredData::DeferredData() = default;

//  from ../qtdeclarative/src/qml/qml/qqmldata.cpp, line 203, as _ZN8QQmlData12DeferredDataD1Ev
inline QQmlData::DeferredData::~DeferredData() = default;
//  -----------------------------------------------------------------------

//  QQmlData::DeferredData::DeferredData()
extern "C" Q_DECL_EXPORT
QQmlData::DeferredData *ritual_ZN8QQmlData12DeferredDataC1Ev() {
  return new QQmlData::DeferredData();
}

//  QQmlData::DeferredData::~DeferredData()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QQmlData12DeferredDataD1Ev(QQmlData::DeferredData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  reads the data member unsigned int QQmlData::DeferredData::deferredIdx
extern "C" Q_DECL_EXPORT
unsigned int ritual_get_8QQmlData12DeferredData11deferredIdx(
    QQmlData::DeferredData *self) {
  return self->deferredIdx;
}

//  writes the data member unsigned int QQmlData::DeferredData::deferredIdx
extern "C" Q_DECL_EXPORT
void ritual_set_8QQmlData12DeferredData11deferredIdx(
    QQmlData::DeferredData *self,
    unsigned int value) {
  self->deferredIdx = value;
}

//  reads the data member QString QQmlData::DeferredData::inlineComponentName
extern "C" Q_DECL_EXPORT
QString *ritual_get_8QQmlData12DeferredData19inlineComponentName(
    QQmlData::DeferredData *self) {
  return new QString(self->inlineComponentName);
}

//  writes the data member QString
//      QQmlData::DeferredData::inlineComponentName
extern "C" Q_DECL_EXPORT
void ritual_set_8QQmlData12DeferredData19inlineComponentName(
    QQmlData::DeferredData *self,
    const QString *value) {
  self->inlineComponentName = *value;
}

//  QList<QQmlData::DeferredData *>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlData::DeferredData *> *ritual_list_make_QQmlData__DeferredData_ptr() {
  return new QList<QQmlData::DeferredData *>();
}

//  void QList<QQmlData::DeferredData *>::append(const QQmlData::DeferredData
//      * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlData__DeferredData_ptr(
    QList<QQmlData::DeferredData *> *self,
    QQmlData::DeferredData *element) {
  self->append(element);
}

//  qsizetype QList<QQmlData::DeferredData *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlData__DeferredData_ptr(
    const QList<QQmlData::DeferredData *> *self) {
  return self->size();
}

//  const QQmlData::DeferredData * &QList<QQmlData::DeferredData
//      *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQmlData::DeferredData *ritual_list_at_QQmlData__DeferredData_ptr(
    const QList<QQmlData::DeferredData *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QQmlData::DeferredData *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlData__DeferredData_ptr(
    QList<QQmlData::DeferredData *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlData::DeferredData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlData_DeferredData() {
  return new QMetaType(QMetaType::fromType<QQmlData::DeferredData>());
}

//  the QMetaType of QList<QQmlData::DeferredData *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQmlData__DeferredData_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QQmlData::DeferredData *>>());
}

//  the QMetaSequence of QList<QQmlData::DeferredData *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQmlData__DeferredData_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQmlData::DeferredData *>>());
}
