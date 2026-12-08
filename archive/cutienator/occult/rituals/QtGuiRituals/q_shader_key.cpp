//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qshader.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qshader.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>

//  QShaderKey::QShaderKey()
extern "C" Q_DECL_EXPORT
QShaderKey *ritual_ZN10QShaderKeyC1Ev() {
  return new QShaderKey();
}

//  QShaderKey::QShaderKey(QShader::Source s, const QShaderVersion &sver,
//      QShader::Variant svar)
extern "C" Q_DECL_EXPORT
QShaderKey *ritual_ZN10QShaderKeyC1EN7QShader6SourceERK14QShaderVersionNS0_7VariantE(
    QShader::Source s,
    const QShaderVersion *sver,
    QShader::Variant svar) {
  return new QShaderKey(s, *sver, svar);
}

//  QShader::Source QShaderKey::source() const
extern "C" Q_DECL_EXPORT
QShader::Source ritual_ZNK10QShaderKey6sourceEv(const QShaderKey *self) {
  return self->source();
}

//  void QShaderKey::setSource(QShader::Source s)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QShaderKey9setSourceEN7QShader6SourceE(
    QShaderKey *self,
    QShader::Source s) {
  self->setSource(s);
}

//  QShaderVersion QShaderKey::sourceVersion() const
extern "C" Q_DECL_EXPORT
QShaderVersion *ritual_ZNK10QShaderKey13sourceVersionEv(
    const QShaderKey *self) {
  return new QShaderVersion(self->sourceVersion());
}

//  void QShaderKey::setSourceVersion(const QShaderVersion &sver)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QShaderKey16setSourceVersionERK14QShaderVersion(
    QShaderKey *self,
    const QShaderVersion *sver) {
  self->setSourceVersion(*sver);
}

//  QShader::Variant QShaderKey::sourceVariant() const
extern "C" Q_DECL_EXPORT
QShader::Variant ritual_ZNK10QShaderKey13sourceVariantEv(
    const QShaderKey *self) {
  return self->sourceVariant();
}

//  void QShaderKey::setSourceVariant(QShader::Variant svar)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QShaderKey16setSourceVariantEN7QShader7VariantE(
    QShaderKey *self,
    QShader::Variant svar) {
  self->setSourceVariant(svar);
}

//  QShaderKey::~QShaderKey()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QShaderKeyD1Ev(QShaderKey *self) {
  delete self;
}

//  QList<QShaderKey>::QList()
extern "C" Q_DECL_EXPORT
QList<QShaderKey> *ritual_list_make_QShaderKey() {
  return new QList<QShaderKey>();
}

//  void QList<QShaderKey>::append(const QShaderKey &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QShaderKey(
    QList<QShaderKey> *self,
    const QShaderKey *element) {
  self->append(*element);
}

//  qsizetype QList<QShaderKey>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QShaderKey(const QList<QShaderKey> *self) {
  return self->size();
}

//  const QShaderKey &QList<QShaderKey>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QShaderKey *ritual_list_at_QShaderKey(
    const QList<QShaderKey> *self,
    long long index) {
  return new QShaderKey(self->at(index));
}

//  QList<QShaderKey>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QShaderKey(QList<QShaderKey> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QShaderKey::QShaderKey(const QShaderKey &other)
extern "C" Q_DECL_EXPORT
QShaderKey *ritual_ZN10QShaderKeyC1ERKS_(const QShaderKey *other) {
  return new QShaderKey(*other);
}

//  reads the data member QShader::Source QShaderKey::m_source
extern "C" Q_DECL_EXPORT
QShader::Source ritual_get_10QShaderKey8m_source(QShaderKey *self) {
  return self->m_source;
}

//  writes the data member QShader::Source QShaderKey::m_source
extern "C" Q_DECL_EXPORT
void ritual_set_10QShaderKey8m_source(
    QShaderKey *self,
    QShader::Source value) {
  self->m_source = value;
}

//  reads the data member QShaderVersion QShaderKey::m_sourceVersion
extern "C" Q_DECL_EXPORT
QShaderVersion *ritual_get_10QShaderKey15m_sourceVersion(QShaderKey *self) {
  return &self->m_sourceVersion;
}

//  writes the data member QShaderVersion QShaderKey::m_sourceVersion
extern "C" Q_DECL_EXPORT
void ritual_set_10QShaderKey15m_sourceVersion(
    QShaderKey *self,
    const QShaderVersion *value) {
  self->m_sourceVersion = *value;
}

//  reads the data member QShader::Variant QShaderKey::m_sourceVariant
extern "C" Q_DECL_EXPORT
QShader::Variant ritual_get_10QShaderKey15m_sourceVariant(QShaderKey *self) {
  return self->m_sourceVariant;
}

//  writes the data member QShader::Variant QShaderKey::m_sourceVariant
extern "C" Q_DECL_EXPORT
void ritual_set_10QShaderKey15m_sourceVariant(
    QShaderKey *self,
    QShader::Variant value) {
  self->m_sourceVariant = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QShaderKey, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QShaderKey() {
  return new QMetaType(QMetaType::fromType<QShaderKey>());
}

//  the QMetaType of QList<QShaderKey>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QShaderKey() {
  return new QMetaType(QMetaType::fromType<QList<QShaderKey>>());
}

//  the QMetaSequence of QList<QShaderKey>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QShaderKey() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QShaderKey>>());
}
