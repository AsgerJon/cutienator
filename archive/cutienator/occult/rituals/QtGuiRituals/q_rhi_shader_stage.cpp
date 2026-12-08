//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi.h>
#include <QtGui/rhi/qshader.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiShaderStage::QRhiShaderStage()
extern "C" Q_DECL_EXPORT
QRhiShaderStage *ritual_ZN15QRhiShaderStageC1Ev() {
  return new QRhiShaderStage();
}

//  QRhiShaderStage::QRhiShaderStage(Type type, const QShader &shader,
//      QShader::Variant v)
extern "C" Q_DECL_EXPORT
QRhiShaderStage *ritual_ZN15QRhiShaderStageC1ENS_4TypeERK7QShaderNS1_7VariantE(
    QRhiShaderStage::Type type,
    const QShader *shader,
    QShader::Variant v) {
  return new QRhiShaderStage(type, *shader, v);
}

//  Type QRhiShaderStage::type() const
extern "C" Q_DECL_EXPORT
QRhiShaderStage::Type ritual_ZNK15QRhiShaderStage4typeEv(
    const QRhiShaderStage *self) {
  return self->type();
}

//  void QRhiShaderStage::setType(Type t)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QRhiShaderStage7setTypeENS_4TypeE(
    QRhiShaderStage *self,
    QRhiShaderStage::Type t) {
  self->setType(t);
}

//  QShader QRhiShaderStage::shader() const
extern "C" Q_DECL_EXPORT
QShader *ritual_ZNK15QRhiShaderStage6shaderEv(const QRhiShaderStage *self) {
  return new QShader(self->shader());
}

//  void QRhiShaderStage::setShader(const QShader &s)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QRhiShaderStage9setShaderERK7QShader(
    QRhiShaderStage *self,
    const QShader *s) {
  self->setShader(*s);
}

//  QShader::Variant QRhiShaderStage::shaderVariant() const
extern "C" Q_DECL_EXPORT
QShader::Variant ritual_ZNK15QRhiShaderStage13shaderVariantEv(
    const QRhiShaderStage *self) {
  return self->shaderVariant();
}

//  void QRhiShaderStage::setShaderVariant(QShader::Variant v)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QRhiShaderStage16setShaderVariantEN7QShader7VariantE(
    QRhiShaderStage *self,
    QShader::Variant v) {
  self->setShaderVariant(v);
}

//  bool operator==(const QRhiShaderStage &a, const QRhiShaderStage &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK15QRhiShaderStageS1_(
    const QRhiShaderStage *a,
    const QRhiShaderStage *b) {
  return operator==(*a, *b);
}

//  bool operator!=(const QRhiShaderStage &a, const QRhiShaderStage &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK15QRhiShaderStageS1_(
    const QRhiShaderStage *a,
    const QRhiShaderStage *b) {
  return operator!=(*a, *b);
}

//  QRhiShaderStage::~QRhiShaderStage()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QRhiShaderStageD1Ev(QRhiShaderStage *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QRhiShaderStage::QRhiShaderStage(const QRhiShaderStage &other)
extern "C" Q_DECL_EXPORT
QRhiShaderStage *ritual_ZN15QRhiShaderStageC1ERKS_(
    const QRhiShaderStage *other) {
  return new QRhiShaderStage(*other);
}

//  reads the data member Type QRhiShaderStage::m_type
extern "C" Q_DECL_EXPORT
QRhiShaderStage::Type ritual_get_15QRhiShaderStage6m_type(
    QRhiShaderStage *self) {
  return self->m_type;
}

//  writes the data member Type QRhiShaderStage::m_type
extern "C" Q_DECL_EXPORT
void ritual_set_15QRhiShaderStage6m_type(
    QRhiShaderStage *self,
    QRhiShaderStage::Type value) {
  self->m_type = value;
}

//  reads the data member QShader QRhiShaderStage::m_shader
extern "C" Q_DECL_EXPORT
QShader *ritual_get_15QRhiShaderStage8m_shader(QRhiShaderStage *self) {
  return &self->m_shader;
}

//  writes the data member QShader QRhiShaderStage::m_shader
extern "C" Q_DECL_EXPORT
void ritual_set_15QRhiShaderStage8m_shader(
    QRhiShaderStage *self,
    const QShader *value) {
  self->m_shader = *value;
}

//  reads the data member QShader::Variant QRhiShaderStage::m_shaderVariant
extern "C" Q_DECL_EXPORT
QShader::Variant ritual_get_15QRhiShaderStage15m_shaderVariant(
    QRhiShaderStage *self) {
  return self->m_shaderVariant;
}

//  writes the data member QShader::Variant QRhiShaderStage::m_shaderVariant
extern "C" Q_DECL_EXPORT
void ritual_set_15QRhiShaderStage15m_shaderVariant(
    QRhiShaderStage *self,
    QShader::Variant value) {
  self->m_shaderVariant = value;
}

//  QList<QRhiShaderStage>::QList()
extern "C" Q_DECL_EXPORT
QList<QRhiShaderStage> *ritual_list_make_QRhiShaderStage() {
  return new QList<QRhiShaderStage>();
}

//  void QList<QRhiShaderStage>::append(const QRhiShaderStage &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QRhiShaderStage(
    QList<QRhiShaderStage> *self,
    const QRhiShaderStage *element) {
  self->append(*element);
}

//  qsizetype QList<QRhiShaderStage>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QRhiShaderStage(
    const QList<QRhiShaderStage> *self) {
  return self->size();
}

//  const QRhiShaderStage &QList<QRhiShaderStage>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QRhiShaderStage *ritual_list_at_QRhiShaderStage(
    const QList<QRhiShaderStage> *self,
    long long index) {
  return new QRhiShaderStage(self->at(index));
}

//  QList<QRhiShaderStage>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QRhiShaderStage(QList<QRhiShaderStage> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRhiShaderStage, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiShaderStage() {
  return new QMetaType(QMetaType::fromType<QRhiShaderStage>());
}

//  the QMetaType of QList<QRhiShaderStage>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QRhiShaderStage() {
  return new QMetaType(QMetaType::fromType<QList<QRhiShaderStage>>());
}

//  the QMetaSequence of QList<QRhiShaderStage>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QRhiShaderStage() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QRhiShaderStage>>());
}
