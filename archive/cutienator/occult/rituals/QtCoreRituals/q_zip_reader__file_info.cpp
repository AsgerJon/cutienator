//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qzipreader_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qzipreader_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QZipReader::FileInfo::FileInfo()
extern "C" Q_DECL_EXPORT
QZipReader::FileInfo *ritual_ZN10QZipReader8FileInfoC1Ev() {
  return new QZipReader::FileInfo();
}

//  bool QZipReader::FileInfo::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QZipReader8FileInfo7isValidEv(
    const QZipReader::FileInfo *self) {
  return self->isValid();
}

//  QZipReader::FileInfo::~FileInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QZipReader8FileInfoD1Ev(QZipReader::FileInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qdatetime.h>
#include <QtCore/qlist.h>

//  QZipReader::FileInfo::FileInfo(const QZipReader::FileInfo &other)
extern "C" Q_DECL_EXPORT
QZipReader::FileInfo *ritual_ZN10QZipReader8FileInfoC1ERKS0_(
    const QZipReader::FileInfo *other) {
  return new QZipReader::FileInfo(*other);
}

//  reads the data member QString QZipReader::FileInfo::filePath
extern "C" Q_DECL_EXPORT
QString *ritual_get_10QZipReader8FileInfo8filePath(
    QZipReader::FileInfo *self) {
  return new QString(self->filePath);
}

//  writes the data member QString QZipReader::FileInfo::filePath
extern "C" Q_DECL_EXPORT
void ritual_set_10QZipReader8FileInfo8filePath(
    QZipReader::FileInfo *self,
    const QString *value) {
  self->filePath = *value;
}

//  reads the data member uint QZipReader::FileInfo::isDir
extern "C" Q_DECL_EXPORT
uint ritual_get_10QZipReader8FileInfo5isDir(QZipReader::FileInfo *self) {
  return self->isDir;
}

//  writes the data member uint QZipReader::FileInfo::isDir
extern "C" Q_DECL_EXPORT
void ritual_set_10QZipReader8FileInfo5isDir(
    QZipReader::FileInfo *self,
    uint value) {
  self->isDir = value;
}

//  reads the data member uint QZipReader::FileInfo::isFile
extern "C" Q_DECL_EXPORT
uint ritual_get_10QZipReader8FileInfo6isFile(QZipReader::FileInfo *self) {
  return self->isFile;
}

//  writes the data member uint QZipReader::FileInfo::isFile
extern "C" Q_DECL_EXPORT
void ritual_set_10QZipReader8FileInfo6isFile(
    QZipReader::FileInfo *self,
    uint value) {
  self->isFile = value;
}

//  reads the data member uint QZipReader::FileInfo::isSymLink
extern "C" Q_DECL_EXPORT
uint ritual_get_10QZipReader8FileInfo9isSymLink(QZipReader::FileInfo *self) {
  return self->isSymLink;
}

//  writes the data member uint QZipReader::FileInfo::isSymLink
extern "C" Q_DECL_EXPORT
void ritual_set_10QZipReader8FileInfo9isSymLink(
    QZipReader::FileInfo *self,
    uint value) {
  self->isSymLink = value;
}

//  reads the data member QFile::Permissions
//      QZipReader::FileInfo::permissions
extern "C" Q_DECL_EXPORT
int ritual_get_10QZipReader8FileInfo11permissions(
    QZipReader::FileInfo *self) {
  return static_cast<int>(self->permissions.toInt());
}

//  writes the data member QFile::Permissions
//      QZipReader::FileInfo::permissions
extern "C" Q_DECL_EXPORT
void ritual_set_10QZipReader8FileInfo11permissions(
    QZipReader::FileInfo *self,
    int value) {
  self->permissions = QFlags<QFileDevice::Permission>::fromInt(value);
}

//  reads the data member uint QZipReader::FileInfo::crc
extern "C" Q_DECL_EXPORT
uint ritual_get_10QZipReader8FileInfo3crc(QZipReader::FileInfo *self) {
  return self->crc;
}

//  writes the data member uint QZipReader::FileInfo::crc
extern "C" Q_DECL_EXPORT
void ritual_set_10QZipReader8FileInfo3crc(
    QZipReader::FileInfo *self,
    uint value) {
  self->crc = value;
}

//  reads the data member qint64 QZipReader::FileInfo::size
extern "C" Q_DECL_EXPORT
qint64 ritual_get_10QZipReader8FileInfo4size(QZipReader::FileInfo *self) {
  return self->size;
}

//  writes the data member qint64 QZipReader::FileInfo::size
extern "C" Q_DECL_EXPORT
void ritual_set_10QZipReader8FileInfo4size(
    QZipReader::FileInfo *self,
    qint64 value) {
  self->size = value;
}

//  reads the data member QDateTime QZipReader::FileInfo::lastModified
extern "C" Q_DECL_EXPORT
QDateTime *ritual_get_10QZipReader8FileInfo12lastModified(
    QZipReader::FileInfo *self) {
  return &self->lastModified;
}

//  writes the data member QDateTime QZipReader::FileInfo::lastModified
extern "C" Q_DECL_EXPORT
void ritual_set_10QZipReader8FileInfo12lastModified(
    QZipReader::FileInfo *self,
    const QDateTime *value) {
  self->lastModified = *value;
}

//  QList<QZipReader::FileInfo>::QList()
extern "C" Q_DECL_EXPORT
QList<QZipReader::FileInfo> *ritual_list_make_QZipReader__FileInfo() {
  return new QList<QZipReader::FileInfo>();
}

//  void QList<QZipReader::FileInfo>::append(const QZipReader::FileInfo
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QZipReader__FileInfo(
    QList<QZipReader::FileInfo> *self,
    const QZipReader::FileInfo *element) {
  self->append(*element);
}

//  qsizetype QList<QZipReader::FileInfo>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QZipReader__FileInfo(
    const QList<QZipReader::FileInfo> *self) {
  return self->size();
}

//  const QZipReader::FileInfo &QList<QZipReader::FileInfo>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QZipReader::FileInfo *ritual_list_at_QZipReader__FileInfo(
    const QList<QZipReader::FileInfo> *self,
    long long index) {
  return new QZipReader::FileInfo(self->at(index));
}

//  QList<QZipReader::FileInfo>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QZipReader__FileInfo(
    QList<QZipReader::FileInfo> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QZipReader::FileInfo, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QZipReader_FileInfo() {
  return new QMetaType(QMetaType::fromType<QZipReader::FileInfo>());
}

//  the QMetaType of QList<QZipReader::FileInfo>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QZipReader__FileInfo() {
  return new QMetaType(QMetaType::fromType<QList<QZipReader::FileInfo>>());
}

//  the QMetaSequence of QList<QZipReader::FileInfo>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QZipReader__FileInfo() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QZipReader::FileInfo>>());
}
