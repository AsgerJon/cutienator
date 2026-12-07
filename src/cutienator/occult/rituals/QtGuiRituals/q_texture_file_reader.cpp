//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qtexturefilereader_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qtexturefilereader_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qtexturefiledata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>

//  QTextureFileReader::QTextureFileReader(QIODevice *device, const QString
//      &fileName)
extern "C" Q_DECL_EXPORT
QTextureFileReader *ritual_ZN18QTextureFileReaderC1EP9QIODeviceRK7QString(
    QIODevice *device,
    const QString *fileName) {
  return new QTextureFileReader(device, *fileName);
}

//  QTextureFileReader::~QTextureFileReader()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QTextureFileReaderD1Ev(QTextureFileReader *self) {
  delete self;
}

//  bool QTextureFileReader::canRead()
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QTextureFileReader7canReadEv(QTextureFileReader *self) {
  return self->canRead();
}

//  QTextureFileData QTextureFileReader::read()
extern "C" Q_DECL_EXPORT
QTextureFileData *ritual_ZN18QTextureFileReader4readEv(
    QTextureFileReader *self) {
  return new QTextureFileData(self->read());
}

//  QList<QByteArray> QTextureFileReader::supportedFileFormats()
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_ZN18QTextureFileReader20supportedFileFormatsEv() {
  return new QList<QByteArray>(QTextureFileReader::supportedFileFormats());
}

//  bool QTextureFileReader::init()
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QTextureFileReader4initEv(QTextureFileReader *self) {
  return self->init();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QTextureFileReader::QTextureFileReader(const QTextureFileReader &other)
extern "C" Q_DECL_EXPORT
QTextureFileReader *ritual_ZN18QTextureFileReaderC1ERKS_(
    const QTextureFileReader *other) {
  return new QTextureFileReader(*other);
}

//  reads the data member QIODevice * QTextureFileReader::m_device
extern "C" Q_DECL_EXPORT
QIODevice *ritual_get_18QTextureFileReader8m_device(
    QTextureFileReader *self) {
  return self->m_device;
}

//  writes the data member QIODevice * QTextureFileReader::m_device
extern "C" Q_DECL_EXPORT
void ritual_set_18QTextureFileReader8m_device(
    QTextureFileReader *self,
    QIODevice *value) {
  self->m_device = value;
}

//  reads the data member QString QTextureFileReader::m_fileName
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QTextureFileReader10m_fileName(
    QTextureFileReader *self) {
  return new QString(self->m_fileName);
}

//  writes the data member QString QTextureFileReader::m_fileName
extern "C" Q_DECL_EXPORT
void ritual_set_18QTextureFileReader10m_fileName(
    QTextureFileReader *self,
    const QString *value) {
  self->m_fileName = *value;
}

//  reads the data member QTextureFileHandler * QTextureFileReader::m_handler
extern "C" Q_DECL_EXPORT
QTextureFileHandler *ritual_get_18QTextureFileReader9m_handler(
    QTextureFileReader *self) {
  return self->m_handler;
}

//  writes the data member QTextureFileHandler *
//      QTextureFileReader::m_handler
extern "C" Q_DECL_EXPORT
void ritual_set_18QTextureFileReader9m_handler(
    QTextureFileReader *self,
    QTextureFileHandler *value) {
  self->m_handler = value;
}

//  reads the data member bool QTextureFileReader::checked
extern "C" Q_DECL_EXPORT
bool ritual_get_18QTextureFileReader7checked(QTextureFileReader *self) {
  return self->checked;
}

//  writes the data member bool QTextureFileReader::checked
extern "C" Q_DECL_EXPORT
void ritual_set_18QTextureFileReader7checked(
    QTextureFileReader *self,
    bool value) {
  self->checked = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QTextureFileReader, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextureFileReader() {
  return new QMetaType(QMetaType::fromType<QTextureFileReader>());
}
