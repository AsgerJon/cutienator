//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qmimedatabase.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)
#include <QtCore/qmimedatabase.h>
#include <QtCore/qstring.h>
#if QT_CONFIG(mimetype)
#include <QtCore/qmimetype.h>
#endif
#include <QtCore/qfileinfo.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qurl.h>
#include <QtCore/qlist.h>

//  QMimeDatabase::QMimeDatabase()
extern "C" Q_DECL_EXPORT
QMimeDatabase *ritual_ZN13QMimeDatabaseC1Ev() {
  return new QMimeDatabase();
}

//  QMimeDatabase::~QMimeDatabase()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QMimeDatabaseD1Ev(QMimeDatabase *self) {
  delete self;
}

//  QMimeType QMimeDatabase::mimeTypeForName(const QString &nameOrAlias)
//      const
extern "C" Q_DECL_EXPORT
QMimeType *ritual_ZNK13QMimeDatabase15mimeTypeForNameERK7QString(
    const QMimeDatabase *self,
    const QString *nameOrAlias) {
  return new QMimeType(self->mimeTypeForName(*nameOrAlias));
}

//  QMimeType QMimeDatabase::mimeTypeForFile(const QString &fileName,
//      MatchMode mode) const
extern "C" Q_DECL_EXPORT
QMimeType *ritual_ZNK13QMimeDatabase15mimeTypeForFileERK7QStringNS_9MatchModeE(
    const QMimeDatabase *self,
    const QString *fileName,
    QMimeDatabase::MatchMode mode) {
  return new QMimeType(self->mimeTypeForFile(*fileName, mode));
}

//  QMimeType QMimeDatabase::mimeTypeForFile(const QFileInfo &fileInfo,
//      MatchMode mode) const
extern "C" Q_DECL_EXPORT
QMimeType *ritual_ZNK13QMimeDatabase15mimeTypeForFileERK9QFileInfoNS_9MatchModeE(
    const QMimeDatabase *self,
    const QFileInfo *fileInfo,
    QMimeDatabase::MatchMode mode) {
  return new QMimeType(self->mimeTypeForFile(*fileInfo, mode));
}

//  QList<QMimeType> QMimeDatabase::mimeTypesForFileName(const QString
//      &fileName) const
extern "C" Q_DECL_EXPORT
QList<QMimeType> *ritual_ZNK13QMimeDatabase20mimeTypesForFileNameERK7QString(
    const QMimeDatabase *self,
    const QString *fileName) {
  return new QList<QMimeType>(self->mimeTypesForFileName(*fileName));
}

//  QMimeType QMimeDatabase::mimeTypeForData(const QByteArray &data) const
extern "C" Q_DECL_EXPORT
QMimeType *ritual_ZNK13QMimeDatabase15mimeTypeForDataERK10QByteArray(
    const QMimeDatabase *self,
    const QByteArray *data) {
  return new QMimeType(self->mimeTypeForData(*data));
}

//  QMimeType QMimeDatabase::mimeTypeForData(QIODevice *device) const
extern "C" Q_DECL_EXPORT
QMimeType *ritual_ZNK13QMimeDatabase15mimeTypeForDataEP9QIODevice(
    const QMimeDatabase *self,
    QIODevice *device) {
  return new QMimeType(self->mimeTypeForData(device));
}

//  QMimeType QMimeDatabase::mimeTypeForUrl(const QUrl &url) const
extern "C" Q_DECL_EXPORT
QMimeType *ritual_ZNK13QMimeDatabase14mimeTypeForUrlERK4QUrl(
    const QMimeDatabase *self,
    const QUrl *url) {
  return new QMimeType(self->mimeTypeForUrl(*url));
}

//  QMimeType QMimeDatabase::mimeTypeForFileNameAndData(const QString
//      &fileName, QIODevice *device) const
extern "C" Q_DECL_EXPORT
QMimeType *ritual_ZNK13QMimeDatabase26mimeTypeForFileNameAndDataERK7QStringP9QIODevice(
    const QMimeDatabase *self,
    const QString *fileName,
    QIODevice *device) {
  return new QMimeType(self->mimeTypeForFileNameAndData(*fileName, device));
}

//  QMimeType QMimeDatabase::mimeTypeForFileNameAndData(const QString
//      &fileName, const QByteArray &data) const
extern "C" Q_DECL_EXPORT
QMimeType *ritual_ZNK13QMimeDatabase26mimeTypeForFileNameAndDataERK7QStringRK10QByteArray(
    const QMimeDatabase *self,
    const QString *fileName,
    const QByteArray *data) {
  return new QMimeType(self->mimeTypeForFileNameAndData(*fileName, *data));
}

//  QString QMimeDatabase::suffixForFileName(const QString &fileName) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13QMimeDatabase17suffixForFileNameERK7QString(
    const QMimeDatabase *self,
    const QString *fileName) {
  return new QString(self->suffixForFileName(*fileName));
}

//  QList<QMimeType> QMimeDatabase::allMimeTypes() const
extern "C" Q_DECL_EXPORT
QList<QMimeType> *ritual_ZNK13QMimeDatabase12allMimeTypesEv(
    const QMimeDatabase *self) {
  return new QList<QMimeType>(self->allMimeTypes());
}

#endif  // QT_CONFIG(mimetype)
#endif  // QT_CONFIG(mimetype)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)

//  reads the data member QMimeDatabasePrivate * QMimeDatabase::d
extern "C" Q_DECL_EXPORT
QMimeDatabasePrivate *ritual_get_13QMimeDatabase1d(QMimeDatabase *self) {
  return self->d;
}

//  writes the data member QMimeDatabasePrivate * QMimeDatabase::d
extern "C" Q_DECL_EXPORT
void ritual_set_13QMimeDatabase1d(
    QMimeDatabase *self,
    QMimeDatabasePrivate *value) {
  self->d = value;
}

#endif  // QT_CONFIG(mimetype)
#endif  // QT_CONFIG(mimetype)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(mimetype)
#if QT_CONFIG(mimetype)

//  the QMetaType of QMimeDatabase, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMimeDatabase() {
  return new QMetaType(QMetaType::fromType<QMimeDatabase>());
}

#endif  // QT_CONFIG(mimetype)
#endif  // QT_CONFIG(mimetype)
