//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qstorageinfo_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if (!(defined(Q_OS_WIN))) && (!(defined(Q_OS_DARWIN))) && (defined(Q_OS_LINUX))
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qstorageinfo_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QStorageInfoPrivate::MountInfo::~MountInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QStorageInfoPrivate9MountInfoD1Ev(
    QStorageInfoPrivate::MountInfo *self) {
  delete self;
}

#endif  // (!(defined(Q_OS_WIN))) && (!(defined(Q_OS_DARWIN))) && (defined(Q_OS_LINUX))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (!(defined(Q_OS_WIN))) && (!(defined(Q_OS_DARWIN))) && (defined(Q_OS_LINUX))
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>

//  QStorageInfoPrivate::MountInfo::MountInfo()
extern "C" Q_DECL_EXPORT
QStorageInfoPrivate::MountInfo *ritual_ZN19QStorageInfoPrivate9MountInfoC1Ev() {
  return new QStorageInfoPrivate::MountInfo();
}

//  QStorageInfoPrivate::MountInfo::MountInfo(const
//      QStorageInfoPrivate::MountInfo &other)
extern "C" Q_DECL_EXPORT
QStorageInfoPrivate::MountInfo *ritual_ZN19QStorageInfoPrivate9MountInfoC1ERKS0_(
    const QStorageInfoPrivate::MountInfo *other) {
  return new QStorageInfoPrivate::MountInfo(*other);
}

//  reads the data member QString QStorageInfoPrivate::MountInfo::mountPoint
extern "C" Q_DECL_EXPORT
QString *ritual_get_19QStorageInfoPrivate9MountInfo10mountPoint(
    QStorageInfoPrivate::MountInfo *self) {
  return new QString(self->mountPoint);
}

//  writes the data member QString QStorageInfoPrivate::MountInfo::mountPoint
extern "C" Q_DECL_EXPORT
void ritual_set_19QStorageInfoPrivate9MountInfo10mountPoint(
    QStorageInfoPrivate::MountInfo *self,
    const QString *value) {
  self->mountPoint = *value;
}

//  reads the data member QByteArray QStorageInfoPrivate::MountInfo::fsType
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_19QStorageInfoPrivate9MountInfo6fsType(
    QStorageInfoPrivate::MountInfo *self) {
  return &self->fsType;
}

//  writes the data member QByteArray QStorageInfoPrivate::MountInfo::fsType
extern "C" Q_DECL_EXPORT
void ritual_set_19QStorageInfoPrivate9MountInfo6fsType(
    QStorageInfoPrivate::MountInfo *self,
    const QByteArray *value) {
  self->fsType = *value;
}

//  reads the data member QByteArray QStorageInfoPrivate::MountInfo::device
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_19QStorageInfoPrivate9MountInfo6device(
    QStorageInfoPrivate::MountInfo *self) {
  return &self->device;
}

//  writes the data member QByteArray QStorageInfoPrivate::MountInfo::device
extern "C" Q_DECL_EXPORT
void ritual_set_19QStorageInfoPrivate9MountInfo6device(
    QStorageInfoPrivate::MountInfo *self,
    const QByteArray *value) {
  self->device = *value;
}

//  reads the data member QByteArray QStorageInfoPrivate::MountInfo::fsRoot
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_19QStorageInfoPrivate9MountInfo6fsRoot(
    QStorageInfoPrivate::MountInfo *self) {
  return &self->fsRoot;
}

//  writes the data member QByteArray QStorageInfoPrivate::MountInfo::fsRoot
extern "C" Q_DECL_EXPORT
void ritual_set_19QStorageInfoPrivate9MountInfo6fsRoot(
    QStorageInfoPrivate::MountInfo *self,
    const QByteArray *value) {
  self->fsRoot = *value;
}

//  reads the data member dev_t QStorageInfoPrivate::MountInfo::stDev
extern "C" Q_DECL_EXPORT
unsigned long long ritual_get_19QStorageInfoPrivate9MountInfo5stDev(
    QStorageInfoPrivate::MountInfo *self) {
  return self->stDev;
}

//  writes the data member dev_t QStorageInfoPrivate::MountInfo::stDev
extern "C" Q_DECL_EXPORT
void ritual_set_19QStorageInfoPrivate9MountInfo5stDev(
    QStorageInfoPrivate::MountInfo *self,
    unsigned long long value) {
  self->stDev = value;
}

//  reads the data member quint64 QStorageInfoPrivate::MountInfo::mntid
extern "C" Q_DECL_EXPORT
quint64 ritual_get_19QStorageInfoPrivate9MountInfo5mntid(
    QStorageInfoPrivate::MountInfo *self) {
  return self->mntid;
}

//  writes the data member quint64 QStorageInfoPrivate::MountInfo::mntid
extern "C" Q_DECL_EXPORT
void ritual_set_19QStorageInfoPrivate9MountInfo5mntid(
    QStorageInfoPrivate::MountInfo *self,
    quint64 value) {
  self->mntid = value;
}

#endif  // (!(defined(Q_OS_WIN))) && (!(defined(Q_OS_DARWIN))) && (defined(Q_OS_LINUX))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (!(defined(Q_OS_WIN))) && (!(defined(Q_OS_DARWIN))) && (defined(Q_OS_LINUX))

//  the QMetaType of QStorageInfoPrivate::MountInfo, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStorageInfoPrivate_MountInfo() {
  return new QMetaType(QMetaType::fromType<QStorageInfoPrivate::MountInfo>());
}

#endif  // (!(defined(Q_OS_WIN))) && (!(defined(Q_OS_DARWIN))) && (defined(Q_OS_LINUX))
