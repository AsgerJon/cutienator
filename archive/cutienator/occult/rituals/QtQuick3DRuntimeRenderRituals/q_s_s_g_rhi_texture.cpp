//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrhicontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRhiTexture::~QSSGRhiTexture()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSSGRhiTextureD1Ev(QSSGRhiTexture *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>
#include <QtQuick3DRuntimeRender/ssg/qssgrhicontext.h>

//  QSSGRhiTexture::QSSGRhiTexture()
extern "C" Q_DECL_EXPORT
QSSGRhiTexture *ritual_ZN14QSSGRhiTextureC1Ev() {
  return new QSSGRhiTexture();
}

//  QSSGRhiTexture::QSSGRhiTexture(const QSSGRhiTexture &other)
extern "C" Q_DECL_EXPORT
QSSGRhiTexture *ritual_ZN14QSSGRhiTextureC1ERKS_(
    const QSSGRhiTexture *other) {
  return new QSSGRhiTexture(*other);
}

//  reads the data member QByteArray QSSGRhiTexture::name
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_14QSSGRhiTexture4name(QSSGRhiTexture *self) {
  return &self->name;
}

//  writes the data member QByteArray QSSGRhiTexture::name
extern "C" Q_DECL_EXPORT
void ritual_set_14QSSGRhiTexture4name(
    QSSGRhiTexture *self,
    const QByteArray *value) {
  self->name = *value;
}

//  reads the data member QRhiTexture * QSSGRhiTexture::texture
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_14QSSGRhiTexture7texture(QSSGRhiTexture *self) {
  return self->texture;
}

//  writes the data member QRhiTexture * QSSGRhiTexture::texture
extern "C" Q_DECL_EXPORT
void ritual_set_14QSSGRhiTexture7texture(
    QSSGRhiTexture *self,
    QRhiTexture *value) {
  self->texture = value;
}

//  reads the data member QSSGRhiSamplerDescription
//      QSSGRhiTexture::samplerDesc
extern "C" Q_DECL_EXPORT
QSSGRhiSamplerDescription *ritual_get_14QSSGRhiTexture11samplerDesc(
    QSSGRhiTexture *self) {
  return &self->samplerDesc;
}

//  writes the data member QSSGRhiSamplerDescription
//      QSSGRhiTexture::samplerDesc
extern "C" Q_DECL_EXPORT
void ritual_set_14QSSGRhiTexture11samplerDesc(
    QSSGRhiTexture *self,
    const QSSGRhiSamplerDescription *value) {
  self->samplerDesc = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  QHash<QByteArray, QSSGRhiTexture>: QHash<QByteArray, QSSGRhiTexture>()
extern "C" Q_DECL_EXPORT
QHash<QByteArray, QSSGRhiTexture> *ritual_map_make_QHash_QByteArray_QSSGRhiTexture() {
  return new QHash<QByteArray, QSSGRhiTexture>();
}

//  QHash<QByteArray, QSSGRhiTexture>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QByteArray_QSSGRhiTexture(
    QHash<QByteArray, QSSGRhiTexture> *self,
    const QByteArray *key,
    const QSSGRhiTexture *value) {
  self->insert(*key, *value);
}

//  QHash<QByteArray, QSSGRhiTexture>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QByteArray_QSSGRhiTexture(
    const QHash<QByteArray, QSSGRhiTexture> *self) {
  return self->size();
}

//  QHash<QByteArray, QSSGRhiTexture>: the key at a place
extern "C" Q_DECL_EXPORT
QByteArray *ritual_map_key_QHash_QByteArray_QSSGRhiTexture(
    const QHash<QByteArray, QSSGRhiTexture> *self,
    long long index) {
  return new QByteArray(*std::next(self->keyBegin(), index));
}

//  QHash<QByteArray, QSSGRhiTexture>: the value at a place
extern "C" Q_DECL_EXPORT
QSSGRhiTexture *ritual_map_value_QHash_QByteArray_QSSGRhiTexture(
    const QHash<QByteArray, QSSGRhiTexture> *self,
    long long index) {
  return new QSSGRhiTexture(*std::next(self->constBegin(), index));
}

//  QHash<QByteArray, QSSGRhiTexture>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QByteArray_QSSGRhiTexture(
    const QHash<QByteArray, QSSGRhiTexture> *self,
    const QByteArray *key) {
  return self->contains(*key);
}

//  QHash<QByteArray, QSSGRhiTexture>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QSSGRhiTexture *ritual_map_get_QHash_QByteArray_QSSGRhiTexture(
    const QHash<QByteArray, QSSGRhiTexture> *self,
    const QByteArray *key) {
  return new QSSGRhiTexture(self->value(*key));
}

//  QHash<QByteArray, QSSGRhiTexture>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QByteArray_QSSGRhiTexture(
    QHash<QByteArray, QSSGRhiTexture> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRhiTexture, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRhiTexture() {
  return new QMetaType(QMetaType::fromType<QSSGRhiTexture>());
}

//  the QMetaType of QHash<QByteArray, QSSGRhiTexture>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QByteArray_QSSGRhiTexture() {
  return new QMetaType(QMetaType::fromType<QHash<QByteArray, QSSGRhiTexture>>());
}

//  the QMetaAssociation of QHash<QByteArray, QSSGRhiTexture>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QByteArray_QSSGRhiTexture() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QByteArray, QSSGRhiTexture>>());
}
