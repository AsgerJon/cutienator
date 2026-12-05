//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qxmlstream_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/qglobal.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/6.12.0/QtCore/private/qxmlstream_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtCore/QByteArray>
#include <QtCore/QStringDecoder>

//  QXmlStreamReaderPrivate::BufferAndEncoding::BufferAndEncoding()
extern "C" Q_DECL_EXPORT
QXmlStreamReaderPrivate::BufferAndEncoding *ritual_ZN23QXmlStreamReaderPrivate17BufferAndEncodingC1Ev() {
  return new QXmlStreamReaderPrivate::BufferAndEncoding();
}

//  QXmlStreamReaderPrivate::BufferAndEncoding::BufferAndEncoding(const
//      QByteArray &b, QStringDecoder::Encoding e)
extern "C" Q_DECL_EXPORT
QXmlStreamReaderPrivate::BufferAndEncoding *ritual_ZN23QXmlStreamReaderPrivate17BufferAndEncodingC1ERK10QByteArrayN16QStringConverter8EncodingE(
    const QByteArray *b,
    const QStringDecoder::Encoding *e) {
  return new QXmlStreamReaderPrivate::BufferAndEncoding(*b, *e);
}

//  QXmlStreamReaderPrivate::BufferAndEncoding::~BufferAndEncoding()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlStreamReaderPrivate17BufferAndEncodingD1Ev(
    QXmlStreamReaderPrivate::BufferAndEncoding *self) {
  delete self;
}

#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
#include <QtCore/qlist.h>

//  QXmlStreamReaderPrivate::BufferAndEncoding::BufferAndEncoding(const
//      QXmlStreamReaderPrivate::BufferAndEncoding &other)
extern "C" Q_DECL_EXPORT
QXmlStreamReaderPrivate::BufferAndEncoding *ritual_ZN23QXmlStreamReaderPrivate17BufferAndEncodingC1ERKS0_(
    const QXmlStreamReaderPrivate::BufferAndEncoding *other) {
  return new QXmlStreamReaderPrivate::BufferAndEncoding(*other);
}

//  reads the data member QByteArray
//      QXmlStreamReaderPrivate::BufferAndEncoding::buffer
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_23QXmlStreamReaderPrivate17BufferAndEncoding6buffer(
    QXmlStreamReaderPrivate::BufferAndEncoding *self) {
  return &self->buffer;
}

//  writes the data member QByteArray
//      QXmlStreamReaderPrivate::BufferAndEncoding::buffer
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate17BufferAndEncoding6buffer(
    QXmlStreamReaderPrivate::BufferAndEncoding *self,
    const QByteArray *value) {
  self->buffer = *value;
}

//  QList<QXmlStreamReaderPrivate::BufferAndEncoding>::QList()
extern "C" Q_DECL_EXPORT
QList<QXmlStreamReaderPrivate::BufferAndEncoding> *ritual_list_make_QXmlStreamReaderPrivate__BufferAndEncoding() {
  return new QList<QXmlStreamReaderPrivate::BufferAndEncoding>();
}

//  void QList<QXmlStreamReaderPrivate::BufferAndEncoding>::append(const
//      QXmlStreamReaderPrivate::BufferAndEncoding &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QXmlStreamReaderPrivate__BufferAndEncoding(
    QList<QXmlStreamReaderPrivate::BufferAndEncoding> *self,
    const QXmlStreamReaderPrivate::BufferAndEncoding *element) {
  self->append(*element);
}

//  qsizetype QList<QXmlStreamReaderPrivate::BufferAndEncoding>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QXmlStreamReaderPrivate__BufferAndEncoding(
    const QList<QXmlStreamReaderPrivate::BufferAndEncoding> *self) {
  return self->size();
}

//  const QXmlStreamReaderPrivate::BufferAndEncoding
//      &QList<QXmlStreamReaderPrivate::BufferAndEncoding>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QXmlStreamReaderPrivate::BufferAndEncoding *ritual_list_at_QXmlStreamReaderPrivate__BufferAndEncoding(
    const QList<QXmlStreamReaderPrivate::BufferAndEncoding> *self,
    long long index) {
  return new QXmlStreamReaderPrivate::BufferAndEncoding(self->at(index));
}

//  QList<QXmlStreamReaderPrivate::BufferAndEncoding>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QXmlStreamReaderPrivate__BufferAndEncoding(
    QList<QXmlStreamReaderPrivate::BufferAndEncoding> *self) {
  delete self;
}

#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)

//  reads the data member QStringDecoder::Encoding
//      QXmlStreamReaderPrivate::BufferAndEncoding::encoding
extern "C" Q_DECL_EXPORT
QStringDecoder::Encoding ritual_get_23QXmlStreamReaderPrivate17BufferAndEncoding8encoding(
    QXmlStreamReaderPrivate::BufferAndEncoding *self) {
  return self->encoding;
}

//  writes the data member QStringDecoder::Encoding
//      QXmlStreamReaderPrivate::BufferAndEncoding::encoding
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlStreamReaderPrivate17BufferAndEncoding8encoding(
    QXmlStreamReaderPrivate::BufferAndEncoding *self,
    QStringDecoder::Encoding value) {
  self->encoding = value;
}

#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)
