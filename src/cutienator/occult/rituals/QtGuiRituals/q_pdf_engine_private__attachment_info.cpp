//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qpdf_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if !defined(QT_NO_PDF)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qpdf_p.h>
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if !defined(QT_NO_PDF)

//  QList<QPdfEnginePrivate::AttachmentInfo>::QList()
extern "C" Q_DECL_EXPORT
QList<QPdfEnginePrivate::AttachmentInfo> *ritual_list_make_QPdfEnginePrivate__AttachmentInfo() {
  return new QList<QPdfEnginePrivate::AttachmentInfo>();
}

//  void QList<QPdfEnginePrivate::AttachmentInfo>::append(const
//      QPdfEnginePrivate::AttachmentInfo &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QPdfEnginePrivate__AttachmentInfo(
    QList<QPdfEnginePrivate::AttachmentInfo> *self,
    const QPdfEnginePrivate::AttachmentInfo *element) {
  self->append(*element);
}

//  qsizetype QList<QPdfEnginePrivate::AttachmentInfo>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QPdfEnginePrivate__AttachmentInfo(
    const QList<QPdfEnginePrivate::AttachmentInfo> *self) {
  return self->size();
}

//  const QPdfEnginePrivate::AttachmentInfo
//      &QList<QPdfEnginePrivate::AttachmentInfo>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QPdfEnginePrivate::AttachmentInfo *ritual_list_at_QPdfEnginePrivate__AttachmentInfo(
    const QList<QPdfEnginePrivate::AttachmentInfo> *self,
    long long index) {
  return new QPdfEnginePrivate::AttachmentInfo(self->at(index));
}

//  QList<QPdfEnginePrivate::AttachmentInfo>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QPdfEnginePrivate__AttachmentInfo(
    QList<QPdfEnginePrivate::AttachmentInfo> *self) {
  delete self;
}

#endif  // !defined(QT_NO_PDF)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if !defined(QT_NO_PDF)

//  QPdfEnginePrivate::AttachmentInfo::~AttachmentInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QPdfEnginePrivate14AttachmentInfoD1Ev(
    QPdfEnginePrivate::AttachmentInfo *self) {
  delete self;
}

#endif  // !defined(QT_NO_PDF)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_PDF)

//  the QMetaType of QPdfEnginePrivate::AttachmentInfo, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPdfEnginePrivate_AttachmentInfo() {
  return new QMetaType(QMetaType::fromType<QPdfEnginePrivate::AttachmentInfo>());
}

//  the QMetaType of QList<QPdfEnginePrivate::AttachmentInfo>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QPdfEnginePrivate__AttachmentInfo() {
  return new QMetaType(QMetaType::fromType<QList<QPdfEnginePrivate::AttachmentInfo>>());
}

//  the QMetaSequence of QList<QPdfEnginePrivate::AttachmentInfo>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QPdfEnginePrivate__AttachmentInfo() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QPdfEnginePrivate::AttachmentInfo>>());
}

#endif  // !defined(QT_NO_PDF)
