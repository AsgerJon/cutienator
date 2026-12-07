//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qstorageinfo_p.h, Qt 6.12.0. Edited by hand
//  on 2026-11-25: added by hand, instances of templates of the class: 2.
//  Kept as it is when the generator runs again.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qstorageinfo_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstorageinfo.h>
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qlatin1stringview.h>

//  QStorageInfoPrivate::QStorageInfoPrivate()
extern "C" Q_DECL_EXPORT
QStorageInfoPrivate *ritual_ZN19QStorageInfoPrivateC1Ev() {
  return new QStorageInfoPrivate();
}

//  QStorageInfo QStorageInfoPrivate::root()
extern "C" Q_DECL_EXPORT
QStorageInfo *ritual_ZN19QStorageInfoPrivate4rootEv() {
  return new QStorageInfo(QStorageInfoPrivate::root());
}

#if (!(defined(Q_OS_WIN))) && (!(defined(Q_OS_DARWIN))) && \
    (defined(Q_OS_LINUX))
//  void QStorageInfoPrivate::setFromMountInfo(MountInfo &&info)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QStorageInfoPrivate16setFromMountInfoEONS_9MountInfoE(
    QStorageInfoPrivate *self,
    QStorageInfoPrivate::MountInfo *info) {
  self->setFromMountInfo(std::move(*info));
}
#endif

#if (!(defined(Q_OS_WIN))) && (!(defined(Q_OS_DARWIN))) && \
    (defined(Q_OS_LINUX))
//  QStorageInfoPrivate::QStorageInfoPrivate(MountInfo &&info)
extern "C" Q_DECL_EXPORT
QStorageInfoPrivate *ritual_ZN19QStorageInfoPrivateC1EONS_9MountInfoE(
    QStorageInfoPrivate::MountInfo *info) {
  return new QStorageInfoPrivate(std::move(*info));
}
#endif

#if defined(Q_OS_UNIX)
//  bool QStorageInfoPrivate::shouldIncludeFs(const QString &mountDir, const
//      QByteArray &fsType)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QStorageInfoPrivate15shouldIncludeFsERK7QStringRK10QByteArray(
    const QString *mountDir,
    const QByteArray *fsType) {
  return QStorageInfoPrivate::shouldIncludeFs(*mountDir, *fsType);
}
#endif  // defined(Q_OS_UNIX)

//  QStorageInfoPrivate::~QStorageInfoPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QStorageInfoPrivateD1Ev(QStorageInfoPrivate *self) {
  delete self;
}

#if defined(Q_OS_UNIX)
//  static bool QStorageInfoPrivate::isParentOf(const QString &parent,
//      const QString &dirName)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QStorageInfoPrivate10isParentOfI7QStringEEbRKT_RKS1_(
    const QString *parent,
    const QString *dirName) {
  return QStorageInfoPrivate::isParentOf(*parent, *dirName);
}

//  static bool QStorageInfoPrivate::isParentOf(const QLatin1StringView
//      &parent, const QString &dirName)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QStorageInfoPrivate10isParentOfI13QLatin1StringEEbRKT_RK7QString(
    const QLatin1StringView *parent,
    const QString *dirName) {
  return QStorageInfoPrivate::isParentOf(*parent, *dirName);
}
#endif  // defined(Q_OS_UNIX)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QStorageInfoPrivate::QStorageInfoPrivate(const QStorageInfoPrivate
//      &other)
extern "C" Q_DECL_EXPORT
QStorageInfoPrivate *ritual_ZN19QStorageInfoPrivateC1ERKS_(
    const QStorageInfoPrivate *other) {
  return new QStorageInfoPrivate(*other);
}

//  reads the data member QString QStorageInfoPrivate::rootPath
extern "C" Q_DECL_EXPORT
QString *ritual_get_19QStorageInfoPrivate8rootPath(
    QStorageInfoPrivate *self) {
  return new QString(self->rootPath);
}

//  writes the data member QString QStorageInfoPrivate::rootPath
extern "C" Q_DECL_EXPORT
void ritual_set_19QStorageInfoPrivate8rootPath(
    QStorageInfoPrivate *self,
    const QString *value) {
  self->rootPath = *value;
}

//  reads the data member QByteArray QStorageInfoPrivate::device
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_19QStorageInfoPrivate6device(
    QStorageInfoPrivate *self) {
  return &self->device;
}

//  writes the data member QByteArray QStorageInfoPrivate::device
extern "C" Q_DECL_EXPORT
void ritual_set_19QStorageInfoPrivate6device(
    QStorageInfoPrivate *self,
    const QByteArray *value) {
  self->device = *value;
}

//  reads the data member QByteArray QStorageInfoPrivate::subvolume
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_19QStorageInfoPrivate9subvolume(
    QStorageInfoPrivate *self) {
  return &self->subvolume;
}

