//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhi_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhi_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiPipelineCacheDataReader::QRhiPipelineCacheDataReader(const char
//      *data, quint32 size)
extern "C" Q_DECL_EXPORT
QRhiPipelineCacheDataReader *ritual_ZN27QRhiPipelineCacheDataReaderC1EPKcj(
    const char *data,
    quint32 size) {
  return new QRhiPipelineCacheDataReader(data, size);
}

//  bool QRhiPipelineCacheDataReader::readUInt32(quint32 *dst)
extern "C" Q_DECL_EXPORT
bool ritual_ZN27QRhiPipelineCacheDataReader10readUInt32EPj(
    QRhiPipelineCacheDataReader *self,
    quint32 *dst) {
  return self->readUInt32(dst);
}

//  bool QRhiPipelineCacheDataReader::readByteArray(QByteArray *dst)
extern "C" Q_DECL_EXPORT
bool ritual_ZN27QRhiPipelineCacheDataReader13readByteArrayEP10QByteArray(
    QRhiPipelineCacheDataReader *self,
    QByteArray *dst) {
  return self->readByteArray(dst);
}

//  QRhiPipelineCacheDataReader::~QRhiPipelineCacheDataReader()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QRhiPipelineCacheDataReaderD1Ev(
    QRhiPipelineCacheDataReader *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRhiPipelineCacheDataReader::QRhiPipelineCacheDataReader(const
//      QRhiPipelineCacheDataReader &other)
extern "C" Q_DECL_EXPORT
QRhiPipelineCacheDataReader *ritual_ZN27QRhiPipelineCacheDataReaderC1ERKS_(
    const QRhiPipelineCacheDataReader *other) {
  return new QRhiPipelineCacheDataReader(*other);
}

//  reads the data member const char * QRhiPipelineCacheDataReader::m_p
extern "C" Q_DECL_EXPORT
const char *ritual_get_27QRhiPipelineCacheDataReader3m_p(
    QRhiPipelineCacheDataReader *self) {
  return self->m_p;
}

//  writes the data member const char * QRhiPipelineCacheDataReader::m_p
extern "C" Q_DECL_EXPORT
void ritual_set_27QRhiPipelineCacheDataReader3m_p(
    QRhiPipelineCacheDataReader *self,
    const char *value) {
  self->m_p = value;
}

//  reads the data member const char * QRhiPipelineCacheDataReader::m_end
extern "C" Q_DECL_EXPORT
const char *ritual_get_27QRhiPipelineCacheDataReader5m_end(
    QRhiPipelineCacheDataReader *self) {
  return self->m_end;
}

//  writes the data member const char * QRhiPipelineCacheDataReader::m_end
extern "C" Q_DECL_EXPORT
void ritual_set_27QRhiPipelineCacheDataReader5m_end(
    QRhiPipelineCacheDataReader *self,
    const char *value) {
  self->m_end = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRhiPipelineCacheDataReader, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiPipelineCacheDataReader() {
  return new QMetaType(QMetaType::fromType<QRhiPipelineCacheDataReader>());
}
