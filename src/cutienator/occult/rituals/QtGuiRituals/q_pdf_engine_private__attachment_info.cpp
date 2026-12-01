//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qpdf_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#if !defined(QT_NO_PDF)
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qpdf_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>

//  QPdfEnginePrivate::AttachmentInfo::AttachmentInfo(const QString
//      &fileName, const QByteArray &data, const QString &mimeType)
extern "C" Q_DECL_EXPORT
QPdfEnginePrivate::AttachmentInfo *ritual_ZN17QPdfEnginePrivate14AttachmentInfoC1ERK7QStringRK10QByteArrayS3_(
    const QString *fileName,
    const QByteArray *data,
    const QString *mimeType) {
  return new QPdfEnginePrivate::AttachmentInfo(*fileName, *data, *mimeType);
}

//  reads the data member QString QPdfEnginePrivate::AttachmentInfo::fileName
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QPdfEnginePrivate14AttachmentInfo8fileName(
    QPdfEnginePrivate::AttachmentInfo *self) {
  return new QString(self->fileName);
}

//  writes the data member QString
//      QPdfEnginePrivate::AttachmentInfo::fileName
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate14AttachmentInfo8fileName(
    QPdfEnginePrivate::AttachmentInfo *self,
    const QString *value) {
  self->fileName = *value;
}

//  reads the data member QByteArray QPdfEnginePrivate::AttachmentInfo::data
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_17QPdfEnginePrivate14AttachmentInfo4data(
    QPdfEnginePrivate::AttachmentInfo *self) {
  return &self->data;
}

//  writes the data member QByteArray QPdfEnginePrivate::AttachmentInfo::data
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate14AttachmentInfo4data(
    QPdfEnginePrivate::AttachmentInfo *self,
    const QByteArray *value) {
  self->data = *value;
}

//  reads the data member QString QPdfEnginePrivate::AttachmentInfo::mimeType
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QPdfEnginePrivate14AttachmentInfo8mimeType(
    QPdfEnginePrivate::AttachmentInfo *self) {
  return new QString(self->mimeType);
}

//  writes the data member QString
//      QPdfEnginePrivate::AttachmentInfo::mimeType
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate14AttachmentInfo8mimeType(
    QPdfEnginePrivate::AttachmentInfo *self,
    const QString *value) {
  self->mimeType = *value;
}

#endif  // !defined(QT_NO_PDF)
