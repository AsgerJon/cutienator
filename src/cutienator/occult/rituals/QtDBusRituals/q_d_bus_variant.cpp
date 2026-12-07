//  Written by dev_tooling.RitualGenerator from the records of
//  QtDBus/qdbusextratypes.h, Qt 6.12.0. Changes made here are lost.
#include <QtDBus/qtdbusglobal.h>
#if !defined(QT_NO_DBUS)
#include <QtDBus/qdbusextratypes.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  QDBusVariant::QDBusVariant()
extern "C" Q_DECL_EXPORT
QDBusVariant *ritual_ZN12QDBusVariantC1Ev() {
  return new QDBusVariant();
}

//  QDBusVariant::QDBusVariant(const QVariant &variant)
extern "C" Q_DECL_EXPORT
QDBusVariant *ritual_ZN12QDBusVariantC1ERK8QVariant(
    const QVariant *variant) {
  return new QDBusVariant(*variant);
}

//  QDBusVariant::QDBusVariant(QVariant &&v)
extern "C" Q_DECL_EXPORT
QDBusVariant *ritual_ZN12QDBusVariantC1EO8QVariant(QVariant *v) {
  return new QDBusVariant(std::move(*v));
}

//  void QDBusVariant::swap(QDBusVariant &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QDBusVariant4swapERS_(
    QDBusVariant *self,
    QDBusVariant *other) {
  self->swap(*other);
}

//  void QDBusVariant::setVariant(const QVariant &variant)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QDBusVariant10setVariantERK8QVariant(
    QDBusVariant *self,
    const QVariant *variant) {
  self->setVariant(*variant);
}

//  QVariant QDBusVariant::variant() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK12QDBusVariant7variantEv(const QDBusVariant *self) {
  return new QVariant(self->variant());
}

//  QDBusVariant::~QDBusVariant()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QDBusVariantD1Ev(QDBusVariant *self) {
  delete self;
}

//  QMap<QString, QDBusVariant>: QMap<QString, QDBusVariant>()
extern "C" Q_DECL_EXPORT
QMap<QString, QDBusVariant> *ritual_map_make_QMap_QString_QDBusVariant() {
  return new QMap<QString, QDBusVariant>();
}

//  QMap<QString, QDBusVariant>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QMap_QString_QDBusVariant(
    QMap<QString, QDBusVariant> *self,
    const QString *key,
    const QDBusVariant *value) {
  self->insert(*key, *value);
}

//  QMap<QString, QDBusVariant>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QMap_QString_QDBusVariant(
    const QMap<QString, QDBusVariant> *self) {
  return self->size();
}

//  QMap<QString, QDBusVariant>: the key at a place
extern "C" Q_DECL_EXPORT
QString *ritual_map_key_QMap_QString_QDBusVariant(
    const QMap<QString, QDBusVariant> *self,
    long long index) {
  return new QString(*std::next(self->keyBegin(), index));
}

//  QMap<QString, QDBusVariant>: the value at a place
extern "C" Q_DECL_EXPORT
QDBusVariant *ritual_map_value_QMap_QString_QDBusVariant(
    const QMap<QString, QDBusVariant> *self,
    long long index) {
  return new QDBusVariant(*std::next(self->constBegin(), index));
}

//  QMap<QString, QDBusVariant>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QMap_QString_QDBusVariant(
    const QMap<QString, QDBusVariant> *self,
    const QString *key) {
  return self->contains(*key);
}

//  QMap<QString, QDBusVariant>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QDBusVariant *ritual_map_get_QMap_QString_QDBusVariant(
    const QMap<QString, QDBusVariant> *self,
    const QString *key) {
  return new QDBusVariant(self->value(*key));
}

//  QMap<QString, QDBusVariant>: ~QMap()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QMap_QString_QDBusVariant(
    QMap<QString, QDBusVariant> *self) {
  delete self;
}

#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_DBUS)

//  QDBusVariant::QDBusVariant(const QDBusVariant &other)
extern "C" Q_DECL_EXPORT
QDBusVariant *ritual_ZN12QDBusVariantC1ERKS_(const QDBusVariant *other) {
  return new QDBusVariant(*other);
}

//  reads the data member QVariant QDBusVariant::m_variant
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_12QDBusVariant9m_variant(QDBusVariant *self) {
  return &self->m_variant;
}

//  writes the data member QVariant QDBusVariant::m_variant
extern "C" Q_DECL_EXPORT
void ritual_set_12QDBusVariant9m_variant(
    QDBusVariant *self,
    const QVariant *value) {
  self->m_variant = *value;
}

#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if !defined(QT_NO_DBUS)

//  QMap<unsigned short, QDBusVariant>: QMap<unsigned short, QDBusVariant>()
extern "C" Q_DECL_EXPORT
QMap<unsigned short, QDBusVariant> *ritual_map_make_QMap_quint16_QDBusVariant() {
  return new QMap<unsigned short, QDBusVariant>();
}

//  QMap<unsigned short, QDBusVariant>: insert(const Key &key, const T
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QMap_quint16_QDBusVariant(
    QMap<unsigned short, QDBusVariant> *self,
    unsigned short key,
    const QDBusVariant *value) {
  self->insert(key, *value);
}

//  QMap<unsigned short, QDBusVariant>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QMap_quint16_QDBusVariant(
    const QMap<unsigned short, QDBusVariant> *self) {
  return self->size();
}

//  QMap<unsigned short, QDBusVariant>: the key at a place
extern "C" Q_DECL_EXPORT
unsigned short ritual_map_key_QMap_quint16_QDBusVariant(
    const QMap<unsigned short, QDBusVariant> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QMap<unsigned short, QDBusVariant>: the value at a place
extern "C" Q_DECL_EXPORT
QDBusVariant *ritual_map_value_QMap_quint16_QDBusVariant(
    const QMap<unsigned short, QDBusVariant> *self,
    long long index) {
  return new QDBusVariant(*std::next(self->constBegin(), index));
}

//  QMap<unsigned short, QDBusVariant>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QMap_quint16_QDBusVariant(
    const QMap<unsigned short, QDBusVariant> *self,
    unsigned short key) {
  return self->contains(key);
}

//  QMap<unsigned short, QDBusVariant>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QDBusVariant *ritual_map_get_QMap_quint16_QDBusVariant(
    const QMap<unsigned short, QDBusVariant> *self,
    unsigned short key) {
  return new QDBusVariant(self->value(key));
}

//  QMap<unsigned short, QDBusVariant>: ~QMap()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QMap_quint16_QDBusVariant(
    QMap<unsigned short, QDBusVariant> *self) {
  delete self;
}

#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_DBUS)

//  the QMetaType of QDBusVariant, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDBusVariant() {
  return new QMetaType(QMetaType::fromType<QDBusVariant>());
}

//  the QMetaType of QMap<unsigned short, QDBusVariant>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QMap_quint16_QDBusVariant() {
  return new QMetaType(QMetaType::fromType<QMap<unsigned short, QDBusVariant>>());
}

//  the QMetaAssociation of QMap<unsigned short, QDBusVariant>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QMap_quint16_QDBusVariant() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QMap<unsigned short, QDBusVariant>>());
}

//  the QMetaType of QMap<QString, QDBusVariant>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QMap_QString_QDBusVariant() {
  return new QMetaType(QMetaType::fromType<QMap<QString, QDBusVariant>>());
}

//  the QMetaAssociation of QMap<QString, QDBusVariant>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QMap_QString_QDBusVariant() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QMap<QString, QDBusVariant>>());
}

#endif  // !defined(QT_NO_DBUS)
