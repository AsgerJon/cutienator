//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore5Compat/6.12.0/QtCore5Compat/private/qbinaryjson_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore5Compat/QtCore5Compat>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore5Compat/private/qbinaryjson_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstringview.h>
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore5Compat/private/qbinaryjson_p.h>
#include <QtCore/qjsonobject.h>
#include <QtCore/qjsonarray.h>
#include <QtCore/qscopeguard.h>
#include <QtCore/qvarlengtharray.h>
#include <QtCore5Compat/private/qbinaryjsonarray_p.h>
#include <QtCore5Compat/private/qbinaryjsonobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt5compat/src/core5/serialization/qbinaryjson.cpp, line 527, as local:qbinaryjson.cpp:isValidValueOffset
namespace QBinaryJsonPrivate {
inline bool isValidValueOffset(uint offset, uint tableOffset)
{
    return offset >= sizeof(Base)
        && isAlignedOffset(offset)
        && offset + sizeof(uint) <= tableOffset;
}
}  // namespace QBinaryJsonPrivate

//  from ../qt5compat/src/core5/serialization/qbinaryjson.cpp, line 413, as _ZNK18QBinaryJsonPrivate6Object7indexOfE11QStringViewPb
namespace QBinaryJsonPrivate {
inline uint Object::indexOf(QStringView key, bool *exists) const
{
    uint min = 0;
    uint n = length();
    while (n > 0) {
        uint half = n >> 1;
        uint middle = min + half;
        if (*entryAt(middle) >= key) {
            n = half;
        } else {
            min = middle + 1;
            n -= half + 1;
        }
    }
    if (min < length() && *entryAt(min) == key) {
        *exists = true;
        return min;
    }
    *exists = false;
    return min;
}
}  // namespace QBinaryJsonPrivate

//  from ../qt5compat/src/core5/serialization/qbinaryjson.cpp, line 534, as _ZNK18QBinaryJsonPrivate5Value13isValidHelperEPKNS_4BaseER15QVarLengthArrayINS_12IsValidFrameELx16EE
namespace QBinaryJsonPrivate {
inline bool Value::isValidHelper(const Base *b, IsValidStack &stack) const
{
    switch (type()) {
    case QJsonValue::Null:
    case QJsonValue::Bool:
        return true;
    case QJsonValue::Double:
        return isLatinOrIntValue() || isValidValueOffset(value(), b->tableOffset);
    case QJsonValue::String:
        if (!isValidValueOffset(value(), b->tableOffset))
            return false;
        if (isLatinOrIntValue())
            return asLatin1String(b).isValid(b->tableOffset - value());
        return asString(b).isValid(b->tableOffset - value());
    case QJsonValue::Array:
    case QJsonValue::Object:
        // do not recurse, instead only check the offset and push the nested
        // object check on the stack
        if (isValidValueOffset(value(), b->tableOffset)) {
            stack.push_back(IsValidFrame(base(b), b->tableOffset - value()));
            return true;
        } else {
            return false;
        }
    default:
        return false;
    }
}
}  // namespace QBinaryJsonPrivate

//  from ../qt5compat/src/core5/serialization/qbinaryjson.cpp, line 435, as _ZNK18QBinaryJsonPrivate6Object13isValidHelperEjR15QVarLengthArrayINS_12IsValidFrameELx16EE
namespace QBinaryJsonPrivate {
inline bool Object::isValidHelper(uint maxSize, IsValidStack &stack) const
{
    if (!isAlignedOffset(tableOffset))
        return false;

    if (size > maxSize || tableOffset + length() * sizeof(offset) > size)
        return false;

    QString lastKey;
    for (uint i = 0; i < length(); ++i) {
        const uint entryOffset = table()[i];
        if (!isAlignedOffset(entryOffset) || entryOffset + sizeof(Entry) >= tableOffset)
            return false;
        const Entry *e = entryAt(i);
        if (!e->isValid(tableOffset - entryOffset))
            return false;
        const QString key = e->key();
        if (key < lastKey)
            return false;
        if (!e->value.isValidHelper(this, stack))
            return false;
        lastKey = key;
    }
    return true;
}
}  // namespace QBinaryJsonPrivate
//  -----------------------------------------------------------------------

//  const Entry *QBinaryJsonPrivate::Object::entryAt(uint i) const
extern "C" Q_DECL_EXPORT
const QBinaryJsonPrivate::Entry *ritual_ZNK18QBinaryJsonPrivate6Object7entryAtEj(
    const QBinaryJsonPrivate::Object *self,
    uint i) {
  return self->entryAt(i);
}

//  Entry *QBinaryJsonPrivate::Object::entryAt(uint i)
extern "C" Q_DECL_EXPORT
QBinaryJsonPrivate::Entry *ritual_ZN18QBinaryJsonPrivate6Object7entryAtEj(
    QBinaryJsonPrivate::Object *self,
    uint i) {
  return self->entryAt(i);
}

//  uint QBinaryJsonPrivate::Object::indexOf(QStringView key, bool *exists)
//      const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK18QBinaryJsonPrivate6Object7indexOfE11QStringViewPb(
    const QBinaryJsonPrivate::Object *self,
    const QString *key,
    bool *exists) {
  return self->indexOf(QStringView(*key), exists);
}

//  QBinaryJsonPrivate::Object::~Object()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QBinaryJsonPrivate6ObjectD1Ev(
    QBinaryJsonPrivate::Object *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QBinaryJsonPrivate::Object::Object()
extern "C" Q_DECL_EXPORT
QBinaryJsonPrivate::Object *ritual_ZN18QBinaryJsonPrivate6ObjectC1Ev() {
  return new QBinaryJsonPrivate::Object();
}

//  QBinaryJsonPrivate::Object::Object(const QBinaryJsonPrivate::Object
//      &other)
extern "C" Q_DECL_EXPORT
QBinaryJsonPrivate::Object *ritual_ZN18QBinaryJsonPrivate6ObjectC1ERKS0_(
    const QBinaryJsonPrivate::Object *other) {
  return new QBinaryJsonPrivate::Object(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  bool QBinaryJsonPrivate::Object::isValidHelper(uint maxSize, IsValidStack
//      &stack) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QBinaryJsonPrivate6Object13isValidHelperEjR15QVarLengthArrayINS_12IsValidFrameELx16EE(
    const QBinaryJsonPrivate::Object *self,
    uint maxSize,
    QBinaryJsonPrivate::IsValidStack *stack) {
  return self->isValidHelper(maxSize, *stack);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QBinaryJsonPrivate::Object, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QBinaryJsonPrivate_Object() {
  return new QMetaType(QMetaType::fromType<QBinaryJsonPrivate::Object>());
}
