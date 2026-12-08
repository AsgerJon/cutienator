//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qshader.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qshader.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>

//  QShaderCode::QShaderCode()
extern "C" Q_DECL_EXPORT
QShaderCode *ritual_ZN11QShaderCodeC1Ev() {
  return new QShaderCode();
}

//  QShaderCode::QShaderCode(const QByteArray &code, const QByteArray &entry)
extern "C" Q_DECL_EXPORT
QShaderCode *ritual_ZN11QShaderCodeC1ERK10QByteArrayS2_(
    const QByteArray *code,
    const QByteArray *entry) {
  return new QShaderCode(*code, *entry);
}

//  QByteArray QShaderCode::shader() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK11QShaderCode6shaderEv(const QShaderCode *self) {
  return new QByteArray(self->shader());
}

//  void QShaderCode::setShader(const QByteArray &code)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QShaderCode9setShaderERK10QByteArray(
    QShaderCode *self,
    const QByteArray *code) {
  self->setShader(*code);
}

//  QByteArray QShaderCode::entryPoint() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK11QShaderCode10entryPointEv(const QShaderCode *self) {
  return new QByteArray(self->entryPoint());
}

//  void QShaderCode::setEntryPoint(const QByteArray &entry)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QShaderCode13setEntryPointERK10QByteArray(
    QShaderCode *self,
    const QByteArray *entry) {
  self->setEntryPoint(*entry);
}

//  QShaderCode::~QShaderCode()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QShaderCodeD1Ev(QShaderCode *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QShaderCode::QShaderCode(const QShaderCode &other)
extern "C" Q_DECL_EXPORT
QShaderCode *ritual_ZN11QShaderCodeC1ERKS_(const QShaderCode *other) {
  return new QShaderCode(*other);
}

//  reads the data member QByteArray QShaderCode::m_shader
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_11QShaderCode8m_shader(QShaderCode *self) {
  return &self->m_shader;
}

//  writes the data member QByteArray QShaderCode::m_shader
extern "C" Q_DECL_EXPORT
void ritual_set_11QShaderCode8m_shader(
    QShaderCode *self,
    const QByteArray *value) {
  self->m_shader = *value;
}

//  reads the data member QByteArray QShaderCode::m_entryPoint
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_11QShaderCode12m_entryPoint(QShaderCode *self) {
  return &self->m_entryPoint;
}

//  writes the data member QByteArray QShaderCode::m_entryPoint
extern "C" Q_DECL_EXPORT
void ritual_set_11QShaderCode12m_entryPoint(
    QShaderCode *self,
    const QByteArray *value) {
  self->m_entryPoint = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  QMap<QShaderKey, QShaderCode>: QMap<QShaderKey, QShaderCode>()
extern "C" Q_DECL_EXPORT
QMap<QShaderKey, QShaderCode> *ritual_map_make_QMap_QShaderKey_QShaderCode() {
  return new QMap<QShaderKey, QShaderCode>();
}

//  QMap<QShaderKey, QShaderCode>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QMap_QShaderKey_QShaderCode(
    QMap<QShaderKey, QShaderCode> *self,
    const QShaderKey *key,
    const QShaderCode *value) {
  self->insert(*key, *value);
}

//  QMap<QShaderKey, QShaderCode>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QMap_QShaderKey_QShaderCode(
    const QMap<QShaderKey, QShaderCode> *self) {
  return self->size();
}

//  QMap<QShaderKey, QShaderCode>: the key at a place
extern "C" Q_DECL_EXPORT
QShaderKey *ritual_map_key_QMap_QShaderKey_QShaderCode(
    const QMap<QShaderKey, QShaderCode> *self,
    long long index) {
  return new QShaderKey(*std::next(self->keyBegin(), index));
}

//  QMap<QShaderKey, QShaderCode>: the value at a place
extern "C" Q_DECL_EXPORT
QShaderCode *ritual_map_value_QMap_QShaderKey_QShaderCode(
    const QMap<QShaderKey, QShaderCode> *self,
    long long index) {
  return new QShaderCode(*std::next(self->constBegin(), index));
}

//  QMap<QShaderKey, QShaderCode>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QMap_QShaderKey_QShaderCode(
    const QMap<QShaderKey, QShaderCode> *self,
    const QShaderKey *key) {
  return self->contains(*key);
}

//  QMap<QShaderKey, QShaderCode>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QShaderCode *ritual_map_get_QMap_QShaderKey_QShaderCode(
    const QMap<QShaderKey, QShaderCode> *self,
    const QShaderKey *key) {
  return new QShaderCode(self->value(*key));
}

//  QMap<QShaderKey, QShaderCode>: ~QMap()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QMap_QShaderKey_QShaderCode(
    QMap<QShaderKey, QShaderCode> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QShaderCode, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QShaderCode() {
  return new QMetaType(QMetaType::fromType<QShaderCode>());
}

//  the QMetaType of QMap<QShaderKey, QShaderCode>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QMap_QShaderKey_QShaderCode() {
  return new QMetaType(QMetaType::fromType<QMap<QShaderKey, QShaderCode>>());
}

//  the QMetaAssociation of QMap<QShaderKey, QShaderCode>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QMap_QShaderKey_QShaderCode() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QMap<QShaderKey, QShaderCode>>());
}
