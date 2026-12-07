//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore5Compat/6.12.0/QtCore5Compat/private/qbinaryjson_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore5Compat/QtCore5Compat>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore5Compat/private/qbinaryjson_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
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

//  from ../qt5compat/src/core5/serialization/qbinaryjson.cpp, line 461, as _ZNK18QBinaryJsonPrivate5Array13isValidHelperEjR15QVarLengthArrayINS_12IsValidFrameELx16EE
namespace QBinaryJsonPrivate {
inline bool Array::isValidHelper(uint maxSize, IsValidStack &stack) const
{
    if (!isAlignedOffset(tableOffset))
        return false;

    if (size > maxSize || tableOffset + length() * sizeof(offset) > size)
        return false;

    const offset *values = table();
    for (uint i = 0; i < length(); ++i) {
        if (!reinterpret_cast<const Value *>(values + i)->isValidHelper(this, stack))
            return false;
    }
    return true;
}
}  // namespace QBinaryJsonPrivate
//  -----------------------------------------------------------------------

//  const Value *QBinaryJsonPrivate::Array::at(uint i) const
extern "C" Q_DECL_EXPORT
const QBinaryJsonPrivate::Value *ritual_ZNK18QBinaryJsonPrivate5Array2atEj(
    const QBinaryJsonPrivate::Array *self,
    uint i) {
  return self->at(i);
}

//  Value *QBinaryJsonPrivate::Array::at(uint i)
extern "C" Q_DECL_EXPORT
QBinaryJsonPrivate::Value *ritual_ZN18QBinaryJsonPrivate5Array2atEj(
    QBinaryJsonPrivate::Array *self,
    uint i) {
  return self->at(i);
}

//  QBinaryJsonPrivate::Array::~Array()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QBinaryJsonPrivate5ArrayD1Ev(
    QBinaryJsonPrivate::Array *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QBinaryJsonPrivate::Array::Array()
extern "C" Q_DECL_EXPORT
QBinaryJsonPrivate::Array *ritual_ZN18QBinaryJsonPrivate5ArrayC1Ev() {
  return new QBinaryJsonPrivate::Array();
}

//  QBinaryJsonPrivate::Array::Array(const QBinaryJsonPrivate::Array &other)
extern "C" Q_DECL_EXPORT
QBinaryJsonPrivate::Array *ritual_ZN18QBinaryJsonPrivate5ArrayC1ERKS0_(
    const QBinaryJsonPrivate::Array *other) {
  return new QBinaryJsonPrivate::Array(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  bool QBinaryJsonPrivate::Array::isValidHelper(uint maxSize, IsValidStack
//      &stack) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QBinaryJsonPrivate5Array13isValidHelperEjR15QVarLengthArrayINS_12IsValidFrameELx16EE(
    const QBinaryJsonPrivate::Array *self,
    uint maxSize,
    QBinaryJsonPrivate::IsValidStack *stack) {
  return self->isValidHelper(maxSize, *stack);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QBinaryJsonPrivate::Array, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QBinaryJsonPrivate_Array() {
  return new QMetaType(QMetaType::fromType<QBinaryJsonPrivate::Array>());
}
