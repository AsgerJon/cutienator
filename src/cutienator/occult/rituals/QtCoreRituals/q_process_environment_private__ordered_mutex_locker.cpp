//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qprocess_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(processenvironment)
#if QT_CONFIG(processenvironment)
#if !(defined(Q_OS_WIN))
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qprocess_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QProcessEnvironmentPrivate::OrderedMutexLocker::OrderedMutexLocker(const
//      QProcessEnvironmentPrivate *d1, const QProcessEnvironmentPrivate *d2)
extern "C" Q_DECL_EXPORT
QProcessEnvironmentPrivate::OrderedMutexLocker *ritual_ZN26QProcessEnvironmentPrivate18OrderedMutexLockerC1EPKS_S2_(
    const QProcessEnvironmentPrivate *d1,
    const QProcessEnvironmentPrivate *d2) {
  return new QProcessEnvironmentPrivate::OrderedMutexLocker(d1, d2);
}

#endif  // !(defined(Q_OS_WIN))
#endif  // QT_CONFIG(processenvironment)
#endif  // QT_CONFIG(processenvironment)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(processenvironment)
#if QT_CONFIG(processenvironment)
#if !(defined(Q_OS_WIN))

//  the QMetaType of QProcessEnvironmentPrivate::OrderedMutexLocker, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QProcessEnvironmentPrivate_OrderedMutexLocker() {
  return new QMetaType(QMetaType::fromType<QProcessEnvironmentPrivate::OrderedMutexLocker>());
}

#endif  // !(defined(Q_OS_WIN))
#endif  // QT_CONFIG(processenvironment)
#endif  // QT_CONFIG(processenvironment)
