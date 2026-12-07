//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendertexturedata_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendertexturedata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtCore/qsize.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/private/qssgrenderbasetypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRenderTextureData::QSSGRenderTextureData()
extern "C" Q_DECL_EXPORT
QSSGRenderTextureData *ritual_ZN21QSSGRenderTextureDataC1Ev() {
  return new QSSGRenderTextureData();
}

//  QSSGRenderTextureData::~QSSGRenderTextureData()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSSGRenderTextureDataD1Ev(QSSGRenderTextureData *self) {
  delete self;
}

//  const QByteArray &QSSGRenderTextureData::textureData() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK21QSSGRenderTextureData11textureDataEv(
    const QSSGRenderTextureData *self) {
  return new QByteArray(self->textureData());
}

//  void QSSGRenderTextureData::setTextureData(const QByteArray &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSSGRenderTextureData14setTextureDataERK10QByteArray(
    QSSGRenderTextureData *self,
    const QByteArray *data) {
  self->setTextureData(*data);
}

//  QSize QSSGRenderTextureData::size() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK21QSSGRenderTextureData4sizeEv(
    const QSSGRenderTextureData *self) {
  return new QSize(self->size());
}

//  void QSSGRenderTextureData::setSize(const QSize &size)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSSGRenderTextureData7setSizeERK5QSize(
    QSSGRenderTextureData *self,
    const QSize *size) {
  self->setSize(*size);
}

//  int QSSGRenderTextureData::depth() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK21QSSGRenderTextureData5depthEv(
    const QSSGRenderTextureData *self) {
  return self->depth();
}

//  void QSSGRenderTextureData::setDepth(int depth)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSSGRenderTextureData8setDepthEi(
    QSSGRenderTextureData *self,
    int depth) {
  self->setDepth(depth);
}

//  QSSGRenderTextureFormat QSSGRenderTextureData::format() const
extern "C" Q_DECL_EXPORT
QSSGRenderTextureFormat *ritual_ZNK21QSSGRenderTextureData6formatEv(
    const QSSGRenderTextureData *self) {
  return new QSSGRenderTextureFormat(self->format());
}

//  void QSSGRenderTextureData::setFormat(QSSGRenderTextureFormat format)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSSGRenderTextureData9setFormatE23QSSGRenderTextureFormat(
    QSSGRenderTextureData *self,
    const QSSGRenderTextureFormat *format) {
  self->setFormat(*format);
}

//  bool QSSGRenderTextureData::hasTransparency() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QSSGRenderTextureData15hasTransparencyEv(
    const QSSGRenderTextureData *self) {
  return self->hasTransparency();
}

//  void QSSGRenderTextureData::setHasTransparency(bool hasTransparency)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSSGRenderTextureData18setHasTransparencyEb(
    QSSGRenderTextureData *self,
    bool hasTransparency) {
  self->setHasTransparency(hasTransparency);
}

//  quint32 QSSGRenderTextureData::version() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK21QSSGRenderTextureData7versionEv(
    const QSSGRenderTextureData *self) {
  return self->version();
}

//  QSSGRenderTextureData::QSSGRenderTextureData(QSSGRenderGraphObject::Type
//      inType)
extern "C" Q_DECL_EXPORT
QSSGRenderTextureData *ritual_ZN21QSSGRenderTextureDataC1EN21QSSGRenderGraphObject4TypeE(
    QSSGRenderGraphObject::Type inType) {
  return new QSSGRenderTextureData(inType);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  reads the data member QString QSSGRenderTextureData::debugObjectName
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QSSGRenderTextureData15debugObjectName(
    QSSGRenderTextureData *self) {
  return new QString(self->debugObjectName);
}

//  writes the data member QString QSSGRenderTextureData::debugObjectName
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRenderTextureData15debugObjectName(
    QSSGRenderTextureData *self,
    const QString *value) {
  self->debugObjectName = *value;
}

//  reads the data member QByteArray QSSGRenderTextureData::m_textureData
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_21QSSGRenderTextureData13m_textureData(
    QSSGRenderTextureData *self) {
  return &self->m_textureData;
}

//  writes the data member QByteArray QSSGRenderTextureData::m_textureData
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRenderTextureData13m_textureData(
    QSSGRenderTextureData *self,
    const QByteArray *value) {
  self->m_textureData = *value;
}

//  reads the data member QSize QSSGRenderTextureData::m_size
extern "C" Q_DECL_EXPORT
QSize *ritual_get_21QSSGRenderTextureData6m_size(
    QSSGRenderTextureData *self) {
  return &self->m_size;
}

//  writes the data member QSize QSSGRenderTextureData::m_size
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRenderTextureData6m_size(
    QSSGRenderTextureData *self,
    const QSize *value) {
  self->m_size = *value;
}

//  reads the data member int QSSGRenderTextureData::m_depth
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRenderTextureData7m_depth(QSSGRenderTextureData *self) {
  return self->m_depth;
}

//  writes the data member int QSSGRenderTextureData::m_depth
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRenderTextureData7m_depth(
    QSSGRenderTextureData *self,
    int value) {
  self->m_depth = value;
}

//  reads the data member quint32 QSSGRenderTextureData::m_textureDataVersion
extern "C" Q_DECL_EXPORT
quint32 ritual_get_21QSSGRenderTextureData20m_textureDataVersion(
    QSSGRenderTextureData *self) {
  return self->m_textureDataVersion;
}

//  writes the data member quint32
//      QSSGRenderTextureData::m_textureDataVersion
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRenderTextureData20m_textureDataVersion(
    QSSGRenderTextureData *self,
    quint32 value) {
  self->m_textureDataVersion = value;
}

//  reads the data member QSSGRenderTextureFormat
//      QSSGRenderTextureData::m_format
extern "C" Q_DECL_EXPORT
QSSGRenderTextureFormat *ritual_get_21QSSGRenderTextureData8m_format(
    QSSGRenderTextureData *self) {
  return &self->m_format;
}

//  writes the data member QSSGRenderTextureFormat
//      QSSGRenderTextureData::m_format
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRenderTextureData8m_format(
    QSSGRenderTextureData *self,
    const QSSGRenderTextureFormat *value) {
  self->m_format = *value;
}

//  reads the data member bool QSSGRenderTextureData::m_hasTransparency
extern "C" Q_DECL_EXPORT
bool ritual_get_21QSSGRenderTextureData17m_hasTransparency(
    QSSGRenderTextureData *self) {
  return self->m_hasTransparency;
}

//  writes the data member bool QSSGRenderTextureData::m_hasTransparency
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRenderTextureData17m_hasTransparency(
    QSSGRenderTextureData *self,
    bool value) {
  self->m_hasTransparency = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderTextureData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderTextureData() {
  return new QMetaType(QMetaType::fromType<QSSGRenderTextureData>());
}
