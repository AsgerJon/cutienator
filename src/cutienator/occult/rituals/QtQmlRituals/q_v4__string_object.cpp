//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4stringobject_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4stringobject_p.h>
#include <QtQml/private/qv4propertykey_p.h>
#include <QtQml/private/qv4global_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4stringobject_p.h>
#include <QtQml/private/qv4regexpobject_p.h>
#include <QtQml/private/qv4mm_p.h>
#include <QtQml/private/qv4scopedvalue_p.h>
#include <QtQml/private/qv4symbol_p.h>
#include <QtQml/private/qv4alloca_p.h>
#include <QtQml/private/qv4jscall_p.h>
#include <QtQml/private/qv4stringiterator_p.h>
#include <QtCore/QDateTime>
#include <QtCore/QDebug>
#include <QtCore/QStringList>
#include <QtQml/private/qv4runtime_p.h>
#include <cassert>
#ifndef Q_OS_WIN
#  include <time.h>
#  ifndef Q_OS_VXWORKS
#    include <sys/time.h>
#  else
#    include "qplatformdefs.h"
#  endif
#else
#  include <QtCore/qt_windows.h>
#endif
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::Literals::StringLiterals;

//  from ../qtdeclarative/src/qml/jsruntime/qv4stringobject.cpp, line 53, as _ZNK3QV44Heap12StringObject8getIndexEj
namespace QV4 {
using namespace Qt::Literals::StringLiterals;
inline Heap::String *Heap::StringObject::getIndex(uint index) const
{
    QString str = string->toQString();
    if (index >= (uint)str.size())
        return nullptr;
    return internalClass->engine->newString(str.mid(index, 1));
}
}  // namespace QV4

//  from ../qtdeclarative/src/qml/jsruntime/qv4stringobject.cpp, line 61, as _ZNK3QV44Heap12StringObject6lengthEv
namespace QV4 {
using namespace Qt::Literals::StringLiterals;
inline uint Heap::StringObject::length() const
{
    return string->length();
}
}  // namespace QV4

//  from ../qtdeclarative/src/qml/jsruntime/qv4stringobject.cpp, line 116, as _ZN3QV412StringObject21virtualGetOwnPropertyEPKNS_7ManagedENS_11PropertyKeyEPNS_8PropertyE
namespace QV4 {
using namespace Qt::Literals::StringLiterals;
inline PropertyAttributes StringObject::virtualGetOwnProperty(const Managed *m, PropertyKey id, Property *p)
{
    PropertyAttributes attributes = Object::virtualGetOwnProperty(m, id, p);
    if (attributes != Attr_Invalid)
        return attributes;

    if (id.isArrayIndex()) {
        const uint index = id.asArrayIndex();
        const auto s = static_cast<const StringObject *>(m);
        if (index < uint(s->d()->string->toQString().size())) {
            if (p)
                p->value = s->getIndex(index);
            return Attr_NotConfigurable|Attr_NotWritable;
        }
    }
    return Object::virtualGetOwnProperty(m, id, p);
}
}  // namespace QV4

//  from ../qtdeclarative/src/qml/jsruntime/qv4stringobject.cpp, line 66, as _ZN3QV412StringObject21virtualDeletePropertyEPNS_7ManagedENS_11PropertyKeyE
namespace QV4 {
using namespace Qt::Literals::StringLiterals;
inline bool StringObject::virtualDeleteProperty(Managed *m, PropertyKey id)
{
    Q_ASSERT(m->as<StringObject>());
    if (id.isArrayIndex()) {
        StringObject *o = static_cast<StringObject *>(m);
        uint index = id.asArrayIndex();
        if (index < static_cast<uint>(o->d()->string->toQString().size()))
            return false;
    }
    return Object::virtualDeleteProperty(m, id);
}
}  // namespace QV4
//  -----------------------------------------------------------------------

//  void QV4::StringObject::__dataTest()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV412StringObject10__dataTestEv(QV4::StringObject *self) {
  self->__dataTest();
}

//  QV4::Heap::StringObject *QV4::StringObject::d_unchecked() const
extern "C" Q_DECL_EXPORT
QV4::Heap::StringObject *ritual_ZNK3QV412StringObject11d_uncheckedEv(
    const QV4::StringObject *self) {
  return self->d_unchecked();
}

//  QV4::Heap::StringObject *QV4::StringObject::d() const
extern "C" Q_DECL_EXPORT
QV4::Heap::StringObject *ritual_ZNK3QV412StringObject1dEv(
    const QV4::StringObject *self) {
  return self->d();
}

//  Heap::InternalClass
//      *QV4::StringObject::defaultInternalClass(QV4::EngineBase *e)
extern "C" Q_DECL_EXPORT
QV4::Heap::InternalClass *ritual_ZN3QV412StringObject20defaultInternalClassEPNS_10EngineBaseE(
    QV4::EngineBase *e) {
  return QV4::StringObject::defaultInternalClass(e);
}

//  QV4::Object *QV4::StringObject::defaultPrototype(QV4::ExecutionEngine *e)
extern "C" Q_DECL_EXPORT
QV4::Object *ritual_ZN3QV412StringObject16defaultPrototypeEPNS_15ExecutionEngineE(
    QV4::ExecutionEngine *e) {
  return QV4::StringObject::defaultPrototype(e);
}

//  Heap::String *QV4::StringObject::getIndex(uint index) const
extern "C" Q_DECL_EXPORT
QV4::Heap::String *ritual_ZNK3QV412StringObject8getIndexEj(
    const QV4::StringObject *self,
    uint index) {
  return self->getIndex(index);
}

//  uint QV4::StringObject::length() const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK3QV412StringObject6lengthEv(const QV4::StringObject *self) {
  return self->length();
}

//  PropertyAttributes QV4::StringObject::virtualGetOwnProperty(const Managed
//      *m, PropertyKey id, Property *p)
extern "C" Q_DECL_EXPORT
QV4::PropertyAttributes *ritual_ZN3QV412StringObject21virtualGetOwnPropertyEPKNS_7ManagedENS_11PropertyKeyEPNS_8PropertyE(
    const QV4::Managed *m,
    const QV4::PropertyKey *id,
    QV4::Property *p) {
  return new QV4::PropertyAttributes(
      QV4::StringObject::virtualGetOwnProperty(
          m,
          *id,
          p));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  bool QV4::StringObject::virtualDeleteProperty(Managed *m, PropertyKey id)
extern "C" Q_DECL_EXPORT
bool ritual_ZN3QV412StringObject21virtualDeletePropertyEPNS_7ManagedENS_11PropertyKeyE(
    QV4::Managed *m,
    const QV4::PropertyKey *id) {
  return QV4::StringObject::virtualDeleteProperty(m, *id);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::StringObject, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_StringObject() {
  return new QMetaType(QMetaType::fromType<QV4::StringObject>());
}
