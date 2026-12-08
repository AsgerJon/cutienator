//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershaderlibraryman
//  ager_p.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendershaderlibrarymanager_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGCustomShaderMetaData::~QSSGCustomShaderMetaData()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QSSGCustomShaderMetaDataD1Ev(
    QSSGCustomShaderMetaData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick3DRuntimeRender/private/qssgrendershadercache_p.h>

//  QSSGCustomShaderMetaData::QSSGCustomShaderMetaData()
extern "C" Q_DECL_EXPORT
QSSGCustomShaderMetaData *ritual_ZN24QSSGCustomShaderMetaDataC1Ev() {
  return new QSSGCustomShaderMetaData();
}

//  QSSGCustomShaderMetaData::QSSGCustomShaderMetaData(const
//      QSSGCustomShaderMetaData &other)
extern "C" Q_DECL_EXPORT
QSSGCustomShaderMetaData *ritual_ZN24QSSGCustomShaderMetaDataC1ERKS_(
    const QSSGCustomShaderMetaData *other) {
  return new QSSGCustomShaderMetaData(*other);
}

//  reads the data member Flags QSSGCustomShaderMetaData::flags
extern "C" Q_DECL_EXPORT
int ritual_get_24QSSGCustomShaderMetaData5flags(
    QSSGCustomShaderMetaData *self) {
  return static_cast<int>(self->flags.toInt());
}

//  writes the data member Flags QSSGCustomShaderMetaData::flags
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGCustomShaderMetaData5flags(
    QSSGCustomShaderMetaData *self,
    int value) {
  self->flags = QFlags<QSSGCustomShaderMetaData::Flag>::fromInt(value);
}

//  reads the data member QSSGShaderFeatures
//      QSSGCustomShaderMetaData::features
extern "C" Q_DECL_EXPORT
QSSGShaderFeatures *ritual_get_24QSSGCustomShaderMetaData8features(
    QSSGCustomShaderMetaData *self) {
  return &self->features;
}

//  writes the data member QSSGShaderFeatures
//      QSSGCustomShaderMetaData::features
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGCustomShaderMetaData8features(
    QSSGCustomShaderMetaData *self,
    const QSSGShaderFeatures *value) {
  self->features = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member QSet<QByteArray>
//      QSSGCustomShaderMetaData::customFunctions
extern "C" Q_DECL_EXPORT
QSet<QByteArray> *ritual_get_24QSSGCustomShaderMetaData15customFunctions(
    QSSGCustomShaderMetaData *self) {
  return &self->customFunctions;
}

//  writes the data member QSet<QByteArray>
//      QSSGCustomShaderMetaData::customFunctions
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGCustomShaderMetaData15customFunctions(
    QSSGCustomShaderMetaData *self,
    const QSet<QByteArray> *value) {
  self->customFunctions = *value;
}

//  QHash<QByteArray, QSSGCustomShaderMetaData>: QHash<QByteArray,
//      QSSGCustomShaderMetaData>()
extern "C" Q_DECL_EXPORT
QHash<QByteArray, QSSGCustomShaderMetaData> *ritual_map_make_QHash_QByteArray_QSSGCustomShaderMetaData() {
  return new QHash<QByteArray, QSSGCustomShaderMetaData>();
}

//  QHash<QByteArray, QSSGCustomShaderMetaData>: insert(const Key &key, const
//      T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QByteArray_QSSGCustomShaderMetaData(
    QHash<QByteArray, QSSGCustomShaderMetaData> *self,
    const QByteArray *key,
    const QSSGCustomShaderMetaData *value) {
  self->insert(*key, *value);
}

//  QHash<QByteArray, QSSGCustomShaderMetaData>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QByteArray_QSSGCustomShaderMetaData(
    const QHash<QByteArray, QSSGCustomShaderMetaData> *self) {
  return self->size();
}

//  QHash<QByteArray, QSSGCustomShaderMetaData>: the key at a place
extern "C" Q_DECL_EXPORT
QByteArray *ritual_map_key_QHash_QByteArray_QSSGCustomShaderMetaData(
    const QHash<QByteArray, QSSGCustomShaderMetaData> *self,
    long long index) {
  return new QByteArray(*std::next(self->keyBegin(), index));
}

//  QHash<QByteArray, QSSGCustomShaderMetaData>: the value at a place
extern "C" Q_DECL_EXPORT
QSSGCustomShaderMetaData *ritual_map_value_QHash_QByteArray_QSSGCustomShaderMetaData(
    const QHash<QByteArray, QSSGCustomShaderMetaData> *self,
    long long index) {
  return new QSSGCustomShaderMetaData(*std::next(self->constBegin(), index));
}

//  QHash<QByteArray, QSSGCustomShaderMetaData>: contains(const Key &key)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QByteArray_QSSGCustomShaderMetaData(
    const QHash<QByteArray, QSSGCustomShaderMetaData> *self,
    const QByteArray *key) {
  return self->contains(*key);
}

//  QHash<QByteArray, QSSGCustomShaderMetaData>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QSSGCustomShaderMetaData *ritual_map_get_QHash_QByteArray_QSSGCustomShaderMetaData(
    const QHash<QByteArray, QSSGCustomShaderMetaData> *self,
    const QByteArray *key) {
  return new QSSGCustomShaderMetaData(self->value(*key));
}

//  QHash<QByteArray, QSSGCustomShaderMetaData>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QByteArray_QSSGCustomShaderMetaData(
    QHash<QByteArray, QSSGCustomShaderMetaData> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGCustomShaderMetaData, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGCustomShaderMetaData() {
  return new QMetaType(QMetaType::fromType<QSSGCustomShaderMetaData>());
}

//  the QMetaType of QHash<QByteArray, QSSGCustomShaderMetaData>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QByteArray_QSSGCustomShaderMetaData() {
  return new QMetaType(QMetaType::fromType<QHash<QByteArray, QSSGCustomShaderMetaData>>());
}

//  the QMetaAssociation of QHash<QByteArray, QSSGCustomShaderMetaData>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QByteArray_QSSGCustomShaderMetaData() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QByteArray, QSSGCustomShaderMetaData>>());
}
