//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qreadwritelock_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(thread)
#if QT_CONFIG(thread)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qreadwritelock_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QReadWriteLockPrivate::Reader::~Reader()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QReadWriteLockPrivate6ReaderD1Ev(
    QReadWriteLockPrivate::Reader *self) {
  delete self;
}

#endif  // QT_CONFIG(thread)
#endif  // QT_CONFIG(thread)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(thread)
#if QT_CONFIG(thread)

//  QReadWriteLockPrivate::Reader::Reader()
extern "C" Q_DECL_EXPORT
QReadWriteLockPrivate::Reader *ritual_ZN21QReadWriteLockPrivate6ReaderC1Ev() {
  return new QReadWriteLockPrivate::Reader();
}

//  QReadWriteLockPrivate::Reader::Reader(const QReadWriteLockPrivate::Reader
//      &other)
extern "C" Q_DECL_EXPORT
QReadWriteLockPrivate::Reader *ritual_ZN21QReadWriteLockPrivate6ReaderC1ERKS0_(
    const QReadWriteLockPrivate::Reader *other) {
  return new QReadWriteLockPrivate::Reader(*other);
}

//  reads the data member Qt::HANDLE QReadWriteLockPrivate::Reader::handle
extern "C" Q_DECL_EXPORT
Qt::HANDLE ritual_get_21QReadWriteLockPrivate6Reader6handle(
    QReadWriteLockPrivate::Reader *self) {
  return self->handle;
}

//  writes the data member Qt::HANDLE QReadWriteLockPrivate::Reader::handle
extern "C" Q_DECL_EXPORT
void ritual_set_21QReadWriteLockPrivate6Reader6handle(
    QReadWriteLockPrivate::Reader *self,
    Qt::HANDLE value) {
  self->handle = value;
}

//  reads the data member int QReadWriteLockPrivate::Reader::recursionLevel
extern "C" Q_DECL_EXPORT
int ritual_get_21QReadWriteLockPrivate6Reader14recursionLevel(
    QReadWriteLockPrivate::Reader *self) {
  return self->recursionLevel;
}

//  writes the data member int QReadWriteLockPrivate::Reader::recursionLevel
extern "C" Q_DECL_EXPORT
void ritual_set_21QReadWriteLockPrivate6Reader14recursionLevel(
    QReadWriteLockPrivate::Reader *self,
    int value) {
  self->recursionLevel = value;
}

#endif  // QT_CONFIG(thread)
#endif  // QT_CONFIG(thread)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(thread)
#if QT_CONFIG(thread)

//  the QMetaType of QReadWriteLockPrivate::Reader, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QReadWriteLockPrivate_Reader() {
  return new QMetaType(QMetaType::fromType<QReadWriteLockPrivate::Reader>());
}

#endif  // QT_CONFIG(thread)
#endif  // QT_CONFIG(thread)
