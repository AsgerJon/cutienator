//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qshaderformat_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qshaderformat_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qversionnumber.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  Qt3DRender::QShaderFormat::QShaderFormat()
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderFormat *ritual_ZN10Qt3DRender13QShaderFormatC1Ev() {
  return new Qt3DRender::QShaderFormat();
}

//  Api Qt3DRender::QShaderFormat::api() const
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderFormat::Api ritual_ZNK10Qt3DRender13QShaderFormat3apiEv(
    const Qt3DRender::QShaderFormat *self) {
  return self->api();
}

//  void Qt3DRender::QShaderFormat::setApi(Api api)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender13QShaderFormat6setApiENS0_3ApiE(
    Qt3DRender::QShaderFormat *self,
    Qt3DRender::QShaderFormat::Api api) {
  self->setApi(api);
}

//  QVersionNumber Qt3DRender::QShaderFormat::version() const
extern "C" Q_DECL_EXPORT
QVersionNumber *ritual_ZNK10Qt3DRender13QShaderFormat7versionEv(
    const Qt3DRender::QShaderFormat *self) {
  return new QVersionNumber(self->version());
}

//  void Qt3DRender::QShaderFormat::setVersion(const QVersionNumber &version)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender13QShaderFormat10setVersionERK14QVersionNumber(
    Qt3DRender::QShaderFormat *self,
    const QVersionNumber *version) {
  self->setVersion(*version);
}

//  QStringList Qt3DRender::QShaderFormat::extensions() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK10Qt3DRender13QShaderFormat10extensionsEv(
    const Qt3DRender::QShaderFormat *self) {
  return new QList<QString>(self->extensions());
}

//  void Qt3DRender::QShaderFormat::setExtensions(const QStringList
//      &extensions)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender13QShaderFormat13setExtensionsERK5QListI7QStringE(
    Qt3DRender::QShaderFormat *self,
    const QList<QString> *extensions) {
  self->setExtensions(*extensions);
}

//  QString Qt3DRender::QShaderFormat::vendor() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK10Qt3DRender13QShaderFormat6vendorEv(
    const Qt3DRender::QShaderFormat *self) {
  return new QString(self->vendor());
}

//  void Qt3DRender::QShaderFormat::setVendor(const QString &vendor)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender13QShaderFormat9setVendorERK7QString(
    Qt3DRender::QShaderFormat *self,
    const QString *vendor) {
  self->setVendor(*vendor);
}

//  bool Qt3DRender::QShaderFormat::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender13QShaderFormat7isValidEv(
    const Qt3DRender::QShaderFormat *self) {
  return self->isValid();
}

//  bool Qt3DRender::QShaderFormat::supports(const QShaderFormat &other)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender13QShaderFormat8supportsERKS0_(
    const Qt3DRender::QShaderFormat *self,
    const Qt3DRender::QShaderFormat *other) {
  return self->supports(*other);
}

//  ShaderType Qt3DRender::QShaderFormat::shaderType() const
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderFormat::ShaderType ritual_ZNK10Qt3DRender13QShaderFormat10shaderTypeEv(
    const Qt3DRender::QShaderFormat *self) {
  return self->shaderType();
}

//  void Qt3DRender::QShaderFormat::setShaderType(ShaderType shaderType)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender13QShaderFormat13setShaderTypeENS0_10ShaderTypeE(
    Qt3DRender::QShaderFormat *self,
    Qt3DRender::QShaderFormat::ShaderType shaderType) {
  self->setShaderType(shaderType);
}

//  Qt3DRender::QShaderFormat::~QShaderFormat()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender13QShaderFormatD1Ev(
    Qt3DRender::QShaderFormat *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DRender::QShaderFormat::QShaderFormat(const Qt3DRender::QShaderFormat
//      &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderFormat *ritual_ZN10Qt3DRender13QShaderFormatC1ERKS0_(
    const Qt3DRender::QShaderFormat *other) {
  return new Qt3DRender::QShaderFormat(*other);
}

//  reads the data member Api Qt3DRender::QShaderFormat::m_api
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderFormat::Api ritual_get_10Qt3DRender13QShaderFormat5m_api(
    Qt3DRender::QShaderFormat *self) {
  return self->m_api;
}

