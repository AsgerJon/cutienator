//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qtimezone.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCore/qtimezone.h>
#include <QtCore/QTimeZone>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qtimezone.h>
#if QT_CONFIG(timezone)
#endif
#include <QtCore/qdatastream.h>
#include <QtCore/qdatetime.h>
#include <QtCore/qdebug.h>
#include <algorithm>
#include <functional>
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

//  from src/corelib/time/qtimezone.cpp, line 387, as _ZN9QTimeZone4DataC1Ev
inline QTimeZone::Data::Data() noexcept : d(nullptr)
{
    // Assumed by the conversion between spec and mode:
    static_assert(int(Qt::TimeZone) == 3);
}
//  -----------------------------------------------------------------------

//  QTimeZone::Data::Data()
extern "C" Q_DECL_EXPORT
QTimeZone::Data *ritual_ZN9QTimeZone4DataC1Ev() {
  return new QTimeZone::Data();
}

//  QTimeZone::Data::Data(ShortData sd)
extern "C" Q_DECL_EXPORT
QTimeZone::Data *ritual_ZN9QTimeZone4DataC1ENS_9ShortDataE(
    const QTimeZone::ShortData *sd) {
  return new QTimeZone::Data(*sd);
}

//  QTimeZone::Data::Data(Data &&other)
extern "C" Q_DECL_EXPORT
QTimeZone::Data *ritual_ZN9QTimeZone4DataC1EOS0_(QTimeZone::Data *other) {
  return new QTimeZone::Data(std::move(*other));
}

//  Data &QTimeZone::Data::operator=(Data &&other)
extern "C" Q_DECL_EXPORT
QTimeZone::Data *ritual_ZN9QTimeZone4DataaSEOS0_(
    QTimeZone::Data *self,
    QTimeZone::Data *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QTimeZone::Data::swap(Data &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTimeZone4Data4swapERS0_(
    QTimeZone::Data *self,
    QTimeZone::Data *other) {
  self->swap(*other);
}

//  bool QTimeZone::Data::isShort() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QTimeZone4Data7isShortEv(const QTimeZone::Data *self) {
  return self->isShort();
}

//  const QTimeZonePrivate *QTimeZone::Data::operator->() const
extern "C" Q_DECL_EXPORT
const QTimeZonePrivate *ritual_ZNK9QTimeZone4DataptEv(
    const QTimeZone::Data *self) {
  return self->operator->();
}

//  QTimeZonePrivate *QTimeZone::Data::operator->()
extern "C" Q_DECL_EXPORT
QTimeZonePrivate *ritual_ZN9QTimeZone4DataptEv(QTimeZone::Data *self) {
  return self->operator->();
}

//  reads the data member QTimeZonePrivate * QTimeZone::Data::d
extern "C" Q_DECL_EXPORT
QTimeZonePrivate *ritual_get_9QTimeZone4Data1d(QTimeZone::Data *self) {
  return self->d;
}

//  writes the data member QTimeZonePrivate * QTimeZone::Data::d
extern "C" Q_DECL_EXPORT
void ritual_set_9QTimeZone4Data1d(
    QTimeZone::Data *self,
    QTimeZonePrivate *value) {
  self->d = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member ShortData QTimeZone::Data::s
extern "C" Q_DECL_EXPORT
QTimeZone::ShortData *ritual_get_9QTimeZone4Data1s(QTimeZone::Data *self) {
  return &self->s;
}

//  writes the data member ShortData QTimeZone::Data::s
extern "C" Q_DECL_EXPORT
void ritual_set_9QTimeZone4Data1s(
    QTimeZone::Data *self,
    const QTimeZone::ShortData *value) {
  self->s = *value;
}
