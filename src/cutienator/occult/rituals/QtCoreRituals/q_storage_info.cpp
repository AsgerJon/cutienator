//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qstorageinfo.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qstorageinfo.h>
#include <QtCore/qstring.h>
#include <QtCore/qdir.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qdebug.h>
#include <QtCore/qlist.h>

//  QStorageInfo::QStorageInfo()
extern "C" Q_DECL_EXPORT
QStorageInfo *ritual_ZN12QStorageInfoC1Ev() {
  return new QStorageInfo();
}

//  QStorageInfo::QStorageInfo(const QString &path)
extern "C" Q_DECL_EXPORT
QStorageInfo *ritual_ZN12QStorageInfoC1ERK7QString(const QString *path) {
  return new QStorageInfo(*path);
}

//  QStorageInfo::QStorageInfo(const QDir &dir)
extern "C" Q_DECL_EXPORT
QStorageInfo *ritual_ZN12QStorageInfoC1ERK4QDir(const QDir *dir) {
  return new QStorageInfo(*dir);
}

//  QStorageInfo::QStorageInfo(const QStorageInfo &other)
extern "C" Q_DECL_EXPORT
QStorageInfo *ritual_ZN12QStorageInfoC1ERKS_(const QStorageInfo *other) {
  return new QStorageInfo(*other);
}

//  QStorageInfo::QStorageInfo(QStorageInfo &&a0)
extern "C" Q_DECL_EXPORT
QStorageInfo *ritual_ZN12QStorageInfoC1EOS_(QStorageInfo *a0) {
  return new QStorageInfo(std::move(*a0));
}

//  QStorageInfo::~QStorageInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QStorageInfoD1Ev(QStorageInfo *self) {
  delete self;
}

//  QStorageInfo &QStorageInfo::operator=(const QStorageInfo &other)
extern "C" Q_DECL_EXPORT
QStorageInfo *ritual_ZN12QStorageInfoaSERKS_(
    QStorageInfo *self,
    const QStorageInfo *other) {
  return &(self->operator=(*other));
}

//  QStorageInfo &QStorageInfo::operator=(QStorageInfo &&other)
extern "C" Q_DECL_EXPORT
QStorageInfo *ritual_ZN12QStorageInfoaSEOS_(
    QStorageInfo *self,
    QStorageInfo *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QStorageInfo::swap(QStorageInfo &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QStorageInfo4swapERS_(
    QStorageInfo *self,
    QStorageInfo *other) {
  self->swap(*other);
}

//  void QStorageInfo::setPath(const QString &path)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QStorageInfo7setPathERK7QString(
    QStorageInfo *self,
    const QString *path) {
  self->setPath(*path);
}

//  QString QStorageInfo::rootPath() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK12QStorageInfo8rootPathEv(const QStorageInfo *self) {
  return new QString(self->rootPath());
}

//  QByteArray QStorageInfo::device() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK12QStorageInfo6deviceEv(const QStorageInfo *self) {
  return new QByteArray(self->device());
}

//  QByteArray QStorageInfo::subvolume() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK12QStorageInfo9subvolumeEv(const QStorageInfo *self) {
  return new QByteArray(self->subvolume());
}

//  QByteArray QStorageInfo::fileSystemType() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK12QStorageInfo14fileSystemTypeEv(
    const QStorageInfo *self) {
  return new QByteArray(self->fileSystemType());
}

//  QString QStorageInfo::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK12QStorageInfo4nameEv(const QStorageInfo *self) {
  return new QString(self->name());
}

//  QString QStorageInfo::displayName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK12QStorageInfo11displayNameEv(const QStorageInfo *self) {
  return new QString(self->displayName());
}

//  qint64 QStorageInfo::bytesTotal() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK12QStorageInfo10bytesTotalEv(const QStorageInfo *self) {
  return self->bytesTotal();
}

//  qint64 QStorageInfo::bytesFree() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK12QStorageInfo9bytesFreeEv(const QStorageInfo *self) {
  return self->bytesFree();
}

