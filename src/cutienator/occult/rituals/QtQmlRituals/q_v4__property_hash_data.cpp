//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4internalclass_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4internalclass_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4internalclass_p.h>
#include <QtQml/private/qv4string_p.h>
#include <QtQml/private/qv4engine_p.h>
#include <QtQml/private/qv4identifierhash_p.h>
#include <QtQml/private/qv4object_p.h>
#include <QtQml/private/qv4value_p.h>
#include <QtQml/private/qv4mm_p.h>
#include <QtQml/private/qprimefornumbits_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/qml/jsruntime/qv4internalclass.cpp, line 18, as _ZN3QV416PropertyHashDataC1Ei
namespace QV4 {
inline PropertyHashData::PropertyHashData(int numBits)
    : refCount(1)
    , size(0)
    , numBits(numBits)
{
    alloc = qPrimeForNumBits(numBits);
    entries = (PropertyHash::Entry *)malloc(alloc*sizeof(PropertyHash::Entry));
    memset(entries, 0, alloc*sizeof(PropertyHash::Entry));
}
}  // namespace QV4
//  -----------------------------------------------------------------------

//  QV4::PropertyHashData::PropertyHashData(int numBits)
extern "C" Q_DECL_EXPORT
QV4::PropertyHashData *ritual_ZN3QV416PropertyHashDataC1Ei(int numBits) {
  return new QV4::PropertyHashData(numBits);
}

//  QV4::PropertyHashData::~PropertyHashData()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV416PropertyHashDataD1Ev(QV4::PropertyHashData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::PropertyHashData::PropertyHashData(const QV4::PropertyHashData
//      &other)
extern "C" Q_DECL_EXPORT
QV4::PropertyHashData *ritual_ZN3QV416PropertyHashDataC1ERKS0_(
    const QV4::PropertyHashData *other) {
  return new QV4::PropertyHashData(*other);
}

//  reads the data member int QV4::PropertyHashData::refCount
extern "C" Q_DECL_EXPORT
int ritual_get_3QV416PropertyHashData8refCount(QV4::PropertyHashData *self) {
  return self->refCount;
}

//  writes the data member int QV4::PropertyHashData::refCount
extern "C" Q_DECL_EXPORT
void ritual_set_3QV416PropertyHashData8refCount(
    QV4::PropertyHashData *self,
    int value) {
  self->refCount = value;
}

//  reads the data member int QV4::PropertyHashData::alloc
extern "C" Q_DECL_EXPORT
int ritual_get_3QV416PropertyHashData5alloc(QV4::PropertyHashData *self) {
  return self->alloc;
}

//  writes the data member int QV4::PropertyHashData::alloc
extern "C" Q_DECL_EXPORT
void ritual_set_3QV416PropertyHashData5alloc(
    QV4::PropertyHashData *self,
    int value) {
  self->alloc = value;
}

//  reads the data member int QV4::PropertyHashData::size
extern "C" Q_DECL_EXPORT
int ritual_get_3QV416PropertyHashData4size(QV4::PropertyHashData *self) {
  return self->size;
}

//  writes the data member int QV4::PropertyHashData::size
extern "C" Q_DECL_EXPORT
void ritual_set_3QV416PropertyHashData4size(
    QV4::PropertyHashData *self,
    int value) {
  self->size = value;
}

//  reads the data member int QV4::PropertyHashData::numBits
extern "C" Q_DECL_EXPORT
int ritual_get_3QV416PropertyHashData7numBits(QV4::PropertyHashData *self) {
  return self->numBits;
}

//  writes the data member int QV4::PropertyHashData::numBits
extern "C" Q_DECL_EXPORT
void ritual_set_3QV416PropertyHashData7numBits(
    QV4::PropertyHashData *self,
    int value) {
  self->numBits = value;
}

//  reads the data member PropertyHash::Entry *
//      QV4::PropertyHashData::entries
extern "C" Q_DECL_EXPORT
QV4::PropertyHash::Entry *ritual_get_3QV416PropertyHashData7entries(
    QV4::PropertyHashData *self) {
  return self->entries;
}

//  writes the data member PropertyHash::Entry *
//      QV4::PropertyHashData::entries
extern "C" Q_DECL_EXPORT
void ritual_set_3QV416PropertyHashData7entries(
    QV4::PropertyHashData *self,
    QV4::PropertyHash::Entry *value) {
  self->entries = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::PropertyHashData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_PropertyHashData() {
  return new QMetaType(QMetaType::fromType<QV4::PropertyHashData>());
}