//  writes the data member QByteArray QStorageInfoPrivate::subvolume
extern "C" Q_DECL_EXPORT
void ritual_set_19QStorageInfoPrivate9subvolume(
    QStorageInfoPrivate *self,
    const QByteArray *value) {
  self->subvolume = *value;
}

//  reads the data member QByteArray QStorageInfoPrivate::fileSystemType
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_19QStorageInfoPrivate14fileSystemType(
    QStorageInfoPrivate *self) {
  return &self->fileSystemType;
}

//  writes the data member QByteArray QStorageInfoPrivate::fileSystemType
extern "C" Q_DECL_EXPORT
void ritual_set_19QStorageInfoPrivate14fileSystemType(
    QStorageInfoPrivate *self,
    const QByteArray *value) {
  self->fileSystemType = *value;
}

//  reads the data member QString QStorageInfoPrivate::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_19QStorageInfoPrivate4name(QStorageInfoPrivate *self) {
  return new QString(self->name);
}

//  writes the data member QString QStorageInfoPrivate::name
extern "C" Q_DECL_EXPORT
void ritual_set_19QStorageInfoPrivate4name(
    QStorageInfoPrivate *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member qint64 QStorageInfoPrivate::bytesTotal
extern "C" Q_DECL_EXPORT
qint64 ritual_get_19QStorageInfoPrivate10bytesTotal(
    QStorageInfoPrivate *self) {
  return self->bytesTotal;
}

//  writes the data member qint64 QStorageInfoPrivate::bytesTotal
extern "C" Q_DECL_EXPORT
void ritual_set_19QStorageInfoPrivate10bytesTotal(
    QStorageInfoPrivate *self,
    qint64 value) {
  self->bytesTotal = value;
}

//  reads the data member qint64 QStorageInfoPrivate::bytesFree
extern "C" Q_DECL_EXPORT
qint64 ritual_get_19QStorageInfoPrivate9bytesFree(
    QStorageInfoPrivate *self) {
  return self->bytesFree;
}

//  writes the data member qint64 QStorageInfoPrivate::bytesFree
extern "C" Q_DECL_EXPORT
void ritual_set_19QStorageInfoPrivate9bytesFree(
    QStorageInfoPrivate *self,
    qint64 value) {
  self->bytesFree = value;
}

//  reads the data member qint64 QStorageInfoPrivate::bytesAvailable
extern "C" Q_DECL_EXPORT
qint64 ritual_get_19QStorageInfoPrivate14bytesAvailable(
    QStorageInfoPrivate *self) {
  return self->bytesAvailable;
}

//  writes the data member qint64 QStorageInfoPrivate::bytesAvailable
extern "C" Q_DECL_EXPORT
void ritual_set_19QStorageInfoPrivate14bytesAvailable(
    QStorageInfoPrivate *self,
    qint64 value) {
  self->bytesAvailable = value;
}

//  reads the data member int QStorageInfoPrivate::blockSize
extern "C" Q_DECL_EXPORT
int ritual_get_19QStorageInfoPrivate9blockSize(QStorageInfoPrivate *self) {
  return self->blockSize;
}

//  writes the data member int QStorageInfoPrivate::blockSize
extern "C" Q_DECL_EXPORT
void ritual_set_19QStorageInfoPrivate9blockSize(
    QStorageInfoPrivate *self,
    int value) {
  self->blockSize = value;
}

//  reads the data member bool QStorageInfoPrivate::readOnly
extern "C" Q_DECL_EXPORT
bool ritual_get_19QStorageInfoPrivate8readOnly(QStorageInfoPrivate *self) {
  return self->readOnly;
}

//  writes the data member bool QStorageInfoPrivate::readOnly
extern "C" Q_DECL_EXPORT
void ritual_set_19QStorageInfoPrivate8readOnly(
    QStorageInfoPrivate *self,
    bool value) {
  self->readOnly = value;
}

//  reads the data member bool QStorageInfoPrivate::ready
extern "C" Q_DECL_EXPORT
bool ritual_get_19QStorageInfoPrivate5ready(QStorageInfoPrivate *self) {
  return self->ready;
}

//  writes the data member bool QStorageInfoPrivate::ready
extern "C" Q_DECL_EXPORT
void ritual_set_19QStorageInfoPrivate5ready(
    QStorageInfoPrivate *self,
    bool value) {
  self->ready = value;
}

//  reads the data member bool QStorageInfoPrivate::valid
extern "C" Q_DECL_EXPORT
bool ritual_get_19QStorageInfoPrivate5valid(QStorageInfoPrivate *self) {
  return self->valid;
}

//  writes the data member bool QStorageInfoPrivate::valid
extern "C" Q_DECL_EXPORT
void ritual_set_19QStorageInfoPrivate5valid(
    QStorageInfoPrivate *self,
    bool value) {
  self->valid = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QStorageInfoPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStorageInfoPrivate() {
  return new QMetaType(QMetaType::fromType<QStorageInfoPrivate>());
}
