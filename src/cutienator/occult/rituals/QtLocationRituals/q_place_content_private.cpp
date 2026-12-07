//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qplacecontent_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qplacecontent_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/qplacecontent.h>
#include <QtLocation/private/qplacecontent_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtlocation/src/location/places/qplacecontent.cpp, line 20, as _ZNK20QPlaceContentPrivate7compareEPKS_
inline bool QPlaceContentPrivate::compare(const QPlaceContentPrivate *other) const
{
    return data == other->data;
}
//  -----------------------------------------------------------------------

//  QPlaceContentPrivate::QPlaceContentPrivate(QPlaceContent::Type type)
extern "C" Q_DECL_EXPORT
QPlaceContentPrivate *ritual_ZN20QPlaceContentPrivateC1EN13QPlaceContent4TypeE(
    QPlaceContent::Type type) {
  return new QPlaceContentPrivate(type);
}

//  bool QPlaceContentPrivate::compare(const QPlaceContentPrivate *other)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QPlaceContentPrivate7compareEPKS_(
    const QPlaceContentPrivate *self,
    const QPlaceContentPrivate *other) {
  return self->compare(other);
}

//  QPlaceContent::Type QPlaceContentPrivate::type() const
extern "C" Q_DECL_EXPORT
QPlaceContent::Type ritual_ZNK20QPlaceContentPrivate4typeEv(
    const QPlaceContentPrivate *self) {
  return self->type();
}

//  QPlaceContentPrivate::~QPlaceContentPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QPlaceContentPrivateD1Ev(QPlaceContentPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QPlaceContentPrivate::QPlaceContentPrivate(const QPlaceContentPrivate
//      &other)
extern "C" Q_DECL_EXPORT
QPlaceContentPrivate *ritual_ZN20QPlaceContentPrivateC1ERKS_(
    const QPlaceContentPrivate *other) {
  return new QPlaceContentPrivate(*other);
}

//  reads the data member const QPlaceContent::Type
//      QPlaceContentPrivate::m_type
extern "C" Q_DECL_EXPORT
QPlaceContent::Type ritual_get_20QPlaceContentPrivate6m_type(
    QPlaceContentPrivate *self) {
  return self->m_type;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qvariant.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member QMap<QPlaceContent::DataTag, QVariant>
//      QPlaceContentPrivate::data
extern "C" Q_DECL_EXPORT
QMap<QPlaceContent::DataTag, QVariant> *ritual_get_20QPlaceContentPrivate4data(
    QPlaceContentPrivate *self) {
  return &self->data;
}

//  writes the data member QMap<QPlaceContent::DataTag, QVariant>
//      QPlaceContentPrivate::data
extern "C" Q_DECL_EXPORT
void ritual_set_20QPlaceContentPrivate4data(
    QPlaceContentPrivate *self,
    const QMap<QPlaceContent::DataTag, QVariant> *value) {
  self->data = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPlaceContentPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPlaceContentPrivate() {
  return new QMetaType(QMetaType::fromType<QPlaceContentPrivate>());
}
