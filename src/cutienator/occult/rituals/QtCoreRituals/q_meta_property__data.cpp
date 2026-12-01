//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qmetaobject.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCore/qmetaobject.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetaobject.h>
#include <QtCore/private/qmetaobject_p.h>
#include <QtCore/qmetatype.h>
#include <QtCore/private/qmetatype_p.h>
#include <QtCore/qobject.h>
#include <QtCore/private/qobject_p.h>
#include <QtCore/qcoreapplication.h>
#include <QtCore/qspan.h>
#include <QtCore/qvariant.h>
#include <QtCore/qthread.h>
#include <QtCore/private/qthread_p.h>
#if QT_CONFIG(thread)
#include <QtCore/private/qlatch_p.h>
#endif
#include <QtCore/private/qmetaobject_moc_p.h>
#include <ctype.h>
#include <memory>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from src/corelib/kernel/qmetaobject.cpp, line 124, as local:qmetaobject.cpp:priv
static inline const QMetaObjectPrivate *priv(const uint* data)
{ return reinterpret_cast<const QMetaObjectPrivate*>(data); }

//  from src/corelib/kernel/qmetaobject.cpp, line 3855, as _ZNK13QMetaProperty4Data5indexEPK11QMetaObject
inline int QMetaProperty::Data::index(const QMetaObject *mobj) const
{
#if QT_VERSION >= QT_VERSION_CHECK(7, 0, 0)
#  warning "Consider changing Size to a power of 2"
#endif
    return (unsigned(d - mobj->d.data) - priv(mobj->d.data)->propertyData) / Size;
}
//  -----------------------------------------------------------------------

//  uint QMetaProperty::Data::name() const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK13QMetaProperty4Data4nameEv(const QMetaProperty::Data *self) {
  return self->name();
}

//  uint QMetaProperty::Data::type() const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK13QMetaProperty4Data4typeEv(const QMetaProperty::Data *self) {
  return self->type();
}

//  uint QMetaProperty::Data::flags() const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK13QMetaProperty4Data5flagsEv(
    const QMetaProperty::Data *self) {
  return self->flags();
}

//  uint QMetaProperty::Data::notifyIndex() const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK13QMetaProperty4Data11notifyIndexEv(
    const QMetaProperty::Data *self) {
  return self->notifyIndex();
}

//  uint QMetaProperty::Data::revision() const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK13QMetaProperty4Data8revisionEv(
    const QMetaProperty::Data *self) {
  return self->revision();
}

//  int QMetaProperty::Data::index(const QMetaObject *mobj) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QMetaProperty4Data5indexEPK11QMetaObject(
    const QMetaProperty::Data *self,
    const QMetaObject *mobj) {
  return self->index(mobj);
}

//  QMetaProperty::Data::Data()
extern "C" Q_DECL_EXPORT
QMetaProperty::Data *ritual_ZN13QMetaProperty4DataC1Ev() {
  return new QMetaProperty::Data();
}

//  reads the data member const uint * QMetaProperty::Data::d
extern "C" Q_DECL_EXPORT
const uint *ritual_get_13QMetaProperty4Data1d(QMetaProperty::Data *self) {
  return self->d;
}

//  writes the data member const uint * QMetaProperty::Data::d
extern "C" Q_DECL_EXPORT
void ritual_set_13QMetaProperty4Data1d(
    QMetaProperty::Data *self,
    const uint *value) {
  self->d = value;
}
