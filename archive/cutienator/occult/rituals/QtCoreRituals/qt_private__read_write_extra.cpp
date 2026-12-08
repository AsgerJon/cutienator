//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qioring_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if (QT_CONFIG(liburing)) || (QT_CONFIG(windows_ioring))
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qioring_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QtPrivate::ReadWriteExtra::~ReadWriteExtra()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtPrivate14ReadWriteExtraD1Ev(
    QtPrivate::ReadWriteExtra *self) {
  delete self;
}

#endif  // (QT_CONFIG(liburing)) || (QT_CONFIG(windows_ioring))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(liburing)) || (QT_CONFIG(windows_ioring))

//  QtPrivate::ReadWriteExtra::ReadWriteExtra()
extern "C" Q_DECL_EXPORT
QtPrivate::ReadWriteExtra *ritual_ZN9QtPrivate14ReadWriteExtraC1Ev() {
  return new QtPrivate::ReadWriteExtra();
}

//  QtPrivate::ReadWriteExtra::ReadWriteExtra(const QtPrivate::ReadWriteExtra
//      &other)
extern "C" Q_DECL_EXPORT
QtPrivate::ReadWriteExtra *ritual_ZN9QtPrivate14ReadWriteExtraC1ERKS0_(
    const QtPrivate::ReadWriteExtra *other) {
  return new QtPrivate::ReadWriteExtra(*other);
}

//  reads the data member qint64 QtPrivate::ReadWriteExtra::totalProcessed
extern "C" Q_DECL_EXPORT
qint64 ritual_get_9QtPrivate14ReadWriteExtra14totalProcessed(
    QtPrivate::ReadWriteExtra *self) {
  return self->totalProcessed;
}

//  writes the data member qint64 QtPrivate::ReadWriteExtra::totalProcessed
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate14ReadWriteExtra14totalProcessed(
    QtPrivate::ReadWriteExtra *self,
    qint64 value) {
  self->totalProcessed = value;
}

//  reads the data member qsizetype QtPrivate::ReadWriteExtra::spanIndex
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_9QtPrivate14ReadWriteExtra9spanIndex(
    QtPrivate::ReadWriteExtra *self) {
  return self->spanIndex;
}

//  writes the data member qsizetype QtPrivate::ReadWriteExtra::spanIndex
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate14ReadWriteExtra9spanIndex(
    QtPrivate::ReadWriteExtra *self,
    qsizetype value) {
  self->spanIndex = value;
}

//  reads the data member qsizetype QtPrivate::ReadWriteExtra::spanOffset
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_9QtPrivate14ReadWriteExtra10spanOffset(
    QtPrivate::ReadWriteExtra *self) {
  return self->spanOffset;
}

//  writes the data member qsizetype QtPrivate::ReadWriteExtra::spanOffset
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate14ReadWriteExtra10spanOffset(
    QtPrivate::ReadWriteExtra *self,
    qsizetype value) {
  self->spanOffset = value;
}

//  reads the data member qsizetype QtPrivate::ReadWriteExtra::numSpans
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_9QtPrivate14ReadWriteExtra8numSpans(
    QtPrivate::ReadWriteExtra *self) {
  return self->numSpans;
}

//  writes the data member qsizetype QtPrivate::ReadWriteExtra::numSpans
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate14ReadWriteExtra8numSpans(
    QtPrivate::ReadWriteExtra *self,
    qsizetype value) {
  self->numSpans = value;
}

#endif  // (QT_CONFIG(liburing)) || (QT_CONFIG(windows_ioring))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(liburing)) || (QT_CONFIG(windows_ioring))

//  the QMetaType of QtPrivate::ReadWriteExtra, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtPrivate_ReadWriteExtra() {
  return new QMetaType(QMetaType::fromType<QtPrivate::ReadWriteExtra>());
}

#endif  // (QT_CONFIG(liburing)) || (QT_CONFIG(windows_ioring))
