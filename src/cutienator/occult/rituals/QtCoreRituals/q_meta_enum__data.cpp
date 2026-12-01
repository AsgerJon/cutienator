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

//  from src/corelib/kernel/qmetaobject.cpp, line 3712, as _ZNK9QMetaEnum4Data5indexEPK11QMetaObject
inline int QMetaEnum::Data::index(const QMetaObject *mobj) const
{
#if QT_VERSION >= QT_VERSION_CHECK(7, 0, 0)
#  warning "Consider changing Size to a power of 2"
#endif
    return (unsigned(d - mobj->d.data) - priv(mobj->d.data)->enumeratorData) / Size;
}
//  -----------------------------------------------------------------------

//  quint32 QMetaEnum::Data::name() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK9QMetaEnum4Data4nameEv(const QMetaEnum::Data *self) {
  return self->name();
}

//  quint32 QMetaEnum::Data::alias() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK9QMetaEnum4Data5aliasEv(const QMetaEnum::Data *self) {
  return self->alias();
}

//  quint32 QMetaEnum::Data::flags() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK9QMetaEnum4Data5flagsEv(const QMetaEnum::Data *self) {
  return self->flags();
}

//  qint32 QMetaEnum::Data::keyCount() const
extern "C" Q_DECL_EXPORT
qint32 ritual_ZNK9QMetaEnum4Data8keyCountEv(const QMetaEnum::Data *self) {
  return self->keyCount();
}

//  quint32 QMetaEnum::Data::data() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK9QMetaEnum4Data4dataEv(const QMetaEnum::Data *self) {
  return self->data();
}

//  int QMetaEnum::Data::index(const QMetaObject *mobj) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QMetaEnum4Data5indexEPK11QMetaObject(
    const QMetaEnum::Data *self,
    const QMetaObject *mobj) {
  return self->index(mobj);
}

//  QMetaEnum::Data::Data()
extern "C" Q_DECL_EXPORT
QMetaEnum::Data *ritual_ZN9QMetaEnum4DataC1Ev() {
  return new QMetaEnum::Data();
}

//  reads the data member const uint * QMetaEnum::Data::d
extern "C" Q_DECL_EXPORT
const uint *ritual_get_9QMetaEnum4Data1d(QMetaEnum::Data *self) {
  return self->d;
}

//  writes the data member const uint * QMetaEnum::Data::d
extern "C" Q_DECL_EXPORT
void ritual_set_9QMetaEnum4Data1d(QMetaEnum::Data *self, const uint *value) {
  self->d = value;
}
