//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssglightmapio_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssglightmapio_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <QtCore/QSharedPointer>
#include <QtCore/QString>

//  QSSGLightmapWriter::~QSSGLightmapWriter()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSSGLightmapWriterD1Ev(QSSGLightmapWriter *self) {
  delete self;
}

//  QSharedPointer<QSSGLightmapWriter> QSSGLightmapWriter::open(const
//      QSharedPointer<QIODevice> &stream)
extern "C" Q_DECL_EXPORT
QSharedPointer<QSSGLightmapWriter> *ritual_ZN18QSSGLightmapWriter4openERK14QSharedPointerI9QIODeviceE(
    const QSharedPointer<QIODevice> *stream) {
  return new QSharedPointer<QSSGLightmapWriter>(
      QSSGLightmapWriter::open(
          *stream));
}

//  QSharedPointer<QSSGLightmapWriter> QSSGLightmapWriter::open(const QString
//      &path)
extern "C" Q_DECL_EXPORT
QSharedPointer<QSSGLightmapWriter> *ritual_ZN18QSSGLightmapWriter4openERK7QString(
    const QString *path) {
  return new QSharedPointer<QSSGLightmapWriter>(
      QSSGLightmapWriter::open(
          *path));
}

//  bool QSSGLightmapWriter::writeF32Image(const QString &key,
//      QSSGLightmapIODataTag tag, const QByteArray &imageFP32)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QSSGLightmapWriter13writeF32ImageERK7QString21QSSGLightmapIODataTagRK10QByteArray(
    QSSGLightmapWriter *self,
    const QString *key,
    QSSGLightmapIODataTag tag,
    const QByteArray *imageFP32) {
  return self->writeF32Image(*key, tag, *imageFP32);
}

//  bool QSSGLightmapWriter::writeU32Image(const QString &key,
//      QSSGLightmapIODataTag tag, const QByteArray &imageU32)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QSSGLightmapWriter13writeU32ImageERK7QString21QSSGLightmapIODataTagRK10QByteArray(
    QSSGLightmapWriter *self,
    const QString *key,
    QSSGLightmapIODataTag tag,
    const QByteArray *imageU32) {
  return self->writeU32Image(*key, tag, *imageU32);
}

//  bool QSSGLightmapWriter::writeData(const QString &key,
//      QSSGLightmapIODataTag tag, const QByteArray &buffer)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QSSGLightmapWriter9writeDataERK7QString21QSSGLightmapIODataTagRK10QByteArray(
    QSSGLightmapWriter *self,
    const QString *key,
    QSSGLightmapIODataTag tag,
    const QByteArray *buffer) {
  return self->writeData(*key, tag, *buffer);
}

//  bool QSSGLightmapWriter::writeMap(const QString &key,
//      QSSGLightmapIODataTag tag, const QVariantMap &data)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QSSGLightmapWriter8writeMapERK7QString21QSSGLightmapIODataTagRK4QMapIS0_8QVariantE(
    QSSGLightmapWriter *self,
    const QString *key,
    QSSGLightmapIODataTag tag,
    const QMap<QString, QVariant> *data) {
  return self->writeMap(*key, tag, *data);
}

//  bool QSSGLightmapWriter::close() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QSSGLightmapWriter5closeEv(const QSSGLightmapWriter *self) {
  return self->close();
}

//  QSSGLightmapWriter::QSSGLightmapWriter()
extern "C" Q_DECL_EXPORT
QSSGLightmapWriter *ritual_ZN18QSSGLightmapWriterC1Ev() {
  return new QSSGLightmapWriter();
}

//  a QSharedPointer<QSSGLightmapWriter> a ritual of QSSGLightmapWriter gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QSSGLightmapWriter__QSharedPointer_QSSGLightmapWriter(
    QSharedPointer<QSSGLightmapWriter> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member struct QSSGLightmapIOPrivate *
//      QSSGLightmapWriter::d
extern "C" Q_DECL_EXPORT
struct QSSGLightmapIOPrivate *ritual_get_18QSSGLightmapWriter1d(
    QSSGLightmapWriter *self) {
  return self->d;
}

//  writes the data member struct QSSGLightmapIOPrivate *
//      QSSGLightmapWriter::d
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGLightmapWriter1d(
    QSSGLightmapWriter *self,
    struct QSSGLightmapIOPrivate *value) {
  self->d = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qiodevice.h>

//  a QSharedPointer<QSSGLightmapWriter> Python holds (get)
extern "C" Q_DECL_EXPORT
QSSGLightmapWriter *ritual_get_QSSGLightmapWriter__qsp_QSSGLightmapWriter(
    QSharedPointer<QSSGLightmapWriter> *self) {
  return self->get();
}

//  a QSharedPointer<QSSGLightmapWriter> Python holds (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<QSSGLightmapWriter> *ritual_share_QSSGLightmapWriter__qsp_QSSGLightmapWriter(
    QSSGLightmapWriter *self) {
  return new QSharedPointer<QSSGLightmapWriter>(self);
}

//  a QSharedPointer<QSSGLightmapWriter> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QSSGLightmapWriter__qsp_QSSGLightmapWriter(
    QSharedPointer<QSSGLightmapWriter> *self) {
  delete self;
}

//  a QSharedPointer<QIODevice> Python holds (get)
extern "C" Q_DECL_EXPORT
QIODevice *ritual_get_QSSGLightmapWriter__qsp_QIODevice(
    QSharedPointer<QIODevice> *self) {
  return self->get();
}

//  a QSharedPointer<QIODevice> Python holds (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<QIODevice> *ritual_share_QSSGLightmapWriter__qsp_QIODevice(
    QIODevice *self) {
  return new QSharedPointer<QIODevice>(self);
}

//  a QSharedPointer<QIODevice> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QSSGLightmapWriter__qsp_QIODevice(
    QSharedPointer<QIODevice> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGLightmapWriter, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGLightmapWriter() {
  return new QMetaType(QMetaType::fromType<QSSGLightmapWriter>());
}
