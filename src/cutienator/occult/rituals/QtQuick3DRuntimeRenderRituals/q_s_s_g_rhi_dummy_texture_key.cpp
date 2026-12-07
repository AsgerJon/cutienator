//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrhicontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRhiDummyTextureKey::~QSSGRhiDummyTextureKey()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSSGRhiDummyTextureKeyD1Ev(QSSGRhiDummyTextureKey *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qsize.h>
#include <QtGui/qcolor.h>

//  QSSGRhiDummyTextureKey::QSSGRhiDummyTextureKey()
extern "C" Q_DECL_EXPORT
QSSGRhiDummyTextureKey *ritual_ZN22QSSGRhiDummyTextureKeyC1Ev() {
  return new QSSGRhiDummyTextureKey();
}

//  QSSGRhiDummyTextureKey::QSSGRhiDummyTextureKey(const
//      QSSGRhiDummyTextureKey &other)
extern "C" Q_DECL_EXPORT
QSSGRhiDummyTextureKey *ritual_ZN22QSSGRhiDummyTextureKeyC1ERKS_(
    const QSSGRhiDummyTextureKey *other) {
  return new QSSGRhiDummyTextureKey(*other);
}

//  reads the data member QRhiTexture::Flags QSSGRhiDummyTextureKey::flags
extern "C" Q_DECL_EXPORT
int ritual_get_22QSSGRhiDummyTextureKey5flags(QSSGRhiDummyTextureKey *self) {
  return static_cast<int>(self->flags.toInt());
}

//  writes the data member QRhiTexture::Flags QSSGRhiDummyTextureKey::flags
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGRhiDummyTextureKey5flags(
    QSSGRhiDummyTextureKey *self,
    int value) {
  self->flags = QFlags<QRhiTexture::Flag>::fromInt(value);
}

//  reads the data member QSize QSSGRhiDummyTextureKey::size
extern "C" Q_DECL_EXPORT
QSize *ritual_get_22QSSGRhiDummyTextureKey4size(
    QSSGRhiDummyTextureKey *self) {
  return &self->size;
}

//  writes the data member QSize QSSGRhiDummyTextureKey::size
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGRhiDummyTextureKey4size(
    QSSGRhiDummyTextureKey *self,
    const QSize *value) {
  self->size = *value;
}

//  reads the data member QColor QSSGRhiDummyTextureKey::color
extern "C" Q_DECL_EXPORT
QColor *ritual_get_22QSSGRhiDummyTextureKey5color(
    QSSGRhiDummyTextureKey *self) {
  return &self->color;
}

//  writes the data member QColor QSSGRhiDummyTextureKey::color
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGRhiDummyTextureKey5color(
    QSSGRhiDummyTextureKey *self,
    const QColor *value) {
  self->color = *value;
}

//  reads the data member int QSSGRhiDummyTextureKey::arraySize
extern "C" Q_DECL_EXPORT
int ritual_get_22QSSGRhiDummyTextureKey9arraySize(
    QSSGRhiDummyTextureKey *self) {
  return self->arraySize;
}

//  writes the data member int QSSGRhiDummyTextureKey::arraySize
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGRhiDummyTextureKey9arraySize(
    QSSGRhiDummyTextureKey *self,
    int value) {
  self->arraySize = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  QHash<QSSGRhiDummyTextureKey, QRhiTexture *>:
//      QHash<QSSGRhiDummyTextureKey, QRhiTexture *>()
extern "C" Q_DECL_EXPORT
QHash<QSSGRhiDummyTextureKey, QRhiTexture *> *ritual_map_make_QHash_QSSGRhiDummyTextureKey_QRhiTexture_ptr() {
  return new QHash<QSSGRhiDummyTextureKey, QRhiTexture *>();
}

//  QHash<QSSGRhiDummyTextureKey, QRhiTexture *>: insert(const Key &key,
//      const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QSSGRhiDummyTextureKey_QRhiTexture_ptr(
    QHash<QSSGRhiDummyTextureKey, QRhiTexture *> *self,
    const QSSGRhiDummyTextureKey *key,
    QRhiTexture *value) {
  self->insert(*key, value);
}

//  QHash<QSSGRhiDummyTextureKey, QRhiTexture *>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QSSGRhiDummyTextureKey_QRhiTexture_ptr(
    const QHash<QSSGRhiDummyTextureKey, QRhiTexture *> *self) {
  return self->size();
}

//  QHash<QSSGRhiDummyTextureKey, QRhiTexture *>: the key at a place
extern "C" Q_DECL_EXPORT
QSSGRhiDummyTextureKey *ritual_map_key_QHash_QSSGRhiDummyTextureKey_QRhiTexture_ptr(
    const QHash<QSSGRhiDummyTextureKey, QRhiTexture *> *self,
    long long index) {
  return new QSSGRhiDummyTextureKey(*std::next(self->keyBegin(), index));
}

//  QHash<QSSGRhiDummyTextureKey, QRhiTexture *>: the value at a place
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_map_value_QHash_QSSGRhiDummyTextureKey_QRhiTexture_ptr(
    const QHash<QSSGRhiDummyTextureKey, QRhiTexture *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<QSSGRhiDummyTextureKey, QRhiTexture *>: contains(const Key &key)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QSSGRhiDummyTextureKey_QRhiTexture_ptr(
    const QHash<QSSGRhiDummyTextureKey, QRhiTexture *> *self,
    const QSSGRhiDummyTextureKey *key) {
  return self->contains(*key);
}

//  QHash<QSSGRhiDummyTextureKey, QRhiTexture *>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_map_get_QHash_QSSGRhiDummyTextureKey_QRhiTexture_ptr(
    const QHash<QSSGRhiDummyTextureKey, QRhiTexture *> *self,
    const QSSGRhiDummyTextureKey *key) {
  return self->value(*key);
}

//  QHash<QSSGRhiDummyTextureKey, QRhiTexture *>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QSSGRhiDummyTextureKey_QRhiTexture_ptr(
    QHash<QSSGRhiDummyTextureKey, QRhiTexture *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRhiDummyTextureKey, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRhiDummyTextureKey() {
  return new QMetaType(QMetaType::fromType<QSSGRhiDummyTextureKey>());
}

//  the QMetaType of QHash<QSSGRhiDummyTextureKey, QRhiTexture *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QSSGRhiDummyTextureKey_QRhiTexture_ptr() {
  return new QMetaType(QMetaType::fromType<QHash<QSSGRhiDummyTextureKey, QRhiTexture *>>());
}

//  the QMetaAssociation of QHash<QSSGRhiDummyTextureKey, QRhiTexture *>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QSSGRhiDummyTextureKey_QRhiTexture_ptr() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QSSGRhiDummyTextureKey, QRhiTexture *>>());
}
