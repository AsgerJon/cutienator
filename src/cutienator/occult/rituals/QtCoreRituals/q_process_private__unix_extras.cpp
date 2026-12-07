//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qprocess_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(processenvironment)
#if QT_CONFIG(processenvironment)
#if QT_CONFIG(process)
#if !(defined(Q_OS_WIN))
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qprocess_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QProcessPrivate::UnixExtras::~UnixExtras()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QProcessPrivate10UnixExtrasD1Ev(
    QProcessPrivate::UnixExtras *self) {
  delete self;
}

#endif  // !(defined(Q_OS_WIN))
#endif  // QT_CONFIG(process)
#endif  // QT_CONFIG(processenvironment)
#endif  // QT_CONFIG(processenvironment)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(processenvironment)
#if QT_CONFIG(processenvironment)
#if QT_CONFIG(process)
#if !(defined(Q_OS_WIN))
#include <QtCore/qprocess.h>

//  QProcessPrivate::UnixExtras::UnixExtras()
extern "C" Q_DECL_EXPORT
QProcessPrivate::UnixExtras *ritual_ZN15QProcessPrivate10UnixExtrasC1Ev() {
  return new QProcessPrivate::UnixExtras();
}

//  QProcessPrivate::UnixExtras::UnixExtras(const QProcessPrivate::UnixExtras
//      &other)
extern "C" Q_DECL_EXPORT
QProcessPrivate::UnixExtras *ritual_ZN15QProcessPrivate10UnixExtrasC1ERKS0_(
    const QProcessPrivate::UnixExtras *other) {
  return new QProcessPrivate::UnixExtras(*other);
}

//  reads the data member QProcess::UnixProcessParameters
//      QProcessPrivate::UnixExtras::processParameters
extern "C" Q_DECL_EXPORT
QProcess::UnixProcessParameters *ritual_get_15QProcessPrivate10UnixExtras17processParameters(
    QProcessPrivate::UnixExtras *self) {
  return &self->processParameters;
}

//  writes the data member QProcess::UnixProcessParameters
//      QProcessPrivate::UnixExtras::processParameters
extern "C" Q_DECL_EXPORT
void ritual_set_15QProcessPrivate10UnixExtras17processParameters(
    QProcessPrivate::UnixExtras *self,
    const QProcess::UnixProcessParameters *value) {
  self->processParameters = *value;
}

#endif  // !(defined(Q_OS_WIN))
#endif  // QT_CONFIG(process)
#endif  // QT_CONFIG(processenvironment)
#endif  // QT_CONFIG(processenvironment)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(processenvironment)
#if QT_CONFIG(processenvironment)
#if QT_CONFIG(process)
#if !(defined(Q_OS_WIN))

//  the QMetaType of QProcessPrivate::UnixExtras, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QProcessPrivate_UnixExtras() {
  return new QMetaType(QMetaType::fromType<QProcessPrivate::UnixExtras>());
}

#endif  // !(defined(Q_OS_WIN))
#endif  // QT_CONFIG(process)
#endif  // QT_CONFIG(processenvironment)
#endif  // QT_CONFIG(processenvironment)
