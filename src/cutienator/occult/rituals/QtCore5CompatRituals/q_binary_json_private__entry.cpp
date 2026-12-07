//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore5Compat/6.12.0/QtCore5Compat/private/qbinaryjson_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore5Compat/QtCore5Compat>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore5Compat/private/qbinaryjson_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qstringview.h>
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

//  from ../qt5compat/src/core5/serialization/qbinaryjson.cpp, line 477, as _ZNK18QBinaryJsonPrivate5Value11usedStorageEPKNS_4BaseE
namespace QBinaryJsonPrivate {
inline uint Value::usedStorage(const Base *b) const
{
    uint s = 0;
    switch (type()) {
    case QJsonValue::Double:
        if (!isLatinOrIntValue())
            s = sizeof(double);
        break;
    case QJsonValue::String: {
        const char *d = data(b);
        s = isLatinOrIntValue()
                ? (sizeof(ushort)
                   + qFromLittleEndian(*reinterpret_cast<const ushort *>(d)))
                : (sizeof(int)
                   + sizeof(ushort) * qFromLittleEndian(*reinterpret_cast<const int *>(d)));
        break;
    }
    case QJsonValue::Array:
    case QJsonValue::Object:
        s = base(b)->size;
        break;
    case QJsonValue::Null:
    case QJsonValue::Bool:
    default:
        break;
    }
    return alignedSize(s);
}
}  // namespace QBinaryJsonPrivate
//  -----------------------------------------------------------------------

//  uint QBinaryJsonPrivate::Entry::size() const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK18QBinaryJsonPrivate5Entry4sizeEv(
    const QBinaryJsonPrivate::Entry *self) {
  return self->size();
}

//  uint QBinaryJsonPrivate::Entry::usedStorage(Base *b) const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK18QBinaryJsonPrivate5Entry11usedStorageEPNS_4BaseE(
    const QBinaryJsonPrivate::Entry *self,
    QBinaryJsonPrivate::Base *b) {
  return self->usedStorage(b);
}

//  String QBinaryJsonPrivate::Entry::shallowKey() const
extern "C" Q_DECL_EXPORT
QBinaryJsonPrivate::String *ritual_ZNK18QBinaryJsonPrivate5Entry10shallowKeyEv(
    const QBinaryJsonPrivate::Entry *self) {
  return new QBinaryJsonPrivate::String(self->shallowKey());
}

//  Latin1String QBinaryJsonPrivate::Entry::shallowLatin1Key() const
extern "C" Q_DECL_EXPORT
QBinaryJsonPrivate::Latin1String *ritual_ZNK18QBinaryJsonPrivate5Entry16shallowLatin1KeyEv(
    const QBinaryJsonPrivate::Entry *self) {
  return new QBinaryJsonPrivate::Latin1String(self->shallowLatin1Key());
}

//  QString QBinaryJsonPrivate::Entry::key() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18QBinaryJsonPrivate5Entry3keyEv(
    const QBinaryJsonPrivate::Entry *self) {
  return new QString(self->key());
}

//  bool QBinaryJsonPrivate::Entry::isValid(uint maxSize) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QBinaryJsonPrivate5Entry7isValidEj(
    const QBinaryJsonPrivate::Entry *self,
    uint maxSize) {
  return self->isValid(maxSize);
}

//  bool QBinaryJsonPrivate::Entry::operator==(QStringView key) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QBinaryJsonPrivate5EntryeqE11QStringView(
    const QBinaryJsonPrivate::Entry *self,
    const QString *key) {
  return self->operator==(QStringView(*key));
}

//  bool QBinaryJsonPrivate::Entry::operator>=(QStringView key) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QBinaryJsonPrivate5EntrygeE11QStringView(
    const QBinaryJsonPrivate::Entry *self,
    const QString *key) {
  return self->operator>=(QStringView(*key));
}

//  QBinaryJsonPrivate::Entry::~Entry()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QBinaryJsonPrivate5EntryD1Ev(
    QBinaryJsonPrivate::Entry *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QBinaryJsonPrivate::Entry::Entry()
extern "C" Q_DECL_EXPORT
QBinaryJsonPrivate::Entry *ritual_ZN18QBinaryJsonPrivate5EntryC1Ev() {
  return new QBinaryJsonPrivate::Entry();
}

//  QBinaryJsonPrivate::Entry::Entry(const QBinaryJsonPrivate::Entry &other)
extern "C" Q_DECL_EXPORT
QBinaryJsonPrivate::Entry *ritual_ZN18QBinaryJsonPrivate5EntryC1ERKS0_(
    const QBinaryJsonPrivate::Entry *other) {
  return new QBinaryJsonPrivate::Entry(*other);
}

//  reads the data member Value QBinaryJsonPrivate::Entry::value
extern "C" Q_DECL_EXPORT
QBinaryJsonPrivate::Value *ritual_get_18QBinaryJsonPrivate5Entry5value(
    QBinaryJsonPrivate::Entry *self) {
  return &self->value;
}

//  writes the data member Value QBinaryJsonPrivate::Entry::value
extern "C" Q_DECL_EXPORT
void ritual_set_18QBinaryJsonPrivate5Entry5value(
    QBinaryJsonPrivate::Entry *self,
    const QBinaryJsonPrivate::Value *value) {
  self->value = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QBinaryJsonPrivate::Entry, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QBinaryJsonPrivate_Entry() {
  return new QMetaType(QMetaType::fromType<QBinaryJsonPrivate::Entry>());
}
