//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qlockfile_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qlockfile_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QLockFilePrivate::LockFileInfo::~LockFileInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QLockFilePrivate12LockFileInfoD1Ev(
    QLockFilePrivate::LockFileInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>

//  QLockFilePrivate::LockFileInfo::LockFileInfo()
extern "C" Q_DECL_EXPORT
QLockFilePrivate::LockFileInfo *ritual_ZN16QLockFilePrivate12LockFileInfoC1Ev() {
  return new QLockFilePrivate::LockFileInfo();
}

//  QLockFilePrivate::LockFileInfo::LockFileInfo(const
//      QLockFilePrivate::LockFileInfo &other)
extern "C" Q_DECL_EXPORT
QLockFilePrivate::LockFileInfo *ritual_ZN16QLockFilePrivate12LockFileInfoC1ERKS0_(
    const QLockFilePrivate::LockFileInfo *other) {
  return new QLockFilePrivate::LockFileInfo(*other);
}

//  reads the data member qint64 QLockFilePrivate::LockFileInfo::pid
extern "C" Q_DECL_EXPORT
qint64 ritual_get_16QLockFilePrivate12LockFileInfo3pid(
    QLockFilePrivate::LockFileInfo *self) {
  return self->pid;
}

//  writes the data member qint64 QLockFilePrivate::LockFileInfo::pid
extern "C" Q_DECL_EXPORT
void ritual_set_16QLockFilePrivate12LockFileInfo3pid(
    QLockFilePrivate::LockFileInfo *self,
    qint64 value) {
  self->pid = value;
}

//  reads the data member QString QLockFilePrivate::LockFileInfo::appname
extern "C" Q_DECL_EXPORT
QString *ritual_get_16QLockFilePrivate12LockFileInfo7appname(
    QLockFilePrivate::LockFileInfo *self) {
  return new QString(self->appname);
}

//  writes the data member QString QLockFilePrivate::LockFileInfo::appname
extern "C" Q_DECL_EXPORT
void ritual_set_16QLockFilePrivate12LockFileInfo7appname(
    QLockFilePrivate::LockFileInfo *self,
    const QString *value) {
  self->appname = *value;
}

//  reads the data member QString QLockFilePrivate::LockFileInfo::hostname
extern "C" Q_DECL_EXPORT
QString *ritual_get_16QLockFilePrivate12LockFileInfo8hostname(
    QLockFilePrivate::LockFileInfo *self) {
  return new QString(self->hostname);
}

//  writes the data member QString QLockFilePrivate::LockFileInfo::hostname
extern "C" Q_DECL_EXPORT
void ritual_set_16QLockFilePrivate12LockFileInfo8hostname(
    QLockFilePrivate::LockFileInfo *self,
    const QString *value) {
  self->hostname = *value;
}

//  reads the data member QByteArray QLockFilePrivate::LockFileInfo::hostid
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_16QLockFilePrivate12LockFileInfo6hostid(
    QLockFilePrivate::LockFileInfo *self) {
  return &self->hostid;
}

//  writes the data member QByteArray QLockFilePrivate::LockFileInfo::hostid
extern "C" Q_DECL_EXPORT
void ritual_set_16QLockFilePrivate12LockFileInfo6hostid(
    QLockFilePrivate::LockFileInfo *self,
    const QByteArray *value) {
  self->hostid = *value;
}

//  reads the data member QByteArray QLockFilePrivate::LockFileInfo::bootid
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_16QLockFilePrivate12LockFileInfo6bootid(
    QLockFilePrivate::LockFileInfo *self) {
  return &self->bootid;
}

//  writes the data member QByteArray QLockFilePrivate::LockFileInfo::bootid
extern "C" Q_DECL_EXPORT
void ritual_set_16QLockFilePrivate12LockFileInfo6bootid(
    QLockFilePrivate::LockFileInfo *self,
    const QByteArray *value) {
  self->bootid = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QLockFilePrivate::LockFileInfo, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLockFilePrivate_LockFileInfo() {
  return new QMetaType(QMetaType::fromType<QLockFilePrivate::LockFileInfo>());
}