//  writes the data member Api Qt3DRender::QShaderFormat::m_api
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender13QShaderFormat5m_api(
    Qt3DRender::QShaderFormat *self,
    Qt3DRender::QShaderFormat::Api value) {
  self->m_api = value;
}

//  reads the data member QVersionNumber Qt3DRender::QShaderFormat::m_version
extern "C" Q_DECL_EXPORT
QVersionNumber *ritual_get_10Qt3DRender13QShaderFormat9m_version(
    Qt3DRender::QShaderFormat *self) {
  return &self->m_version;
}

//  writes the data member QVersionNumber
//      Qt3DRender::QShaderFormat::m_version
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender13QShaderFormat9m_version(
    Qt3DRender::QShaderFormat *self,
    const QVersionNumber *value) {
  self->m_version = *value;
}

//  reads the data member QStringList Qt3DRender::QShaderFormat::m_extensions
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_10Qt3DRender13QShaderFormat12m_extensions(
    Qt3DRender::QShaderFormat *self) {
  return &self->m_extensions;
}

//  writes the data member QStringList
//      Qt3DRender::QShaderFormat::m_extensions
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender13QShaderFormat12m_extensions(
    Qt3DRender::QShaderFormat *self,
    const QList<QString> *value) {
  self->m_extensions = *value;
}

//  reads the data member QString Qt3DRender::QShaderFormat::m_vendor
extern "C" Q_DECL_EXPORT
QString *ritual_get_10Qt3DRender13QShaderFormat8m_vendor(
    Qt3DRender::QShaderFormat *self) {
  return new QString(self->m_vendor);
}

//  writes the data member QString Qt3DRender::QShaderFormat::m_vendor
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender13QShaderFormat8m_vendor(
    Qt3DRender::QShaderFormat *self,
    const QString *value) {
  self->m_vendor = *value;
}

//  reads the data member ShaderType Qt3DRender::QShaderFormat::m_shaderType
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderFormat::ShaderType ritual_get_10Qt3DRender13QShaderFormat12m_shaderType(
    Qt3DRender::QShaderFormat *self) {
  return self->m_shaderType;
}

//  writes the data member ShaderType Qt3DRender::QShaderFormat::m_shaderType
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender13QShaderFormat12m_shaderType(
    Qt3DRender::QShaderFormat *self,
    Qt3DRender::QShaderFormat::ShaderType value) {
  self->m_shaderType = value;
}

//  QList<Qt3DRender::QShaderFormat>::QList()
extern "C" Q_DECL_EXPORT
QList<Qt3DRender::QShaderFormat> *ritual_list_make_Qt3DRender__QShaderFormat() {
  return new QList<Qt3DRender::QShaderFormat>();
}

//  void QList<Qt3DRender::QShaderFormat>::append(const
//      Qt3DRender::QShaderFormat &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Qt3DRender__QShaderFormat(
    QList<Qt3DRender::QShaderFormat> *self,
    const Qt3DRender::QShaderFormat *element) {
  self->append(*element);
}

//  qsizetype QList<Qt3DRender::QShaderFormat>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Qt3DRender__QShaderFormat(
    const QList<Qt3DRender::QShaderFormat> *self) {
  return self->size();
}

//  const Qt3DRender::QShaderFormat
//      &QList<Qt3DRender::QShaderFormat>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderFormat *ritual_list_at_Qt3DRender__QShaderFormat(
    const QList<Qt3DRender::QShaderFormat> *self,
    long long index) {
  return new Qt3DRender::QShaderFormat(self->at(index));
}

//  QList<Qt3DRender::QShaderFormat>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Qt3DRender__QShaderFormat(
    QList<Qt3DRender::QShaderFormat> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QShaderFormat, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QShaderFormat() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QShaderFormat>());
}

//  the QMetaType of QList<Qt3DRender::QShaderFormat>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Qt3DRender__QShaderFormat() {
  return new QMetaType(QMetaType::fromType<QList<Qt3DRender::QShaderFormat>>());
}

//  the QMetaSequence of QList<Qt3DRender::QShaderFormat>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Qt3DRender__QShaderFormat() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Qt3DRender::QShaderFormat>>());
}
