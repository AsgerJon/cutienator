//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qfsfileengine_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if !defined(QT_NO_FSFILEENGINE)
#if !(defined(Q_OS_WIN))
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qfsfileengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QFSFileEnginePrivate::StartAndLength::~StartAndLength()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QFSFileEnginePrivate14StartAndLengthD1Ev(
    QFSFileEnginePrivate::StartAndLength *self) {
  delete self;
}

#endif  // !(defined(Q_OS_WIN))
#endif  // !defined(QT_NO_FSFILEENGINE)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_FSFILEENGINE)
#if !(defined(Q_OS_WIN))

//  QFSFileEnginePrivate::StartAndLength::StartAndLength()
extern "C" Q_DECL_EXPORT
QFSFileEnginePrivate::StartAndLength *ritual_ZN20QFSFileEnginePrivate14StartAndLengthC1Ev() {
  return new QFSFileEnginePrivate::StartAndLength();
}

//  QFSFileEnginePrivate::StartAndLength::StartAndLength(const
//      QFSFileEnginePrivate::StartAndLength &other)
extern "C" Q_DECL_EXPORT
QFSFileEnginePrivate::StartAndLength *ritual_ZN20QFSFileEnginePrivate14StartAndLengthC1ERKS0_(
    const QFSFileEnginePrivate::StartAndLength *other) {
  return new QFSFileEnginePrivate::StartAndLength(*other);
}

//  reads the data member int QFSFileEnginePrivate::StartAndLength::start
extern "C" Q_DECL_EXPORT
int ritual_get_20QFSFileEnginePrivate14StartAndLength5start(
    QFSFileEnginePrivate::StartAndLength *self) {
  return self->start;
}

//  writes the data member int QFSFileEnginePrivate::StartAndLength::start
extern "C" Q_DECL_EXPORT
void ritual_set_20QFSFileEnginePrivate14StartAndLength5start(
    QFSFileEnginePrivate::StartAndLength *self,
    int value) {
  self->start = value;
}

//  reads the data member size_t QFSFileEnginePrivate::StartAndLength::length
extern "C" Q_DECL_EXPORT
size_t ritual_get_20QFSFileEnginePrivate14StartAndLength6length(
    QFSFileEnginePrivate::StartAndLength *self) {
  return self->length;
}

//  writes the data member size_t
//      QFSFileEnginePrivate::StartAndLength::length
extern "C" Q_DECL_EXPORT
void ritual_set_20QFSFileEnginePrivate14StartAndLength6length(
    QFSFileEnginePrivate::StartAndLength *self,
    size_t value) {
  self->length = value;
}

#endif  // !(defined(Q_OS_WIN))
#endif  // !defined(QT_NO_FSFILEENGINE)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_FSFILEENGINE)
#if !(defined(Q_OS_WIN))

//  the QMetaType of QFSFileEnginePrivate::StartAndLength, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFSFileEnginePrivate_StartAndLength() {
  return new QMetaType(QMetaType::fromType<QFSFileEnginePrivate::StartAndLength>());
}

#endif  // !(defined(Q_OS_WIN))
#endif  // !defined(QT_NO_FSFILEENGINE)