//  qint64 QStorageInfo::bytesAvailable() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK12QStorageInfo14bytesAvailableEv(const QStorageInfo *self) {
  return self->bytesAvailable();
}

//  int QStorageInfo::blockSize() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QStorageInfo9blockSizeEv(const QStorageInfo *self) {
  return self->blockSize();
}

//  bool QStorageInfo::isRoot() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QStorageInfo6isRootEv(const QStorageInfo *self) {
  return self->isRoot();
}

//  bool QStorageInfo::isReadOnly() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QStorageInfo10isReadOnlyEv(const QStorageInfo *self) {
  return self->isReadOnly();
}

//  bool QStorageInfo::isReady() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QStorageInfo7isReadyEv(const QStorageInfo *self) {
  return self->isReady();
}

//  bool QStorageInfo::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QStorageInfo7isValidEv(const QStorageInfo *self) {
  return self->isValid();
}

//  void QStorageInfo::refresh()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QStorageInfo7refreshEv(QStorageInfo *self) {
  self->refresh();
}

//  QList<QStorageInfo> QStorageInfo::mountedVolumes()
extern "C" Q_DECL_EXPORT
QList<QStorageInfo> *ritual_ZN12QStorageInfo14mountedVolumesEv() {
  return new QList<QStorageInfo>(QStorageInfo::mountedVolumes());
}

//  QStorageInfo QStorageInfo::root()
extern "C" Q_DECL_EXPORT
QStorageInfo *ritual_ZN12QStorageInfo4rootEv() {
  return new QStorageInfo(QStorageInfo::root());
}

//  QStorageInfo::QStorageInfo(QStorageInfoPrivate &dd)
extern "C" Q_DECL_EXPORT
QStorageInfo *ritual_ZN12QStorageInfoC1ER19QStorageInfoPrivate(
    QStorageInfoPrivate *dd) {
  return new QStorageInfo(*dd);
}

//  bool operator==(const QStorageInfo &lhs, const QStorageInfo &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK12QStorageInfoS1_(
    const QStorageInfo *lhs,
    const QStorageInfo *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QStorageInfo &lhs, const QStorageInfo &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK12QStorageInfoS1_(
    const QStorageInfo *lhs,
    const QStorageInfo *rhs) {
  return operator!=(*lhs, *rhs);
}

//  QDebug operator<<(QDebug a0, const QStorageInfo &a1)
extern "C" Q_DECL_EXPORT
QDebug *ritual_Zls6QDebugRK12QStorageInfo(
    const QDebug *a0,
    const QStorageInfo *a1) {
  return new QDebug(operator<<(*a0, *a1));
}

//  QList<QStorageInfo>::QList()
extern "C" Q_DECL_EXPORT
QList<QStorageInfo> *ritual_list_make_QStorageInfo() {
  return new QList<QStorageInfo>();
}

//  void QList<QStorageInfo>::append(const QStorageInfo &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QStorageInfo(
    QList<QStorageInfo> *self,
    const QStorageInfo *element) {
  self->append(*element);
}

//  qsizetype QList<QStorageInfo>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QStorageInfo(const QList<QStorageInfo> *self) {
  return self->size();
}

//  const QStorageInfo &QList<QStorageInfo>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QStorageInfo *ritual_list_at_QStorageInfo(
    const QList<QStorageInfo> *self,
    long long index) {
  return new QStorageInfo(self->at(index));
}

//  QList<QStorageInfo>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QStorageInfo(QList<QStorageInfo> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QStorageInfo, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStorageInfo() {
  return new QMetaType(QMetaType::fromType<QStorageInfo>());
}

//  the QMetaType of QList<QStorageInfo>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QStorageInfo() {
  return new QMetaType(QMetaType::fromType<QList<QStorageInfo>>());
}

//  the QMetaSequence of QList<QStorageInfo>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QStorageInfo() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QStorageInfo>>());
}
